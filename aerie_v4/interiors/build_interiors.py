"""Canonical layout -> printable furnished floors, GLBs, and geometry reference plans.

Run without --references-only after cad/build_model.py. All dimensions are mm.
"""
from pathlib import Path
import json, math, argparse
import numpy as np
import trimesh as tm
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
LAYOUT=json.loads((ROOT/'interiors/layout.json').read_text())
REF=ROOT/'references';REF.mkdir(exist_ok=True)
OUT=ROOT/'model/furnished';OUT.mkdir(parents=True,exist_ok=True)
FONT='C:/Windows/Fonts/segoeui.ttf'; BOLD='C:/Windows/Fonts/segoeuib.ttf'
def font(n,bold=False):return ImageFont.truetype(BOLD if bold else FONT,n)
def box(lo,hi):
    a,b=np.array(lo),np.array(hi);m=tm.creation.box(b-a);m.apply_translation((a+b)/2);return m
def union(*m):return tm.boolean.union(list(m),engine='manifold')
def furnishing(item,z):
    x0,y0,x1,y1=item['bounds'];h=item['height']
    if item['kind']=='table':
        pieces=[box([x0,y0,z+h-3],[x1,y1,z+h])]
        if x1-x0<42:
            # Small stations have no front legs: rear-supported cantilever form.
            # Preserve the exact tabletop footprint shared by all generated views.
            pieces.append(box([x0,y1-4,z-.2],[x1,y1,z+h-2.8]))
        else:
            # Larger collaborative benches retain >=32mm between paired legs.
            for x in [x0+1,x1-5]:
                for y in [y0+1,y1-5]:pieces.append(box([x,y,z-.2],[x+4,y+4,z+h-2.8]))
        return union(*pieces)
    if item['kind']=='alcove':
        return union(box([x1-3,y0,z-.2],[x1,y1,z+h]),box([x0,y1-3,z-.2],[x1,y1,z+h]))
    return box([x0,y0,z-.2],[x1,y1,z+h])

def plan(floor):
    W,H=1800,1600;im=Image.new('RGB',(W,H),'#f3f1ec');d=ImageDraw.Draw(im)
    scale=5;cx,cy=900,650
    def xy(x,y):return (cx+x*scale,cy-y*scale)
    def rect(b,fill,outline=None,width=1):
        x0,y0,x1,y1=b;d.rectangle([xy(x0,y1),xy(x1,y0)],fill=fill,outline=outline,width=width)
    def octagon(r,ch,fill):
        pts=[(-r+ch,-r),(r-ch,-r),(r,-r+ch),(r,r-ch),(r-ch,r),(-r+ch,r),(-r,r-ch),(-r,-r+ch)]
        d.polygon([xy(*p) for p in pts],fill=fill)
    d.text((65,35),f'AERIE IV / FLOOR {floor["id"]}',font=font(40,True),fill='#173b3b')
    d.text((65,90),floor['name'],font=font(28),fill='#345b59')
    d.text((1490,70),'NORTH ↑',font=font(25,True),fill='#345b59')
    octagon(84,10,'#8e9b95');octagon(82,10,'#c5d0c7');octagon(79,8,'#dad8d1')
    # Window apertures: graphic plan convention at the exact model locations.
    for c in [-40,40]:
        rect([c-19,79,c+19,82],'#8da8ad')
        rect([79,c-19,82,c+19],'#8da8ad')
        rect([-82,c-19,-79,c+19],'#8da8ad')
    rect([-25,-83,25,-76],'#dad8d1')
    # Visual-only yellow floor markings: never printed as loose tiny parts.
    for x in [-22,22]:d.line([xy(x,-76),xy(x,40)],fill='#d3a526',width=5)
    d.text(xy(-15,-17),'CLEAR',font=font(18,True),fill='#8a7226')
    d.text(xy(-15,-22),'ROUTE',font=font(18,True),fill='#8a7226')
    # Bridge and cab geometry envelopes match CAD freeze.
    rect([-28,-90,28,-82],'#b6c2bd',outline='#6d817b',width=2)
    rect([-30,-151,30,-90],'#889c95',outline='#526c64',width=3)
    rect([-27,-148,27,-93],'#d2d5cf')
    for x in [-35,35]:rect([x-3,-124,x+3,-118],'#4b6560')
    d.text((cx-92,1490),'ELEVATOR / SOUTH',font=font(21,True),fill='#345b59')
    # Draw alcove partition before the desk within it.
    for item in floor['items']:
        x0,y0,x1,y1=item['bounds']
        if item['kind']=='alcove':
            rect([x1-3,y0,x1,y1],'#598984');rect([x0,y1-3,x1,y1],'#598984')
        else:
            rect(item['bounds'],'#c9ac7e' if item['kind']=='table' else '#879990',outline='#5d7166',width=2)
            # No invented decorative equipment in geometry references.
    # Outside-room labels with leaders and unambiguous furniture IDs.
    left=[];right=[]
    for item in floor['items']:
        x0,y0,x1,y1=item['bounds'];(left if (x0+x1)/2<0 else right).append(item)
    for items,side in [(sorted(left,key=lambda q:-(q['bounds'][1]+q['bounds'][3])),0),(sorted(right,key=lambda q:-(q['bounds'][1]+q['bounds'][3])),1)]:
        ys=np.linspace(275,1030,len(items))
        for item,ty in zip(items,ys):
            x0,y0,x1,y1=item['bounds'];anchor=xy((x0+x1)/2,(y0+y1)/2)
            tx=40 if side==0 else 1370;lineend=(425 if side==0 else 1360,ty+10)
            d.line([anchor,lineend],fill='#426860',width=2);d.ellipse([anchor[0]-4,anchor[1]-4,anchor[0]+4,anchor[1]+4],fill='#426860')
            d.text((tx,ty-32),item['id'],font=font(25,True),fill='#173b3b')
            # Wrap short names to avoid any overlap with room footprint.
            words=item['name'].split();lines=[];line=''
            for word in words:
                if len(line+' '+word)>24:lines.append(line);line=word
                else:line=(line+' '+word).strip()
            if line:lines.append(line)
            for k,t in enumerate(lines):d.text((tx,ty+k*25),t,font=font(21),fill='#345b59')
            d.text((tx,ty+len(lines)*25+5),', '.join(item['requirements']),font=font(18),fill='#776d51')
    d.text((65,1555),'Geometry reference • exact layout.json positions • no decorative props or people • not an ADA certification',font=font(19),fill='#5e6d65')
    im.save(REF/f'floor_{floor["id"]}_geometry.png')

