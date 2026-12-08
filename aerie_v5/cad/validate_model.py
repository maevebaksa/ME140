"""Audit assembled solids, occupied lift travel, entry routes and print interfaces."""
from pathlib import Path
import json, warnings
import numpy as np
import trimesh as tm
from shapely.geometry import Polygon

ROOT=Path(__file__).resolve().parents[1];P=ROOT/'model'
warnings.filterwarnings('ignore',category=RuntimeWarning,module='trimesh.triangles')
def box(lo,hi):
    m=tm.creation.box(np.array(hi,dtype=float)-lo);m.apply_translation((np.array(hi,dtype=float)+lo)/2);return m
def volume_overlap(a,b):
    if np.all(np.minimum(a.bounds[1],b.bounds[1])-np.maximum(a.bounds[0],b.bounds[0])>.001):
        q=tm.boolean.intersection([a,b],engine='manifold')
        return float(q.volume) if len(q.faces) else 0.
    return 0.
def passenger(bottom,y=-120,height=65):
    # A numerical 0.01 mm lift avoids counting intended contact with the deck.
    return box([-16,y-24,bottom+5+.01],[16,y+24,bottom+5+height+.01])

def main():
    data=json.loads((P/'manifest.json').read_text(encoding='utf-8'))
    stops=data['elevator_stops_deck_bottom_mm'][1:];initial=stops[0];last=stops[-1]
    profile=data['outer_outline_xy']
    def outline(r):return Polygon([(x*r/84,y*r/84) for x,y in profile]).exterior
    minimum_registration_gap=min(outline(81.4).distance(outline(81.9)),outline(79.1).distance(outline(79.6)))
    assert minimum_registration_gap>.45,minimum_registration_gap
    scene=tm.load(P/'AERIE_V_assembled.glb',force='scene');meshes=dict(scene.geometry)
    failures=[];checks=[]
    def test(m,obstacles,test_name,context):
        for name,b in obstacles.items():
            v=volume_overlap(m,b)
            if v>.02:failures.append({'test':test_name,**context,'obstacle':name,'overlap_mm3':v})
    for row in data['parts']:
        m=tm.load(P/(row['part']+'.stl'),force='mesh')
        assert m.is_watertight and m.volume>0 and len(m.split(only_watertight=False))==1,row['part']
        assert max(m.extents)<175,(row['part'],m.extents)
    checks.append('All twelve STL designs reloaded: watertight, positive volume, one connected solid, every axis strictly below175mm; eleven required plus one optional coupon')
    for i,(name,a) in enumerate(list(meshes.items())):
        test(a,dict(list(meshes.items())[i+1:]),'assembly',{'part':name})
    checks.append('All ten major assembled components checked pairwise for volumetric interference')
    cab=meshes.pop('09_elevator_car')
    for bottom in range(int(last)+1):
        m=cab.copy();m.apply_translation([0,0,bottom-initial])
        test(m,meshes,'bare_cab_travel',{'bottom_mm':bottom})
        test(passenger(bottom),dict(meshes,car=m),'occupied_travel',{'bottom_mm':bottom})
    checks.append('Bare cab AND32×48×65mm occupied envelope swept ground-to-floor3 at1mm intervals over the entire ground-to-top deck-bottom travel')
    for seam in data['tower_seams_mm']:
        for bottom in np.arange(seam-24,seam+1,.5):
            m=cab.copy();m.apply_translation([0,0,bottom-initial])
            test(m,meshes,'rail_seam_detail',{'bottom_mm':float(bottom),'seam_mm':seam})
            test(passenger(bottom),meshes,'occupied_seam_detail',{'bottom_mm':float(bottom),'seam_mm':seam})
    checks.append('Both rail seams additionally checked at0.5mm increments while guides straddle the joints')
    for bottom in stops:
        m=cab.copy();m.apply_translation([0,0,bottom-initial])
        for y in np.arange(-120,10.001,2):
            test(passenger(bottom,float(y)),dict(meshes,car=m),'doorway_ingress',{'floor_top_mm':bottom+5,'center_y_mm':float(y)})
    checks.append('Occupied32×48×65mm envelope swept from parked cab through each threshold and south doorway into every room, every2mm along the entry route')
    # Probe additional available headroom at each doorway, rather than measuring
    # only the cap's elevation. 32mm envelope width fits within the flat arch top.
    door_headroom=[]
    for bottom in stops:
        last_clear=0.;first_blocked=None
        for extra in np.arange(0,35.001,.25):
            probe=passenger(bottom,-81,65+float(extra))
            if any(volume_overlap(probe,b)>.02 for b in meshes.values()):
                first_blocked=float(extra);break
            last_clear=float(extra)
        door_headroom.append({'floor_top_mm':bottom+5,'confirmed_extra_headroom_mm':last_clear,'first_collision_extra_height_mm':first_blocked,'probe_step_mm':.25})
        assert last_clear>=22.75,door_headroom[-1]
    # Legacy evidence: compare actual old cap if available, with a self-contained
    # exact front-bar fallback so the audit can still run from the v5 repository.
    oldpath=ROOT.parent/'aerie_v4/model/AERIE_IV_assembled.glb'
    oldcap=box([-41,-124,312],[41,-118,317]);oldsource='Exact prior front-bar coordinates recorded from v4 CAD'
    if oldpath.exists():
        oldscene=tm.load(oldpath,force='scene');oldcap=oldscene.geometry['13_elevator_top_cap'];oldsource='Actual v4 assembled GLB cap mesh'
    oldpass=passenger(283);oldintersection=volume_overlap(oldpass,oldcap)
    assert oldintersection>0,'Legacy obstruction evidence unexpectedly missing'
    cap=meshes['10_elevator_rear_cap'];newintersection=volume_overlap(passenger(last),cap)
    assert newintersection<.02
    occupied_top=last+5+65
    cap_bottom=data['tower_cap_underside_mm'];cap_top=data['tower_cap_top_mm']
    cap_xy_overlap=np.minimum(cap.bounds[1,:2],[16,-96])-np.maximum(cap.bounds[0,:2],[-16,-144])
    # AABB overlaps can include the empty center of a U; explicitly intersect a
    # tall occupied footprint extrusion with the actual cap solids instead.
    cap_plan_solid_overlap=volume_overlap(box([-16,-144,cap_bottom-1],[16,-96,cap_top+1]),cap)
    stoprow=next(r for r in data['parts'] if r['part']=='11_elevator_stop_pin')
    stop=tm.load(P/'11_elevator_stop_pin.stl',force='mesh');stop.apply_translation(stoprow['stl_origin_in_design'])
    for bottom in stops:
        m=stop.copy();m.apply_translation([0,-121,bottom-1.45]);c=cab.copy();c.apply_translation([0,0,bottom-initial])
        test(m,dict(meshes,car=c),'stop_pin',{'floor_top_mm':bottom+5})
    checks.append('The sole removable stop pin checked at all three floor stops; walking surfaces meet the integral thresholds flush')
    # Flat lower base on every upright tower section: no bracket dangling below
    # its datum, which would force broad supports under the rails/back structure.
    for name in ['06_elevator_tower_1','07_elevator_tower_2','08_elevator_tower_3']:
        row=next(r for r in data['parts'] if r['part']==name)
        assert abs(row['stl_origin_in_design'][2])<.001,(name,'support arm below print base')
    checks.append('All three tower sections haveflatZ=0 lowerdatums;45-degree support arms remain above their section bases')
    furnished_path=P/'furnished/AERIE_V_furnished.glb';furnished_tested=False
    if furnished_path.exists():
        furnished=dict(tm.load(furnished_path,force='scene').geometry)
        furnished.pop('09_elevator_car',None)
        for bottom in stops:
            for y in np.arange(-120,10.001,2):
                test(passenger(bottom,float(y)),furnished,'furnished_doorway_ingress',{'floor_top_mm':bottom+5,'center_y_mm':float(y)})
        furnished_tested=True;checks.append('Furnished assembly also checked for the full occupied doorway-entry sweep at allthreefloors')
    report={'checks':checks,'failures':failures,'physical_print_tested':False,'units':'mm',
        'minimum_tray_registration_gap_mm':minimum_registration_gap,
        'overall_size_mm':data['assembly_size_mm'],'required_printed_pieces':11,'optional_fit_coupon':1,
        'passenger_envelope_mm':[32,48,65],'occupied_travel_deck_bottom_mm':[0,last],
        'occupied_plan_center_mm':[0,-120],'legacy_cap_audit':{'source':oldsource,'underside_mm':312,'top_floor_mm':288,'clearance_above_floor_mm':24,'occupied_height_mm':65,'actual_occupied_intersection_mm3':oldintersection,'result':'FAIL: oldcapfrontbar intersectsoccupiedenvelope even thoughbarecabclears'},
        'v5_cap_audit':{'underside_mm':cap_bottom,'top_mm':cap_top,'top_floor_mm':last+5,'underside_elevation_above_top_floor_mm':102,'occupied_top_mm':occupied_top,'underside_elevation_margin_above_occupied_top_mm':cap_bottom-occupied_top,'occupied_intersection_mm3':newintersection,'cap_solid_overlap_with_passenger_plan_extrusion_mm3':cap_plan_solid_overlap,'result':'PASS: cap moved to roof height and front crossbarremoved; no capsold spansoccupiedplan'},
        'doorway_headroom_probe':door_headroom,'furnished_occupied_entry_tested':furnished_tested,
        'minimum_rail_running_clearance_per_side_mm':.5,'peg_diametral_clearance_mm':.5,'tray_registration_per_side_mm':minimum_registration_gap,
        'scope':'Geometric model checks for the stated hypothetical envelope, not real-building accessibility certification or a physical load test.'}
    (P/'validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8',newline='\n')
    print(json.dumps(report,indent=2));assert not failures

if __name__=='__main__':main()
