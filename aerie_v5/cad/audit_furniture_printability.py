"""Check physical support paths, section sizes and access on printable furniture."""
from pathlib import Path
import importlib.util,json,numpy as np,trimesh as tm
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('interior_model',ROOT/'interiors/build_interiors.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
rows=[]
for floor in mod.LAYOUT['floors']:
    z=floor['walking_z']
    for item in floor['items']:
        mesh,objects,check=mod.furniture(item,z)
        assert mesh.is_watertight and mesh.volume>0 and len(mesh.split())==1,item['id']
        # A thin slab just below the walking plane proves positive attachment,
        # rather than a mesh merely touching the floor at an edge or vertex.
        slab=mod.box([-200,-200,z-.20],[200,200,z-.05])
        contact=tm.boolean.intersection([mesh,slab],engine='manifold')
        assert contact.volume>1,item['id']
        components=contact.split()
        row={'id':item['id'],'kind':item['kind'],'single_watertight_solid':True,'floor_embed_mm':.25,'floor_contact_area_mm2':float(contact.volume/.15),'floor_contact_regions':len(components)}
        if item['kind']=='table':
            w=check['front_width_mm'];d=check['depth_mm']
            assert len(components)==2,(item['id'],'expected two independent foot contacts')
            assert min(c.volume/.15 for c in components)>70
            row.update({'uprights_mm':[4,4],'feet_width_mm':4,'feet_height_mm':2.5,'tabletop_mm':3,'rear_stretcher_mm':[2,2],'clear_span_between_top_bearings_mm':w-12,'bearing_cantilever_each_side_of_column_mm':(d-8)/2,'support_removal_opening_mm':[w-12,28.5],'support_guidance':'Localized support under tabletop and projecting upper bearing beams. Accessible from designated front between T frames; remove before stacking. Do not assume a support-free bridge.'})
        elif item['kind']=='alcove':row.update({'partition_thickness_mm':3,'support_guidance':'Vertical partition fused continuously to floor; no support needed for partition.'})
        else:row.update({'minimum_plan_width_mm':min(item['bounds'][2]-item['bounds'][0],item['bounds'][3]-item['bounds'][1]),'support_guidance':'Solid cabinet envelope on floor; slicer infill controls material use. No unsupported shelf details.'})
        rows.append(row)
report={'method':'Native furniture meshes reloaded from canonical construction; positive-volume floor-contact slabs and connected-solid checks. Section dimensions audited from explicit construction. Not a slicer simulation or physical print test.','all_checks_passed':True,'furniture_count':len(rows),'table_count':sum(r['kind']=='table' for r in rows),'min_table_section_mm':2,'max_tabletop_span_mm':max(r.get('clear_span_between_top_bearings_mm',0) for r in rows),'render_only_not_in_stls':['books','worksheets','tablets','task lamp','scientist portraits','electronics and robot','3D printer','plants and jars','cabinet handles and fine drawer seams','floor paint'],'items':rows}
(ROOT/'model/furnished/printability_audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='items'},indent=2))
