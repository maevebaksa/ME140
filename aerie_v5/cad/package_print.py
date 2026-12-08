"""Build an audited eleven-piece print package from final STLs."""
from pathlib import Path
import json, hashlib, zipfile
import numpy as np
import trimesh as tm
ROOT=Path(__file__).resolve().parents[1];MODEL=ROOT/'model'
data=json.loads((MODEL/'manifest.json').read_text(encoding='utf-8'))
records=[];files={}
for row in data['parts']:
    name=row['part'];p=MODEL/(name+'.stl');folder='required'
    if 'optional' in name:folder='optional'
    if name in data['tray_scene_names']:
        floor=int(name[-1]);files['alternatives/plain_trays/'+p.name]=p.read_bytes()
        p=MODEL/'furnished'/f'F{floor}_furnished_room_tray.stl'
        # Verify all underside mating geometry matches the current blank tray.
        plain=tm.load(MODEL/(name+'.stl'),force='mesh');furn=tm.load(p,force='mesh')
        clip=tm.creation.box([400,400,4.5]);clip.apply_translation([84,90,2.25])
        a=tm.boolean.intersection([plain,clip],engine='manifold')
        b=tm.boolean.intersection([furn,clip],engine='manifold')
        for first,second in [(a,b),(b,a)]:
            diff=tm.boolean.difference([first,second],engine='manifold')
            assert not len(diff.faces) or abs(diff.volume)<.02,(p.name,'mating interface mismatch')
    mesh=tm.load(p,force='mesh')
    assert mesh.is_watertight and mesh.volume>0 and len(mesh.split())==1,p.name
    assert max(mesh.extents)<175,(p.name,mesh.extents)
    content=p.read_bytes();archive=folder+'/'+p.name;files[archive]=content
    records.append({'file':archive,'copies':1,'dimensions_mm':mesh.extents.tolist(),'sha256':hashlib.sha256(content).hexdigest()})
required=[r for r in records if r['file'].startswith('required/')]
assert len(required)==11
report={'required_printed_pieces':11,'optional_coupon':1,'overall_mm':data['assembly_size_mm'],'max_part_axis_mm':max(max(r['dimensions_mm']) for r in records),'records':records,'mating_interfaces':'furnished lower4.5mm exactly matches blank trays within0.02mm3 boolean tolerance','physical_print_tested':False}
(MODEL/'print_manifest.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
lines=['# Print eleven pieces','', 'Print every STL in **required/** exactly **once**. This set already uses the furnished rooms. Do not also print the plain alternatives.','', '| File | Copies | Size (mm) |','|---|---:|---|']
for r in required:lines.append('| '+Path(r['file']).name+' | 1 | '+' × '.join(f'{x:.1f}' for x in r['dimensions_mm'])+' |')
lines+=['','The coupon in **optional/** is extra. **alternatives/plain_trays/** are one-for-one replacements if you want empty rooms with fewer tabletop supports.','', 'Every part is smaller than 175 mm. Overall '+ ' × '.join(f'{d:.1f}' for d in data['assembly_size_mm'])+' mm. See ASSEMBLY.md.']
text='\n'.join(lines)+'\n';(MODEL/'PRINT_LIST.md').write_text(text,encoding='utf-8')
files['PRINT_LIST.md']=text.encode('utf-8')
for name in ['ASSEMBLY.md','print_manifest.json','validation.json']:files[name]=(MODEL/name).read_bytes()
files['reference/furnished_validation.json']=(MODEL/'furnished/validation.json').read_bytes()
files['TEARDROP_REVISION.md']=(ROOT/'docs/teardrop-revision.md').read_bytes()
files['FURNITURE_PRINTABILITY.md']=(ROOT/'docs/furniture-printability.md').read_bytes()
files['reference/furniture_printability_audit.json']=(MODEL/'furnished/printability_audit.json').read_bytes()
files['reference/desk_access_validation.json']=(MODEL/'furnished/desk_access_validation.json').read_bytes()
files['DESK_ACCESS.md']=(ROOT/'docs/desk-access.md').read_bytes()
files['reference/AERIE_V_furnished.glb']=(MODEL/'furnished/AERIE_V_furnished.glb').read_bytes()
target=ROOT/'AERIE_V_print_pack.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
    for name,content in files.items():z.writestr('AERIE_V/'+name,content)
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    for r in records:assert hashlib.sha256(z.read('AERIE_V/'+r['file'])).hexdigest()==r['sha256']
print(json.dumps({'zip':str(target),'required_pieces':11,'max_axis_mm':report['max_part_axis_mm'],'integrity':'PASS'},indent=2))
