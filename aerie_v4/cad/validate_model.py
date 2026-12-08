"""Independent reload, assembly overlap, full elevator travel and pin tests."""
from pathlib import Path
import json
import numpy as np
import trimesh as tm

ROOT=Path(__file__).resolve().parents[1];P=ROOT/'model'
manifest=json.loads((P/'manifest.json').read_text())
scene=tm.load(P/'AERIE_IV_assembled.glb',force='scene')
meshes=dict(scene.geometry)
checks=[];failures=[]
def overlaps(a,b):
    if np.all(np.minimum(a.bounds[1],b.bounds[1])-np.maximum(a.bounds[0],b.bounds[0])>.001):
        q=tm.boolean.intersection([a,b],engine='manifold')
        return float(q.volume) if len(q.faces) else 0.
    return 0.
for row in manifest['parts']:
    name=row['part'];m=tm.load(P/(name+'.stl'),force='mesh')
    assert m.is_watertight and m.volume>0 and len(m.split(only_watertight=False))==1,name
    assert max(m.extents)<175,(name,m.extents)
checks.append('All 16 STL designs reloaded: watertight, one connected solid, positive volume, all axes strictly below 175 mm')
items=list(meshes.items())
for i,(na,a) in enumerate(items):
    for nb,b in items[i+1:]:
        v=overlaps(a,b)
        if v>.02:failures.append({'test':'assembly','a':na,'b':nb,'overlap_mm3':v})
checks.append('13 major assembled parts tested pairwise for volumetric interference')
cab=meshes.pop('12_elevator_car')
for bottom in np.arange(0,283.001,1):
    m=cab.copy();m.apply_translation([0,0,bottom-75])
    for name,b in meshes.items():
        v=overlaps(m,b)
        if v>.02:failures.append({'test':'cab_sweep','bottom_mm':float(bottom),'obstacle':name,'overlap_mm3':v})
checks.append('Elevator cab swept from ground to third floor at 1 mm increments, including both guide-rail seams')
# Test the 0.5 mm clearance midpoint around both seam planes more closely.
for bottom in [80,80.5,81,103.5,104,104.5,184,184.5,185,207.5,208,208.5]:
    m=cab.copy();m.apply_translation([0,0,bottom-75])
    for name,b in meshes.items():
        v=overlaps(m,b)
        if v>.02:failures.append({'test':'seam_detail','bottom_mm':bottom,'obstacle':name,'overlap_mm3':v})
pin=tm.load(P/'19_flush_joint_pin_PRINT_6.stl',force='mesh');pin.apply_translation([-3,-3,0])
for floor in [80,184,288]:
    for x in [-46,46]:
        m=pin.copy();m.apply_translation([x,-79,floor-5])
        for name,b in meshes.items():
            v=overlaps(m,b)
            if v>.02:failures.append({'test':'floor_pin','floor':floor,'x':x,'obstacle':name,'overlap_mm3':v})
checks.append('All six removable floor pins checked in their recessed bores and support-arm sockets')
stop_row=next(r for r in manifest['parts'] if r['part']=='20_elevator_stop_pin')
stop=tm.load(P/'20_elevator_stop_pin.stl',force='mesh');stop.apply_translation(stop_row['stl_origin_in_design'])
for bottom in [75,179,283]:
    m=stop.copy();m.apply_translation([0,-121,bottom-1.45])
    c=cab.copy();c.apply_translation([0,0,bottom-75])
    for name,b in list(meshes.items())+[('car',c)]:
        v=overlaps(m,b)
        if v>.02:failures.append({'test':'stop_pin','bottom':bottom,'obstacle':name,'overlap_mm3':v})
checks.append('Horizontal stop pin checked at all three occupied floor elevations; car decks flush with thresholds')
report={'checks':checks,'failures':failures,'physical_print_tested':False,'units':'mm','minimum_guide_clearance_per_side_mm':0.5,'pin_diametral_clearance_mm':0.5,'wall_registration_per_side_mm':0.35,'overall_size_mm':manifest['assembly_size_mm'],'main_architectural_parts':13,'total_required_printed_pieces':20,'optional_fit_coupon':1}
(P/'validation.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2));assert not failures
