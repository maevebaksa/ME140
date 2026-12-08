"""AERIE V: three fused bento trays and an occupied-clearance manual elevator.

All construction coordinates and exported STL units are millimetres. This file
contains no generated imagery; geometry is the authority for reference renders.
"""
from pathlib import Path
import json, math
import numpy as np
import trimesh as tm

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'model'
OUT.mkdir(parents=True,exist_ok=True)
PARTS={}; POS={}; NOTES={}; QTY={}; COLOR={}
FLOOR_TOPS=[65.,169.,273.]

def box(lo,hi):
    m=tm.creation.box(np.array(hi,dtype=float)-lo)
    m.apply_translation((np.array(hi,dtype=float)+lo)/2);return m
def cyl(r,h,p=(0,0,0),axis='z',n=48):
    m=tm.creation.cylinder(r,h,sections=n)
    if axis=='x':m.apply_transform(tm.transformations.rotation_matrix(math.pi/2,[0,1,0]))
    if axis=='y':m.apply_transform(tm.transformations.rotation_matrix(math.pi/2,[1,0,0]))
    m.apply_translation(p);return m
def U(*m):return tm.boolean.union(list(m),engine='manifold') if len(m)>1 else m[0].copy()
def D(a,*m):return tm.boolean.difference([a,*m],engine='manifold')
def polygon_prism(points,z,h):
    n=len(points);v=[[x,y,Z] for Z in [z,z+h] for x,y in points];f=[]
    for i in range(1,n-1):f.extend([[0,i+1,i],[n,n+i,n+i+1]])
    for i in range(n):
        j=(i+1)%n;f.extend([[i,j,n+j],[i,n+j,n+i]])
    m=tm.Trimesh(v,f);m.fix_normals();return m
def rounded_outline(r,radius):
    points=[]
    for cx,cy,start in [(r-radius,r-radius,0),(-r+radius,r-radius,90),(-r+radius,-r+radius,180),(r-radius,-r+radius,270)]:
        for angle in np.linspace(start,start+90,13):
            a=math.radians(angle);points.append([cx+radius*math.cos(a),cy+radius*math.sin(a)])
    return points

def teardrop_outline(r=84, samples=32):
    # Broad north bulb and a smooth south neck, truncated for the lift doorway.
    curves=[[(28,-84),(43,-70),(84,-43),(84,5)],[(84,5),(84,50),(49,84),(0,84)]]
    right=[]
    for control in curves:
        p=np.array(control,dtype=float)
        for t in np.linspace(0,1,samples,endpoint=False):
            right.append(((1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3])*r/84)
    right.append(np.array([0,r]))
    return [p.tolist() for p in right]+[[-p[0],p[1]] for p in right[-2::-1]]

def octagon(r,z,h,c=10):
    # Legacy API now uses the same teardrop profile for shell and mating joints.
    return polygon_prism(teardrop_outline(r),z,h)
def ring(r,ri,z,h):return D(cyl(r,h,(0,0,z+h/2)),cyl(ri,h+2,(0,0,z+h/2)))
def wall_seating_groove():
    # Recessed receiver preserves the broad flat print-bed face. Only a 2.5 mm
    # channel must bridge when its 2.25 mm deep ceiling is printed.
    return D(octagon(81.9,-.1,2.35,7.8),octagon(79.1,-1,4,7.2))
def put(name,m,p=(0,0,0),notes='',qty=1,color='#c9d9d5'):
    m.fix_normals();PARTS[name]=m;POS[name]=list(map(float,p));NOTES[name]=notes;QTY[name]=qty;COLOR[name]=color
def hole(m,x,y,top,head=True):
    m=D(m,cyl(2.15,9,(x,y,top-3)))
    if head:m=D(m,cyl(3.25,1.65,(x,y,top-.75)))
    return m
def aperture(width,low,high,chamfer,depth=12):
    # Profile is built in XY then mapped to vertical XZ; bridge top width is reduced.
    p=[[-width/2,low],[width/2,low],[width/2,high-chamfer],[width/2-chamfer,high],[-width/2+chamfer,high],[-width/2,high-chamfer]]
    m=polygon_prism(p,-depth/2,depth)
    m.apply_transform(np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1.]]));m.fix_normals();return m

