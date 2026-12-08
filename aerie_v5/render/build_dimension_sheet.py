"""CAD-derived full-size concept dimensions. Does not modify any print geometry."""
from pathlib import Path
import json, math, csv, hashlib
import numpy as np
import trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Polygon as Patch, Rectangle
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'presentation'
manifest = json.loads((ROOT/'model/manifest.json').read_text())
layout = json.loads((ROOT/'interiors/layout.json').read_text())
SCALE = 24
INK = '#273a43'
MUTED = '#64767d'
ROSE, YELLOW, WOOD = '#d98c8c', '#eadaa0', '#cfb68d'
records = []

def dim(name, value):
    inches = math.floor(value*SCALE/25.4+.5)
    text = f'{inches//12} ft {inches%12} in' if inches >= 12 else f'{inches} in'
    records.append(dict(feature=name,source_model_mm=value,full_size_inches_exact=value*SCALE/25.4,
                        rounded_full_size_inches=inches,label=text))
    return text

W,D,H = [dim(n,v) for n,v in zip(['Overall width','Overall depth','Overall height'],manifest['assembly_size_mm'])]
levels = [dim(f'Floor {i+1} elevation',v) for i,v in enumerate(manifest['floor_tops_mm'])]
pitch = dim('Floor-to-floor height',104)
room = dim('Room floor width',168)
inner = dim('Interior maximum width',158)
entry = dim('Entry opening width',50)
route = dim('Central route width',44)
deskdepth = dim('Worktop normal depth',24)
deskheight = dim('Study worktop height',32)
makerheight = dim('Maker worktop height',34)

# All view geometry uses the same projection: 0.5 paper mm per miniature mm.
# Therefore full-size / paper = 24 / 0.5 = 48 at the native 24 x 16 in SVG size.
fig = plt.figure(figsize=(24,16),facecolor='#fcfcf9')
ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,609.6); ax.set_ylim(0,406.4)
ax.set_aspect('equal'); ax.axis('off')
def text(x,y,s,size=11,color=INK,**kw):
    return ax.text(x,y,s,fontsize=size,color=color,fontfamily='DejaVu Sans',**kw)
def line(points,color=MUTED,lw=.7,**kw):
    a=np.asarray(points); ax.plot(a[:,0],a[:,1],color=color,lw=lw,**kw)
def hd(x1,x2,y,label,ref=None):
    if ref is not None:
        for x in (x1,x2): line([(x,ref),(x,y+2)])
    ax.annotate('',(x1,y),(x2,y),arrowprops=dict(arrowstyle='|-|',lw=.75,color=MUTED))
    text((x1+x2)/2,y+3,label,10,ha='center',bbox=dict(facecolor='#fcfcf9',edgecolor='none',pad=1))
def vd(y1,y2,x,label,ref):
    for y in (y1,y2): line([(ref,y),(x-2,y)])
    ax.annotate('',(x,y1),(x,y2),arrowprops=dict(arrowstyle='|-|',lw=.75,color=MUTED))
    text(x-3,(y1+y2)/2,label,10,rotation=90,ha='center',va='center',bbox=dict(facecolor='#fcfcf9',edgecolor='none',pad=1))

text(20,384,'AERIE / 2075',29,weight='bold')
text(20,371,'FULL-SIZE CONCEPT DIMENSIONS + PROPOSED MATERIALS',14)
text(589,384,'01 / DIGITAL DESIGN MODEL',11,ha='right')
text(589,373,'Whole feet + inches  |  Nominal scale 1:24',11,ha='right')
line([(20,363),(589,363)],lw=1)
text(20,354,f'Overall envelope: {W} wide × {D} deep × {H} high',12,weight='bold')

