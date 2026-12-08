"""Build the checked twenty-piece furnished print pack without changing geometry.

Run after build_model.py, validate_model.py, and interiors/build_interiors.py.
The plain-floor options and fit coupon are explicitly excluded from mandatory
piece counts. No Git or network operations are performed.
"""
from pathlib import Path
import hashlib, json, zipfile
import numpy as np
import trimesh as tm

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'model'
DEST=ROOT/'AERIE_print_pack.zip'
PREFIX='AERIE_IV_print'

def sha256(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def checked(path):
    m=tm.load(path,force='mesh')
    assert m.is_watertight and m.volume>0,path
    assert len(m.split(only_watertight=False))==1,path
    assert max(m.extents)<175,(path,m.extents)
    return {'dimensions_mm':np.round(m.extents,4).tolist(),'watertight':True,'connected_components':1,'sha256':sha256(path)}

def main():
    base=json.loads((MODEL/'manifest.json').read_text(encoding='utf-8'))
    validation=json.loads((MODEL/'validation.json').read_text(encoding='utf-8'))
    furnished=json.loads((MODEL/'furnished/validation.json').read_text(encoding='utf-8'))
    assert validation['failures']==[],'Revalidate architecture before packaging'
    assert all(not r['structural_intersections'] for r in furnished['floor_records'])
    assert base['wall_ridge_height_mm']==2 and base['receiving_groove_depth_mm']==2.25
    floor_names={f'{2+2*i:02d}_floor_{i+1}':i+1 for i in range(3)}
    sources={};required=[];alternatives=[];optional=[]
    for row in base['parts']:
        name=row['part']
        if name in floor_names:
            f=floor_names[name];path=MODEL/'furnished'/f'F{f}_furnished_floor.stl'
            entry={'archive_path':f'required/{path.name}','quantity':1,'replaces_blank_floor':name,'source_path':str(path.relative_to(ROOT)),**checked(path)}
            required.append(entry);sources[entry['archive_path']]=path
            plain=MODEL/(name+'.stl')
            # The furnished replacement must retain the CURRENT seating grooves,
            # tower-arm pockets and bores, not an earlier floor revision. Compare
            # the lower 4.5 mm, below decorative/furniture attachment geometry.
            a=tm.load(plain,force='mesh');b=tm.load(path,force='mesh')
            clip=tm.creation.box([180,180,4.5]);clip.apply_translation([90,90,2.25])
            ac=tm.boolean.intersection([a,clip],engine='manifold')
            bc=tm.boolean.intersection([b,clip],engine='manifold')
            for left,right in [(ac,bc),(bc,ac)]:
                diff=tm.boolean.difference([left,right],engine='manifold')
                assert not len(diff.faces) or abs(diff.volume)<.02,('stale furnished floor interface',f)
            alt={'archive_path':f'alternatives/blank_floors/{plain.name}','quantity_if_selected':1,'replaces_furnished_floor':path.name,'count_note':'Substitute one for one; never add to the required set.',**checked(plain)}
            alternatives.append(alt);sources[alt['archive_path']]=plain
        elif name=='21_fit_coupon':
            path=MODEL/(name+'.stl');entry={'archive_path':f'optional/{path.name}','quantity_if_selected':1,'count_note':'Optional, not included in the twenty-piece count.',**checked(path)}
            optional.append(entry);sources[entry['archive_path']]=path
        else:
            path=MODEL/(name+'.stl');entry={'archive_path':f'required/{path.name}','quantity':row['quantity'],'source_path':str(path.relative_to(ROOT)),**checked(path)}
            required.append(entry);sources[entry['archive_path']]=path
    required.sort(key=lambda r:r['archive_path']);alternatives.sort(key=lambda r:r['archive_path'])
    assert len(required)==15 and sum(x['quantity'] for x in required)==20
    assert [x['quantity'] for x in required if '19_flush_joint_pin' in x['archive_path']]==[6]
    assert all(x['quantity']==1 for x in required if '19_flush_joint_pin' not in x['archive_path'])
    assert len(alternatives)==3 and len(optional)==1
    manifest={'model':'AERIE IV three-floor elevator treehouse','units':'mm','scale':'Import at 100% in millimetres','assembly_size_mm':base['assembly_size_mm'],'maximum_required_part_axis_mm':max(max(x['dimensions_mm']) for x in required),'mandatory_stl_designs':15,'mandatory_printed_pieces':20,'mandatory_architectural_pieces':13,'mandatory_flush_pins':6,'mandatory_elevator_stop_pins':1,'default_floor_set':'furnished','important':'Print every file in required once EXCEPT 19_flush_joint_pin_PRINT_6.stl, which must be printed SIX times. Blank floors replace furnished floors one for one; they are not extra parts. Coupon is optional.','required':required,'alternatives':alternatives,'optional':optional,'physical_print_tested':False}
    lines=['# AERIE IV — print exactly 20 pieces','','Use the **required/** folder for the furnished model. Print every required STL once, except **19_flush_joint_pin_PRINT_6.stl**, which needs **six copies**.','','| Required file | Copies | Size (mm) |','|---|---:|---|']
    for row in required:lines.append(f"| `{Path(row['archive_path']).name}` | **{row['quantity']}** | {' × '.join(f'{v:g}' for v in row['dimensions_mm'])} |")
    lines.extend(['','**Total: 13 architectural pieces + 6 flush pins + 1 elevator stop pin = 20 pieces.**','','Do not print the plain and furnished versions of the same floor. `alternatives/blank_floors/` contains one-for-one substitutes if you prefer lower-support empty rooms. `optional/21_fit_coupon.stl` is useful for checking tolerances but is not mandatory.','','All required parts are strictly below 175 mm on every axis. Overall assembly: 168 × 244 × 393 mm. Import at 100% in millimetres. See `ASSEMBLY.md` for orientation, supports, tolerances and assembly. Furnished desktops may need localized supports; plain floors and roof have flat bed faces.','','`print_manifest.json` is the authoritative file/quantity list and includes SHA-256 hashes. `reference/AERIE_IV_furnished.glb` is a viewing reference, not a single-piece print. Geometry was checked; the model has not been physically printed.'])
    guide=(MODEL/'ASSEMBLY.md').read_text(encoding='utf-8')
    guide=guide.replace('`furnished/F1_furnished_floor.stl`, `F2_furnished_floor.stl`, or `F3_furnished_floor.stl`','`required/F1_furnished_floor.stl`, `required/F2_furnished_floor.stl`, or `required/F3_furnished_floor.stl`')
    guide=guide.replace('`manifest.json` records every blank part\'s dimensions, quantity, local STL origin and assembly placement.','`print_manifest.json` records the exact mandatory file quantities, alternatives and hashes. `validation/architecture_manifest.json` records blank-part origins and assembly placements.')
    guide=guide.replace('`validation.json` records independent STL','`validation/architecture_validation.json` records independent STL')
    guide=guide.replace('`furnished/validation.json`','`validation/furnished_validation.json`')
    guide=guide.replace('`../cad/build_model.py` regenerates the blank architecture. `../cad/validate_model.py` rechecks it.','The project repository\'s `cad/build_model.py` regenerates the blank architecture and `cad/validate_model.py` rechecks it; source is delivered in the repository rather than this print-only ZIP.')
    sources['validation/architecture_manifest.json']=MODEL/'manifest.json'
    sources['validation/architecture_validation.json']=MODEL/'validation.json'
    sources['validation/furnished_validation.json']=MODEL/'furnished/validation.json'
    sources['reference/AERIE_IV_furnished.glb']=MODEL/'furnished/AERIE_IV_furnished.glb'
    encoded_manifest=json.dumps(manifest,indent=2).encode('utf-8')
    def write_bytes(z,path,data):
        info=zipfile.ZipInfo(PREFIX+'/'+path,date_time=(2026,12,7,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,data)
    with zipfile.ZipFile(DEST,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for arc,path in sorted(sources.items()):write_bytes(z,arc,path.read_bytes())
        write_bytes(z,'print_manifest.json',encoded_manifest)
        write_bytes(z,'PRINT_LIST.md','\n'.join(lines).encode('utf-8'))
        write_bytes(z,'ASSEMBLY.md',guide.encode('utf-8'))
    with zipfile.ZipFile(DEST) as z:
        assert z.testzip() is None
        archive=json.loads(z.read(PREFIX+'/print_manifest.json'))
        assert archive['mandatory_printed_pieces']==20
        for row in required+alternatives+optional:
            assert hashlib.sha256(z.read(PREFIX+'/'+row['archive_path'])).hexdigest()==row['sha256']
        assert len([n for n in z.namelist() if '/required/' in n and n.endswith('.stl')])==15
    (MODEL/'print_manifest.json').write_bytes(encoded_manifest)
    (MODEL/'PRINT_LIST.md').write_text('\n'.join(lines),encoding='utf-8',newline='\n')
    print(json.dumps({'zip':str(DEST),'required_STL_designs':15,'required_printed_pieces':20,'largest_axis_mm':manifest['maximum_required_part_axis_mm'],'blank_floor_alternatives':3,'optional_coupon':1,'furnished_floor_interface_match':'passed','zip_integrity':'passed','mandatory_part_hashes':'passed'},indent=2))

if __name__=='__main__':main()