# Single hollow flared stump. The inside taper supports the broad crown without
# an abrupt internal ceiling, keeping the stump printable upright without infill.
N=160; levels=[0,5,15,30,50,65,75];v=[]
for inner in [False,True]:
    for z in levels:
        for i in range(N):
            a=2*math.pi*i/N
            r=57-12*(z/75)**1.6 if inner else 61+18*(1-z/75)**3+3*(1-z/75)*max(0,math.cos(7*a+.4))**5+1.1*math.sin(29*a+.03*z)+.5*math.sin(47*a-.03*z)
            if not inner and z==75:r=61
            v.append([r*math.cos(a),r*math.sin(a),z])
f=[];L=len(levels);off=L*N
for k in range(L-1):
    for i in range(N):
        j=(i+1)%N;a=k*N+i;b=k*N+j;c=(k+1)*N+j;d=(k+1)*N+i
        f.extend([[a,b,c],[a,c,d],[off+a,off+c,off+b],[off+a,off+d,off+c]])
for i in range(N):
    j=(i+1)%N;f.extend([[i,off+j,j],[i,off+i,off+j]])
    a=(L-1)*N+i;b=(L-1)*N+j;f.extend([[a,b,off+b],[a,off+b,off+a]])
stump=tm.Trimesh(v,f);stump.fix_normals();stump_xy=[(-38,-38),(38,-38),(38,38),(-38,38)]
stump.apply_scale([1,1,.8])
stump=U(stump,*[cyl(1.9,4.5,(x,y,62.15)) for x,y in stump_xy])
put('01_hollow_bark_stump',stump,notes='Print upright. Gradually tapered hollow interior; four integral 3.8 mm alignment pegs seat in the lower floor. No separate stump pins.',color='#80583d')

def floor_mesh(base=False):
    m=octagon(84,0,5)
    # Short elevator threshold is integral: the complete tray is 168 x 174 mm.
    m=U(m,box([-28,-90,0],[28,-74,5]))
    # No separate lower-wall registration lip: walls fuse directly into this plate.
    if base:m=D(m,*[cyl(2.15,8,(x,y,2.5)) for x,y in stump_xy])
    else:m=D(m,wall_seating_groove())
    for x in [-46,46]:
        m=D(m,box([x-4.25,-90,-3],[x+4.25,-53.75,2.5]))
        # Blind receiver for the integral tower-arm peg. A 0.75 mm top skin
        # remains, so no loose pin or open screw-like counterbore is required.
        m=D(m,cyl(2.65,1.8,(x,-59,3.35)))
    return m

def wall_mesh():
    m=D(octagon(82,0,99),octagon(79,-1,101))
    door=aperture(50,-1,88,8,20);door.apply_translation([0,-81,0]);cuts=[door]
    # Openings follow the curved wall rather than rectangular room planes.
    pts=np.array(teardrop_outline(80.5,64))
    for target in [(30,75),(-30,75),(78,28),(-78,28),(70,-25),(-70,-25)]:
        i=np.argmin(np.linalg.norm(pts-np.array(target),axis=1));p=pts[i]
        tangent=pts[(i+1)%len(pts)]-pts[(i-1)%len(pts)]
        q=aperture(30,27,69,10,20)
        q.apply_transform(tm.transformations.rotation_matrix(math.atan2(tangent[1],tangent[0]),[0,0,1]))
        q.apply_translation([p[0],p[1],0]);cuts.append(q)
    m=D(m,*cuts)
    for z in [5,92]:m=U(m,D(octagon(83,z,2),octagon(81,z-1,4)))
    m=U(m,D(octagon(81.4,98.95,2.05),octagon(79.6,98,4)))
    m=D(m,door)
    for x in [-46,46]:m=D(m,box([x-4.25,-90,82],[x+4.25,-53,101]))
    return m