# Right-side orthographic elevation from the actual assembled CAD meshes.
scene = trimesh.load(ROOT/'model/AERIE_V_assembled.glb')
tris=[]; colors=[]; depths=[]
for node in scene.graph.nodes_geometry:
    transform, geom_name=scene.graph[node]
    mesh=scene.geometry[geom_name].copy(); mesh.apply_transform(transform)
    name=geom_name
    color=('#87674b' if 'stump' in name else YELLOW if ('roof' in name or 'tray_2' in name)
           else ROSE if 'room_tray' in name else '#939b9d')
    base=np.array(matplotlib.colors.to_rgb(color))
    for tri,normal in zip(mesh.triangles,mesh.face_normals):
        if normal[0] < -.01: continue
        tris.append(np.column_stack([105+tri[:,1]*.5,130+tri[:,2]*.5]))
        depths.append(tri[:,0].mean())
        colors.append(np.clip(base*(.78+.22*max(0,float(normal@np.array([.7,-.3,.64])))),0,1))
order=np.argsort(depths)
ax.add_collection(PolyCollection(np.asarray(tris)[order],facecolors=np.asarray(colors)[order],edgecolors='none'))
line([(20,130),(205,130)],lw=1)
vd(130,130+manifest['assembly_size_mm'][2]*.5,14,H,25)
hd(25,148.25,116,D,130)
text(90,99,'SIDE ELEVATION',13,ha='center',weight='bold')
text(90,91,'Elevator serves ground + all three floors',10,ha='center')
for i,z in enumerate(manifest['floor_tops_mm']):
    yy=130+z*.5
    line([(148,yy),(177,yy)],lw=.7)
    text(179,yy+1,f'F{i+1}  +{levels[i]}',10,va='center')
text(179,131,'GROUND  0 ft',10)
text(179,297,'Floor-to-floor',10)
text(179,290,pitch,12,weight='bold')

innerpoly=Polygon(manifest['inner_outline_xy'])
outerpoly=Polygon(manifest['outer_outline_xy'])
car_node=next(n for n in scene.graph.nodes_geometry if '09_elevator_car' in n)
car_transform,car_geometry=scene.graph[car_node]
car_mesh=scene.geometry[car_geometry].copy();car_mesh.apply_transform(car_transform)
car_plan=unary_union([Polygon(t[:,:2]) for t in car_mesh.triangles if Polygon(t[:,:2]).area>1e-6])
def drawpoly(poly,cx,cy,color,edge=INK,lw=.6):
    polys=[poly] if poly.geom_type=='Polygon' else list(poly.geoms)
    for p in polys:
        coords=np.asarray(p.exterior.coords)*.5+[cx,cy]
        ax.add_patch(Patch(coords,facecolor=color,edgecolor=edge,lw=lw))
def contour(item,back=4,front=28):
    a,b=item['contour_range']; side=item['contour_side']
    mask=box(-100,a,0,b) if side=='W' else box(0,a,100,b) if side=='E' else box(a,30,b,100)
    return innerpoly.buffer(-back).difference(innerpoly.buffer(-front)).intersection(mask)

for floor,cx in zip(layout['floors'],[285,405,525]):
    cy=281; n=floor['id']
    drawpoly(outerpoly,cx,cy,ROSE if n!=2 else YELLOW)
    drawpoly(innerpoly,cx,cy,'#eee4d2',lw=.5)
    # Ground outline is hidden by the floor finish; doorway and lift are explicit.
    ax.add_patch(Rectangle((cx-12.5,cy-43),25,5,facecolor='#eee4d2',edgecolor='none'))
    drawpoly(car_plan,cx,cy,'#d6dcdd')
    text(cx,cy-60,'LIFT',9,ha='center',va='center')
    for it in floor['items']:
        if 'contour_side' in it:
            poly=contour(it,.6,3.6) if it['kind']=='alcove' else contour(it)
        else:
            x0,y0,x1,y1=it['bounds']; poly=box(x0,y0,x1,y1)
        drawpoly(poly,cx,cy,WOOD if it['kind']=='table' else '#819297')
    for xx in (-22,22):line([(cx+xx*.5,cy-37),(cx+xx*.5,cy+16)],'#bca644',1,ls='--')
    hd(cx-11,cx+11,cy-20,route)
    hd(cx-42,cx+42,cy+47,room,cy+42)
    text(cx,345,f'FLOOR {n}',14,ha='center',weight='bold')
    subtitle=['Welcome + study','Learning lab','Makerspace'][n-1]
    text(cx,338,subtitle,11,ha='center')
    text(cx,193,f'Entry: {entry}',10,ha='center')
    text(cx,185,f'Max. clear interior: {inner}',10,ha='center')
    text(cx,177,'Curved worktop depth: '+deskdepth,10,ha='center')
    text(cx,169,'Worktop: '+(makerheight if n==3 else deskheight)+( ' / '+makerheight if n==2 else ''),10,ha='center')