def raster(scene,path,center=(0,-35,190),scale=2.4,W=1600,H=1600,title='AERIE IV / THREE FLOORS',subtitle='Elevator to every floor • removable room modules • no ramps',azimuth=-55,elevation=25):
    im=np.full((H,W,3),[239,241,236],dtype=np.uint8);depth=np.full((H,W),-np.inf)
    az,el=np.radians([azimuth,elevation]);view=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
    right=np.array([-np.sin(az),np.cos(az),0]);up=np.cross(view,right);light=np.array([-.35,-.65,.85]);light/=np.linalg.norm(light)
    for m in scene.geometry.values():
        v=m.vertices-np.array(center);p=np.column_stack([v@right*scale+W/2,-v@up*scale+H/2+50,v@view]);rgb=m.visual.face_colors[:,:3]
        for i,face in enumerate(m.faces):
            if m.face_normals[i]@view < -1e-7:continue
            a,b,c=p[face];x0=max(0,int(np.floor(min(a[0],b[0],c[0]))));x1=min(W-1,int(np.ceil(max(a[0],b[0],c[0]))));y0=max(0,int(np.floor(min(a[1],b[1],c[1]))));y1=min(H-1,int(np.ceil(max(a[1],b[1],c[1]))))
            if x1<x0 or y1<y0:continue
            den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(den)<1e-10:continue
            Y,X=np.mgrid[y0:y1+1,x0:x1+1];X=X+.5;Y=Y+.5
            u=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/den;vv=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/den;w=1-u-vv
            z=u*a[2]+vv*b[2]+w*c[2];buf=depth[y0:y1+1,x0:x1+1];mask=(u>=-1e-6)&(vv>=-1e-6)&(w>=-1e-6)&(z>buf)
            im[y0:y1+1,x0:x1+1][mask]=np.clip(rgb[i]*(.5+.5*max(0,m.face_normals[i]@light)),0,255).astype(np.uint8);buf[mask]=z[mask]
    img=Image.fromarray(im);d=ImageDraw.Draw(img)
    if title:d.text((65,40),title,font=font(38,True),fill='#173b3b')
    if subtitle:d.text((65,95),subtitle,font=font(23),fill='#345b59')
    img.save(path)