for i,z in enumerate(FLOOR_TOPS):
    shell=wall_mesh();shell.apply_translation([0,0,5])
    tray=U(floor_mesh(i==0),shell)
    put(f'{i+2:02d}_room_tray_{i+1}',tray,(0,0,z-5),'One fused floor-and-wall bento tray. Print flat underside on bed. Integral threshold; upper trays receive lower tray ridge in a shallow bottom groove. Blind sockets locate on tower-arm pegs. Lift vertically to detach. Local lintel supports may be needed; furnishings are replacement-tray geometry, not extra pieces.')

def organic_canopy():
    # Whale-inspired triangulated curved shell. Flat underside remains printable;
    # shallow engraved triangle seams are solid geometry, not separate panels.
    outline=np.array(teardrop_outline(86.5,12));n=len(outline)
    verts=[[0,0,0]]+[[x,y,0] for x,y in outline];faces=[];topfaces=[];rings=[]
    for i in range(n):faces.append([0,1+(i+1)%n,1+i])
    for fraction in [1.,.75,.5,.25]:
        ring=[]
        for x,y in outline:
            ring.append(len(verts))
            # Broader north dome blends down toward the narrow lift end.
            h=4.5+29*(1-fraction*fraction)**.7
            verts.append([x*fraction,24+(y-24)*fraction,h])
        rings.append(ring)
    for i in range(n):
        j=(i+1)%n;faces.extend([[1+i,1+j,rings[0][j]],[1+i,rings[0][j],rings[0][i]]])
    for outer,inner in zip(rings,rings[1:]):
        for i in range(n):
            j=(i+1)%n;topfaces.extend([[outer[i],outer[j],inner[j]],[outer[i],inner[j],inner[i]]])
    centre=len(verts);verts.append([0,24,33.5])
    for i in range(n):topfaces.append([rings[-1][i],rings[-1][(i+1)%n],centre])
    # Build recessed seams directly as a shared watertight surface. This avoids
    # tiny coincident slivers caused by intersecting cylindrical seam cutters.
    original=np.array(verts)
    for idx in range(n+1,len(verts)):verts[idx][2]-=.55
    for tri in topfaces:
        centre=original[tri].mean(axis=0);inset=[]
        for idx in tri:
            inset.append(len(verts));verts.append((original[idx]*.82+centre*.18).tolist())
        faces.append(inset)
        for i in range(3):
            j=(i+1)%3
            faces.extend([[tri[i],tri[j],inset[j]],[tri[i],inset[j],inset[i]]])
    m=tm.Trimesh(verts,faces);m.fix_normals()
    return D(m,wall_seating_groove())
roof=organic_canopy()
put('05_solar_roof',roof,(0,0,372),'Whale-inspired teardrop dome with engraved triangular panel seams, flat underside and matching recessed registration groove. One removable piece; no individual panels.',color='#52778a')

# Elevator tower: three U-shaped segments. Rails have outward stems; C-shaped
# cab guides leave those stems unobstructed. Unlike closed guide sleeves, these
# guides can pass every fixed support continuously over the full lift travel.
TOWER_HEIGHTS=[104,104,167];RAIL_X=[-35,35];RAIL_Y=-135
TOWER_JOINT_XY=[(-45,-156),(45,-156)]
def tower_segment(index):
    h=TOWER_HEIGHTS[index];zbase=sum(TOWER_HEIGHTS[:index])
    m=U(box([-49,-171,0],[-41,-130,h]),box([41,-171,0],[49,-130,h]),box([-49,-171,0],[49,-168,h]))
    # Back windows reduce material while leaving all sides one connected solid.
    q=aperture(70,12,h-12,25,8);q.apply_translation([0,-170,0]);m=D(m,q)
    for x in RAIL_X:
        m=U(m,box([x-3,-138,0],[x+3,-132,h]))
        lo,hi=(38,42) if x>0 else (-42,-38)
        m=U(m,box([lo,-136,0],[hi,-134,h]))
    # Integral segment registration pegs are outside the moving car's swept volume.
    for x,y in TOWER_JOINT_XY:
        if index>0:m=D(m,cyl(2.65,5.2,(x,y,2.5)))
        m=U(m,cyl(2.4,5.1,(x,y,h+2.45)))
    for top in FLOOR_TOPS:
        bottom=top-5
        if zbase<=bottom<zbase+h:
            t=bottom-zbase
            for side in [-1,1]:
                lo,hi=(42,50) if side>0 else (-50,-42)
                # Long 45-degree support arm reaches underneath the floor edge.
                p=[[-130,t-59.5],[-68,t+2.5],[-130,t+2.5]]
                b=polygon_prism(p,lo,hi-lo)
                b.apply_transform(np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1.]]));b.fix_normals()
                # Integral 4.8 mm peg registers the tray on the support tongue.
                b=U(b,cyl(2.4,1.6,(side*46,-73,t+3.2)))
                m=U(m,b)
            m=D(m,cyl(1.7,110,(0,-135,t-1.45),'x'))
    if index==0:
        # U-shaped base does not obstruct the ground-level cab footprint.
        m=U(m,box([-50,-174,0],[50,-168,5]),box([-50,-174,0],[-41,-95,5]),box([41,-174,0],[50,-95,5]))
    return m