text(247,151,'PLAN KEY',10,weight='bold')
text(247,143,'North is up; lift / entry is south. Dashed yellow lines mark the central route.',10)
text(247,135,'Requirement callouts R01–R18 remain on the companion photoreal floor views.',10)
text(247,127,'Wall graphics and computer equipment remain presentation details.',10)
line([(20,81),(589,81)],lw=1)
text(20,71,'PROPOSED FULL-SIZE MATERIALS',13,weight='bold')
text(20,59,'Roof + shell',11,weight='bold')
text(20,51,'Triangular standing-seam aluminum panels; insulated shell.',10)
text(20,44,'Pastel yellow roof; dusty-red / yellow / red floor bands.',10)
text(20,33,'Structure + stump',11,weight='bold')
text(20,25,'Engineered-timber frame around a central steel core;',10)
text(20,18,'reclaimed-timber bark cladding on the stump enclosure.',10)
text(221,59,'Interior + furniture',11,weight='bold')
text(221,51,'Birch-veneered worktops on powder-coated steel frames;',10)
text(221,44,'wood-look textured resilient flooring; recycled-PET felt.',10)
text(221,33,'Elevator + glazing',11,weight='bold')
text(221,25,'Gray coated-steel lift enclosure; laminated safety glazing.',10)
text(221,18,'Full-size powered lift and adjustable desks are proposed.',10)
text(428,59,'READING THIS SHEET',11,weight='bold')
text(428,51,'Dimensions describe the proposed full-size design.',10)
text(428,44,'Labels rounded to nearest whole inch; geometry unchanged.',10)
text(428,37,'All views 1:48 at original 24 × 16 in sheet size.',10)
text(428,30,'Use scale bar if resized. Materials are design proposals.',10)
text(428,23,'Print joinery / thicknesses are display simplifications.',10)
text(428,16,'Not a construction or accessibility certification drawing.',9)
# Full-size 8 ft bar = 50.8 paper mm at 1:48.
for i in range(4):ax.add_patch(Rectangle((26+i*12.7,78+265),12.7,2.2,facecolor=INK if i%2==0 else 'white',edgecolor=INK,lw=.6))
for i in (0,2,4):text(26+i*12.7,338,str(i*2)+' ft',9,ha='center')
text(91,343,'FULL-SIZE SCALE',9)

OUT.mkdir(exist_ok=True)
fig.savefig(OUT/'dimensioned_design.png',dpi=180,facecolor=fig.get_facecolor())
fig.savefig(OUT/'dimensioned_design.svg',facecolor=fig.get_facecolor())
plt.close(fig)
with (ROOT/'docs/full-size-dimensions.csv').open('w',newline='',encoding='utf-8') as f:
    writer=csv.DictWriter(f,fieldnames=list(records[0]));writer.writeheader();writer.writerows(records)
audit={'scale_factor':SCALE,'drawing_scale_at_native_size':'1:48','rounding':'nearest whole inch; exact source geometry retained',
       'max_rounding_error_inches':max(abs(r['full_size_inches_exact']-r['rounded_full_size_inches']) for r in records),
       'source_manifest_sha256':hashlib.sha256((ROOT/'model/manifest.json').read_bytes()).hexdigest(),
       'print_package_sha256':hashlib.sha256((ROOT/'AERIE_V_print_pack.zip').read_bytes()).hexdigest(),
       'dimensions':records}
assert audit['max_rounding_error_inches']<=.5
(ROOT/'docs/dimension-audit.json').write_text(json.dumps(audit,indent=2))
print(json.dumps({'overall':[W,D,H],'levels':levels,'sheet':str(OUT/'dimensioned_design.png'),'max_rounding_error_inches':audit['max_rounding_error_inches']}))