def build_furnished():
    source=ROOT/'model/AERIE_IV_assembled.glb'
    if not source.exists():raise FileNotFoundError(f'Run cad/build_model.py first: {source}')
    scene=tm.load(source,force='scene');print('Scene names:',list(scene.geometry))
    # Agent-generated GLB stores meshes in world coordinates; apply scene transforms defensively.
    world=tm.Scene()
    for node in scene.graph.nodes_geometry:
        transform,name=scene.graph[node];m=scene.geometry[name].copy();m.apply_transform(transform);world.add_geometry(m,geom_name=name,node_name=name)
    records=[]
    for floor in LAYOUT['floors']:
        f=floor['id'];name={1:'02_floor_1',2:'04_floor_2',3:'06_floor_3'}[f]
        # Support a .stl suffix if the source exporter assigns it.
        matches=[n for n in world.geometry if n==name or n.startswith(name)]
        if len(matches)!=1:raise ValueError((name,matches,list(world.geometry)))
        actual=matches[0];base=world.geometry[actual].copy();z=floor['walking_z']
        furniture=[furnishing(item,z) for item in floor['items']]
        # A 32 x48mm footprint fits down the central room route; no invented wheelchair.
        for route_y in np.arange(-55,16,2):
            gauge=box([-16,route_y-24,z+.05],[16,route_y+24,z+20])
            for item,part in zip(floor['items'],furniture):
                if np.all(np.minimum(gauge.bounds[1],part.bounds[1])-np.maximum(gauge.bounds[0],part.bounds[0])>.001):
                    hit=tm.boolean.intersection([gauge,part],engine='manifold')
                    assert not len(hit.faces) or hit.volume<.02,('central route',f,item['id'],route_y)
        m=union(base,*furniture);m.fix_normals()
        assert m.is_watertight and m.volume>0 and len(m.split(only_watertight=False))==1
        assert max(m.extents)<175,(name,m.extents)
        # Validate wall and other structural fit for this floor.
        collisions=[]
        for n,b in world.geometry.items():
            if n==actual:continue
            if np.all(np.minimum(m.bounds[1],b.bounds[1])-np.maximum(m.bounds[0],b.bounds[0])>.001):
                hit=tm.boolean.intersection([m,b],engine='manifold')
                if len(hit.faces) and hit.volume>.02:collisions.append([n,float(hit.volume)])
        assert not collisions,(name,collisions)
        origin=m.bounds[0].copy();q=m.copy();q.apply_translation(-origin);q.export(OUT/f'F{f}_furnished_floor.stl')
        # Use separate colored furniture surfaces in the visual GLB; printable STL is the union above.
        base.visual.face_colors=tm.visual.color.hex_to_rgba('#c7c8bf');world.geometry[actual]=base
        single=tm.Scene();single.add_geometry(base,geom_name=name)
        for item,mesh in zip(floor['items'],furniture):
            mesh.visual.face_colors=tm.visual.color.hex_to_rgba('#5b8d87' if item['kind']=='alcove' else '#c9ac7e' if item['kind']=='table' else '#83988e')
            world.add_geometry(mesh,geom_name=item['id'],node_name=item['id']);single.add_geometry(mesh,geom_name=item['id'])
        for n,b in world.geometry.items():
            if 'wall' in n.lower() and abs(b.bounds[0,2]-z)<3:single.add_geometry(b,geom_name=n)
        single.export(OUT/f'floor_{f}_furnished.glb')
        # Geometry-only cutaway references: no labels or decorative additions.
        # Floor/furnishing coordinates remain unchanged; only display walls are clipped.
        cutaway=tm.Scene()
        for n,b in single.geometry.items():
            q=b.copy()
            if 'wall' in n.lower():
                volume=union(box([-100,-100,z-.5],[100,100,z+35]),box([-100,78,z-.5],[100,100,z+70]))
                q=tm.boolean.intersection([q,volume],engine='manifold')
                q=tm.boolean.difference([q,box([-100,-100,z+5],[100,-78,z+80])],engine='manifold')
                q.visual.face_colors=tm.visual.color.hex_to_rgba('#b6c5ba')
            cutaway.add_geometry(q,geom_name=n)
        raster(cutaway,REF/f'floor_{f}_cutaway_geometry.png',center=(0,-3,z+10),scale=6,W=1400,H=1400,title=None,subtitle=None,azimuth=-90,elevation=70)
        records.append({'floor':f,'stl':f'F{f}_furnished_floor.stl','dimensions_mm':m.extents.tolist(),'stl_origin_world_mm':origin.tolist(),'watertight':True,'connected_components':1,'structural_intersections':collisions,'central_route_32x48mm_gauge':'clear of furniture, checked every2mm along y=-55 to15','furniture_ids':[item['id'] for item in floor['items']]})
    world.export(OUT/'AERIE_IV_furnished.glb')
    (OUT/'validation.json').write_text(json.dumps({'layout_source':'interiors/layout.json','furnished_floors_replace_blank_floors':True,'additional_assembly_parts':0,'floor_records':records,'printing':'Small desks have a 4mm rear support and no front legs; larger benches use four 4mm legs with at least32mm clear width. All tops3mm. Localized removable supports under desktops may be needed; do not scale down. Blank floor alternatives avoid these furniture overhangs. No small wall decor or people printed.'},indent=2))
    raster(world,REF/'exterior_geometry.png')
    exploded=tm.Scene()
    offsets={'02_floor_1':0,'03_wall_1':50,'04_floor_2':100,'05_wall_2':150,'06_floor_3':200,'07_wall_3':250,'08_solar_roof':300}
    for name,mesh in world.geometry.items():
        q=mesh.copy()
        dz=offsets.get(name,0)
        if name.startswith('F1-'):dz=0
        if name.startswith('F2-'):dz=100
        if name.startswith('F3-'):dz=200
        dx=-135 if 'elevator' in name else 0
        q.apply_translation([dx,0,dz]);exploded.add_geometry(q,geom_name=name)
    exploded.export(OUT/'AERIE_IV_exploded.glb')
    raster(exploded,REF/'exploded_geometry.png',center=(-30,-35,330),scale=1.9,H=1800,title='AERIE IV / EXPLODED ASSEMBLY',subtitle='Actual CAD parts separated for viewing • furniture fused into removable floors')
    print('Furnished floor replacement validation passed')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--references-only',action='store_true');args=parser.parse_args()
    for floor in LAYOUT['floors']:plan(floor)
    if not args.references_only:build_furnished()