for i in range(3):put(f'{6+i:02d}_elevator_tower_{i+1}',tower_segment(i),(0,14,sum(TOWER_HEIGHTS[:i])),'Print upright with flat base on bed. Two integral 4.8 mm pegs register each horizontal seam. 45-degree arms and integral pegs support and locate trays without loose pins. Seam positions keep arms above section bases. Deburr rails; C guides pass fixed outward stems.',color='#697c80')

car=box([-30,-165,0],[30,-104,5])
for x in RAIL_X:
    g=D(box([x-5.5,-140.5,0],[x+5.5,-129.5,24]),box([x-3.5,-138.5,-1],[x+3.5,-131.5,25]))
    if x>0:g=D(g,box([x+3.45,-137,-1],[x+6,-133,25]))
    else:g=D(g,box([x-6,-137,-1],[x-3.45,-133,25]))
    car=U(car,g)
# Low surrounding guards leave north exit and sufficient clear wheelchair floor.
car=U(car,box([-30,-165,4],[30,-163,22]),box([-30,-165,4],[-28,-104,22]),box([28,-165,4],[30,-104,22]))
put('09_elevator_car',car,(0,14,60),'Load onto tower from above before fitting top cap. C-shaped sleeves clear the outer rail stems; 0.5 mm running clearance per side. Manual lift only. North side opens onto each integral floor threshold.',color='#d7b36f')
# No bar crosses the car or the occupied route. This rear-and-side U cap is at
# roof height, 102 mm above the top landing, instead of the old z=312 crossbar.
cap=U(box([-49,-171,0],[49,-168,5]),box([-49,-171,0],[-41,-130,5]),box([41,-171,0],[49,-130,5]))
# Separate outboard guide keepers stop the cab sleeves lifting off the rail ends.
# They leave a 63 mm open central span; no crossbar crosses the occupied volume.
cap=U(cap,box([-42,-140.5,0],[-31.5,-129.5,5]),box([31.5,-140.5,0],[42,-129.5,5]))
for x,y in TOWER_JOINT_XY:cap=D(cap,cyl(2.65,5.2,(x,y,2.5)))
put('10_elevator_rear_cap',cap,(0,14,375),'Rear/side cap with two separated outboard guide keepers and a 63 mm open central span. No bar spans the passenger or floor-entry route. Seats over integral tower pegs. Remove to load car.',color='#697c80')

def bridge_mesh():
    m=U(box([-28,-104,0],[28,-84,5]),box([-28,-84,2.5],[28,-74,5]))
    for x in [-16,16]:m=hole(m,x,-79,5)
    # Side arms lie outside guide sleeves; the connecting crossbar is north of the cab.
    m=U(m,box([-50,-94,-5],[50,-86,0]))
    for side in [-1,1]:
        lo,hi=(42,50) if side>0 else (-50,-42)
        arm=box([lo,-130,-5],[hi,-90,0])
        arm=D(arm,box([lo-.25,-130.25,-6],[hi+.25,-120.75,-2.5]))
        arm=hole(arm,side*46,-125.5,0);m=U(m,arm)
    return m
stop=U(D(cyl(1.45,100,(0,0,0),'x'),box([-60,-5,-5],[60,5,-1.2])),box([-54,-5,-1.2],[-49,5,4]))
put('11_elevator_stop_pin',stop,notes='Print flat with D-shaped shaft flat on bed. The sole loose pin supports the manually moved cab at any of three floors. Grip permits removal while holding the cab.',color='#d7b36f')
coupon=D(box([0,0,0],[28,18,6]),cyl(2.15,8,(6,6,3)),cyl(2.65,8,(16,6,3)),box([22,3,-1],[29,10,7]))
coupon=D(coupon,cyl(3.25,1.65,(6,6,5.25)))
put('12_optional_fit_coupon',coupon,notes='Optional: verify 3.8/4.8 mm integral peg fits and 7 mm guide clearance before full prints. Not counted among eleven required pieces.',color='#697c80')

def export():
    report=[];scene=tm.Scene()
    for name,m in PARTS.items():
        m.fix_normals();n=len(m.split(only_watertight=False))
        assert m.is_watertight and m.volume>0 and n==1,(name,'mesh',n)
        assert max(m.extents)<175,(name,m.extents)
        origin=m.bounds[0].copy();q=m.copy();q.apply_translation(-origin);q.export(OUT/(name+'.stl'))
        report.append({'part':name,'dimensions_mm':m.extents.tolist(),'stl_origin_in_design':origin.tolist(),'assembly_translation':POS[name],'quantity':QTY[name],'watertight':True,'connected_components':n,'notes':NOTES[name]})
        if not name.startswith(('11_','12_')):
            a=m.copy();a.apply_translation(POS[name]);a.visual.face_colors=tm.visual.color.hex_to_rgba(COLOR[name]);scene.add_geometry(a,geom_name=name,node_name=name)
    dims=scene.bounds[1]-scene.bounds[0];assert max(dims)<=406.4,dims
    scene.export(OUT/'AERIE_V_assembled.glb')
    manifest={
        'units':'mm','assembly_bounds_mm':scene.bounds.tolist(),'assembly_size_mm':dims.tolist(),
        'floor_tops_mm':FLOOR_TOPS,'tray_scene_names':['02_room_tray_1','03_room_tray_2','04_room_tray_3'],
        'floor_footprint_mm':168,'wall_inner_xy':[-79,79],'wall_outer_xy':[-82,82],
        'inner_outline_xy':teardrop_outline(79),'outer_outline_xy':teardrop_outline(84),
        'wall_height_mm':99,'wall_total_height_with_ridge_mm':101,'fused_tray_height_mm':106,
        'wall_ridge_height_mm':2,'receiving_groove_depth_mm':2.25,'receiving_groove_profile_width_mm':2.8,
        'door':{'wall':'south','center_x':0,'width':50,'jamb_height':80,'top_height':88,'top_chamfer':8},
        'windows':{'walls':['north','east','west'],'centers':[-40,40],'width':30,'sill':27,'top':69,'top_chamfer':10},
        'roof_top_mm':float(roof.bounds[1,2]+372),'roof_style':'Bálna-inspired thick airfoil canopy with rounded north shoulder and long south taper, flat underside','room_corner_style':'continuous teardrop with broad north bulb and narrowed south lift entrance','tower_cap_underside_mm':375,'tower_cap_top_mm':380,
        'tower_section_pitches_mm':TOWER_HEIGHTS,'tower_seams_mm':[104,208],
        'elevator_stops_deck_bottom_mm':[0,60,164,268],
        'passenger_envelope_mm':[32,48,65],'passenger_plan_center_mm':[0,-120],
        'required_printed_pieces':11,'parts':report}
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8',newline='\n')
    print(json.dumps({'assembly_mm':dims.tolist(),'stl_designs':len(report),'main_parts':10,'total_prints_with_pins':sum(QTY.values())-1,'optional_fit_coupon':1,'max_part_axis_mm':max(max(x['dimensions_mm']) for x in report)},indent=2))
    return scene,manifest

if __name__=='__main__':export()
