"""AERIE V: real floor-supported T-leg furniture fused into three removable room trays.

The same object meshes feed printable unions and colored render GLBs.
"""
from pathlib import Path
import json,math
import numpy as np
import trimesh as tm
from shapely.geometry import Polygon, box as rect, LineString
from shapely import constrained_delaunay_triangles
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(__file__).resolve().parents[1]
LAYOUT=json.loads((ROOT/'interiors/layout.json').read_text())
OUT=ROOT/'model/furnished';OUT.mkdir(parents=True,exist_ok=True)
REF=ROOT/'references';REF.mkdir(exist_ok=True)
COLORS={'wood':'#c9b58d','frame':'#dddeda','floor':'#b9bbb6','walls':'#d9d5c9','acoustic':'#6e8189','cabinet':'#757c7d'}
INNER=Polygon(json.loads((ROOT/'model/manifest.json').read_text(encoding='utf-8'))['inner_outline_xy'])

def contour_mask(item):
    a,b=item['contour_range'];side=item['contour_side']
    return rect(-100,a,0,b) if side=='W' else rect(0,a,100,b) if side=='E' else rect(a,30,b,100)

def contour_plan(item,back=4,front=28):
    return INNER.buffer(-back).difference(INNER.buffer(-front)).intersection(contour_mask(item))

def extrude_plan(poly,z,h):
    verts=[];indices={};triangles=[]
    for triangle in constrained_delaunay_triangles(poly).geoms:
        ids=[]
        for x,y in list(triangle.exterior.coords)[:3]:
            key=(round(x,10),round(y,10))
            if key not in indices:indices[key]=len(verts);verts.append([x,y])
            ids.append(indices[key])
        triangles.append(ids)
    m=tm.creation.extrude_triangulation(np.array(verts),np.array(triangles),h)
    m.apply_translation([0,0,z]);return m

def contour_table(item,z):
    poly=contour_plan(item);h=item['height'];side=item['contour_side'];a,b=item['contour_range']
    frame_parts=[];centers=[]
    for t in [a+6,b-6]:
        clip=rect(-100,t-2,100,t+2) if side in ['W','E'] else rect(t-2,-100,t+2,100)
        foot=contour_plan(item,6,26).intersection(clip)
        cx,cy=foot.centroid.coords[0];centers.append([cx,cy,z-.1])
        frame_parts.extend([extrude_plan(foot,z-.25,2.75),box([cx-2,cy-2,z+2.25],[cx+2,cy+2,z+h-3]),extrude_plan(foot,z+h-5,2.1)])
    frame_parts.append(extrude_plan(contour_plan(item,6,8),z+h-3,2))
    frame=U(*frame_parts);top=extrude_plan(poly,z+h-3,3);full=U(frame,top)
    assert full.is_watertight and len(full.split())==1,item['id']
    t=(a+b)/2
    line=poly.intersection(LineString([(-100,t),(100,t)])) if side in ['W','E'] else poly.intersection(LineString([(t,-100),(t,100)]))
    x0,y0,x1,y1=line.bounds
    if side=='W':knee=box([x1-20.6,t-16,z+.05],[x1-.1,t+16,z+28.55])
    elif side=='E':knee=box([x0+.1,t-16,z+.05],[x0+20.6,t+16,z+28.55])
    else:knee=box([t-16,y0+.1,z+.05],[t+16,y0+20.6,z+28.55])
    hit=tm.boolean.intersection([knee,full],engine='manifold')
    assert not len(hit.faces) or hit.volume<.001,(item['id'],'contoured knee clearance',hit.volume)
    check={'id':item['id'],'construction':'true wall-offset curved top and two floor-supported T frames','front':item['front'],'front_width_mm':b-a,'depth_mm':24,'wall_offset_mm':4,'normal_worktop_depth_mm':24,'clear_knee_mm':[b-a-12,20.5,28.5],'floor_contact_centers_world':centers,'table_connected_components':1,'knee_collision_mm3':float(hit.volume) if len(hit.faces) else 0}
    return full,{item['id']+'_top':colored(top,'wood'),item['id']+'_frame':colored(frame,'frame')},check
def box(lo,hi):
    lo,hi=np.array(lo),np.array(hi);m=tm.creation.box(hi-lo);m.apply_translation((lo+hi)/2);return m
def U(*ms):return tm.boolean.union(list(ms),engine='manifold')
def D(a,*bs):return tm.boolean.difference([a,*bs],engine='manifold')
def colored(m,color):
    m=m.copy();m.visual.face_colors=tm.visual.color.hex_to_rgba(COLORS.get(color,color));return m
def table_coords(item,z):
    x0,y0,x1,y1=item['bounds'];a={'S':0,'N':math.pi,'E':math.pi/2,'W':-math.pi/2}[item['front']]
    width=x1-x0 if item['front'] in ['S','N'] else y1-y0
    depth=y1-y0 if item['front'] in ['S','N'] else x1-x0
    T=tm.transformations.rotation_matrix(a,[0,0,1]);T[:3,3]=[(x0+x1)/2,(y0+y1)/2,z]
    return width,depth,T
def top_mesh(w,d,h):
    # A curved desk strip follows the perimeter, with a concave approach edge.
    xs=np.linspace(-w/2,w/2,33);v=[];f=[]
    for z in [h-3,h]:
        for x in xs:
            bow=5*(1-(x/(w/2))**2)
            v.extend([[x,-d/2+bow,z],[x,d/2-5+bow,z]])
    n=2*len(xs)
    for i in range(len(xs)-1):
        a=2*i;b=a+2
        f.extend([[a,b,b+1],[a,b+1,a+1],[n+a,n+b+1,n+b],[n+a,n+a+1,n+b+1]])
        for u,vv in [(a,b),(b+1,a+1)]:f.extend([[u,n+u,n+vv],[u,n+vv,vv]])
    for a,b in [(1,0),(n-2,n-1)]:f.extend([[a,n+a,n+b],[a,n+b,b]])
    m=tm.Trimesh(v,f);m.fix_normals();return m
def furniture(item,z):
    ident=item['id'];x0,y0,x1,y1=item['bounds'];h=item['height']
    if item.get('contour_side') and item['kind']=='table':return contour_table(item,z)
    if item.get('contour_side') and item['kind']=='alcove':
        m=extrude_plan(contour_plan(item,.6,3.6),z-.25,h+.25)
        return m,{ident+'_partition':colored(m,'acoustic')},None
    if item['kind']=='table':
        w,d,T=table_coords(item,z);assert w>=44
        pieces=[]
        # Two proper T frames: long floor feet, central vertical steel columns,
        # upper bearing beams directly touching the underside of the wood top.
        for x in [-w/2+2,w/2-6]:
            shift=2.5-5*((x+2)/(w/2))**2;depth=d-5
            pieces += [box([x,-depth/2+2+shift,-.25],[x+4,depth/2-2+shift,2.5]),box([x,-2+shift,2.25],[x+4,2+shift,h-3]),box([x,-depth/2+2+shift,h-5],[x+4,depth/2-2+shift,h-2.9])]
        # A high rear stretcher connects both side frames, outside the knee approach.
        pieces.append(box([-w/2+2,d/2-6,h-3],[w/2-2,d/2-4,h-1]))
        frame=U(*pieces);top=top_mesh(w,d,h)
        full=U(frame,top)
        assert full.is_watertight and len(full.split())==1,(ident,'disconnected table')
        # 32mm wide,20.5mm deep,28.5mm high clear knee block from the designated front.
        knee=box([-16,-d/2+5.1,.05],[16,-d/2+25.6,28.55])
        hit=tm.boolean.intersection([knee,full],engine='manifold')
        assert not len(hit.faces) or hit.volume<.001,(ident,'knee obstruction',hit.volume)
        for m in [frame,top,full]:m.apply_transform(T)
        supports=[]
        for x in [-w/2+2,w/2-6]:
            shift=2.5-5*((x+2)/(w/2))**2
            p=np.array([x+2,shift,-.1,1])@T.T;supports.append(p[:3].tolist())
        return full,{ident+'_top':colored(top,'wood'),ident+'_frame':colored(frame,'frame')},{'id':ident,'construction':'two floor-supported T-frames with rear stretcher','front':item['front'],'front_width_mm':w,'depth_mm':d,'clear_knee_mm':[w-12,20.5,28.5],'floor_contact_centers_world':supports,'table_connected_components':1,'knee_collision_mm3':float(hit.volume) if len(hit.faces) else 0}
    if item['kind']=='alcove':
        lo=x0 if item.get('back')=='W' else x1-3
        m=U(box([lo,y0,z-.25],[lo+3,y1,z+h]),box([x0,y1-3,z-.25],[x1,y1,z+h]));return m,{ident+'_partition':colored(m,'acoustic')},None
    body=box([x0,y0,z-.25],[x1,y1,z+h-2]);top=box([x0,y0,z+h-2],[x1,y1,z+h])
    return U(body,top),{ident+'_body':colored(body,'cabinet'),ident+'_top':colored(top,'wood' if ident=='F3-F' else 'cabinet')},None

def render(scene,path,center,scale=5.5,W=1400,H=1400,azimuth=-90,elevation=60):
    pixels=np.full((H,W,3),[241,241,236],dtype=np.uint8);depth=np.full((H,W),-np.inf)
    az,el=np.radians([azimuth,elevation]);view=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)]);right=np.array([-np.sin(az),np.cos(az),0]);up=np.cross(view,right);light=np.array([-.35,-.65,.85]);light/=np.linalg.norm(light)
    for mesh in scene.geometry.values():
        v=mesh.vertices-np.array(center);p=np.column_stack([v@right*scale+W/2,-v@up*scale+H/2,v@view]);rgb=mesh.visual.face_colors[:,:3]
        for i,face in enumerate(mesh.faces):
            if mesh.face_normals[i]@view<0:continue
            a,b,c=p[face];x0=max(0,int(np.floor(min(a[0],b[0],c[0]))));x1=min(W-1,int(np.ceil(max(a[0],b[0],c[0]))));y0=max(0,int(np.floor(min(a[1],b[1],c[1]))));y1=min(H-1,int(np.ceil(max(a[1],b[1],c[1]))))
            if x1<x0 or y1<y0:continue
            den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(den)<1e-10:continue
            Y,X=np.mgrid[y0:y1+1,x0:x1+1];X=X+.5;Y=Y+.5
            u=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/den;v=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/den;w=1-u-v
            Z=u*a[2]+v*b[2]+w*c[2];buf=depth[y0:y1+1,x0:x1+1];ok=(u>=-1e-6)&(v>=-1e-6)&(w>=-1e-6)&(Z>buf)
            pixels[y0:y1+1,x0:x1+1][ok]=np.clip(rgb[i]*(.55+.45*max(0,mesh.face_normals[i]@light)),0,255).astype(np.uint8);buf[ok]=Z[ok]
    Image.fromarray(pixels).save(path)

def build():
    manifest=json.loads((ROOT/'model/manifest.json').read_text())
    interior=Polygon(manifest['inner_outline_xy'])
    source=ROOT/'model/AERIE_V_assembled.glb';scene=tm.load(source,force='scene');world=tm.Scene()
    for node in scene.graph.nodes_geometry:
        T,name=scene.graph[node];m=scene.geometry[name].copy();m.apply_transform(T);world.add_geometry(m,geom_name=name,node_name=name)
    records=[];table_checks=[];render_manifest=[];approach_checks=[]
    for fl in LAYOUT['floors']:
        f=fl['id'];z=fl['walking_z'];name=f'0{f+1}_room_tray_{f}';tray=world.geometry[name].copy();fused=[tray];colored_items={};floor_checks=[]
        for item in fl['items']:
            footprint=contour_plan(item,.6,3.6) if item['kind']=='alcove' and item.get('contour_side') else contour_plan(item) if item.get('contour_side') else rect(*item['bounds'])
            outside=footprint.difference(interior).area
            assert outside < .01,(item['id'],'furniture outside curved room',outside)
            full,objects,check=furniture(item,z);fused.append(full);colored_items.update(objects)
            if check:floor_checks.append(check);table_checks.append(check)
        # Check arriving, turning, approaching and reversing out of each desk.
        # The full occupied gauge stays outside the desk; knee space is tested
        # separately above with a low envelope beneath the curved tabletop.
        for item in fl['items']:
            if item['kind']!='table':continue
            x0,y0,x1,y1=item['bounds'];front=item['front']
            cy=(y0+y1)/2 if front in ['E','W'] else y0-26
            angle={'E':90,'W':-90,'S':0}[front]
            poses=[(0,float(y),0) for y in np.arange(-60,cy+1,2)]
            poses += [(0,cy,float(a)) for a in np.linspace(0,angle,13)]
            target=x1+26 if front=='E' else x0-26 if front=='W' else 0
            poses += [(float(x),cy,angle) for x in np.linspace(0,target,15)]
            for px,py,deg in poses:
                gauge=box([-16,-24,.02],[16,24,65.02])
                gauge.apply_transform(tm.transformations.rotation_matrix(math.radians(deg),[0,0,1]))
                gauge.apply_translation([px,py,z])
                for obstacle in fused:
                    if np.all(np.minimum(gauge.bounds[1],obstacle.bounds[1])-np.maximum(gauge.bounds[0],obstacle.bounds[0])>.001):
                        hit=tm.boolean.intersection([gauge,obstacle],engine='manifold')
                        assert not len(hit.faces) or hit.volume<.02,(item['id'],'occupied desk approach collision',px,py,deg,float(hit.volume))
            approach_checks.append({'id':item['id'],'occupied_gauge_mm':[32,48,65],'poses_checked':len(poses),'turn_degrees':angle,'approach_center_xy':[target,cy],'front_clearance_mm':2,'entry_and_reverse_exit_clear':True})
        # Central wheelchair footprint route remains free of furniture.
        for yy in np.arange(-55,16,2):
            gauge=box([-16,yy-24,z+.1],[16,yy+24,z+28.5])
            for item,m in zip(fl['items'],fused[1:]):
                if np.all(np.minimum(gauge.bounds[1],m.bounds[1])-np.maximum(gauge.bounds[0],m.bounds[0])>.001):
                    hit=tm.boolean.intersection([gauge,m],engine='manifold');assert not len(hit.faces) or hit.volume<.01,('route',f,item['id'],yy)
        full=U(*fused);full.fix_normals();assert full.is_watertight and full.volume>0 and len(full.split())==1
        assert max(full.extents)<175,(name,full.extents)
        overlaps=[]
        for n,b in world.geometry.items():
            if n==name:continue
            if np.all(np.minimum(full.bounds[1],b.bounds[1])-np.maximum(full.bounds[0],b.bounds[0])>.001):
                hit=tm.boolean.intersection([full,b],engine='manifold')
                if len(hit.faces) and hit.volume>.02:overlaps.append([n,float(hit.volume)])
        assert not overlaps,(name,overlaps)
        origin=full.bounds[0].copy();p=full.copy();p.apply_translation(-origin);p.export(OUT/f'F{f}_furnished_room_tray.stl')
        # Split render-only architectural materials without changing printable geometry.
        base=tm.boolean.intersection([tray,box([-200,-200,z-10],[200,200,z])],engine='manifold')
        # Move the display-only split 0.01 mm above the shared plane to avoid
        # zero-thickness coincident floor faces from exact coplanar booleans.
        # Printable full is exported above and is unaffected.
        walls=tm.boolean.intersection([tray,box([-200,-200,z+.01],[200,200,z+110])],engine='manifold')
        single=tm.Scene();single.add_geometry(colored(base,'floor'),geom_name=f'floor_{f}_base',node_name=f'floor_{f}_base');single.add_geometry(colored(walls,'walls'),geom_name=f'floor_{f}_walls',node_name=f'floor_{f}_walls')
        for n,m in colored_items.items():single.add_geometry(m,geom_name=n,node_name=n)
        single.export(OUT/f'floor_{f}_furnished.glb')
        # Actual geometry, clipped for viewing only; north75,sides30,south5.
        cutvol=U(box([-200,-200,z-.1],[200,200,z+20]),box([-200,46,z-.1],[200,200,z+75]))
        cutwalls=tm.boolean.intersection([walls,cutvol],engine='manifold');cutwalls=D(cutwalls,box([-200,-200,z+5],[200,-78,z+110]))
        cut=tm.Scene();cut.add_geometry(colored(base,'floor'),geom_name=f'floor_{f}_base',node_name=f'floor_{f}_base');cut.add_geometry(colored(cutwalls,'walls'),geom_name=f'floor_{f}_walls_cutaway',node_name=f'floor_{f}_walls_cutaway')
        for n,m in colored_items.items():cut.add_geometry(m,geom_name=n,node_name=n)
        cut.export(REF/f'floor_{f}_cutaway.glb')
        render(cut,REF/f'floor_{f}_cutaway_geometry.png',(0,-3,z+15))
        # Close construction reference at35degrees: actual top/frame objects, no invented props.
        table_item=next(i for i in fl['items'] if i['kind']=='table')
        _,objects,_=furniture(table_item,z);detail=tm.Scene()
        for n,m in objects.items():detail.add_geometry(m,geom_name=n)
        b=table_item['bounds'];detail.add_geometry(colored(box([b[0]-4,b[1]-4,z-.5],[b[2]+4,b[3]+4,z]),'floor'),geom_name='floor_contact_plane')
        render(detail,REF/f'floor_{f}_table_construction.png',((b[0]+b[2])/2,(b[1]+b[3])/2,z+15),scale=16,W=1200,H=1000,azimuth=-55,elevation=30)
        # Full visual model keeps color-separated architecture and table top/frame objects.
        world.delete_geometry(name)
        for n,m in single.geometry.items():world.add_geometry(m,geom_name=n,node_name=n)
        records.append({'floor':f,'stl':f'F{f}_furnished_room_tray.stl','dimensions_mm':full.extents.tolist(),'stl_origin_world_mm':origin.tolist(),'watertight':True,'connected_components':1,'structural_intersections':overlaps,'central_route_gauge':'32x48x28.4mm clear, sampled every2mm','tables':floor_checks})
        render_manifest.append({'floor':f,'world_walking_z':z,'glb':f'references/floor_{f}_cutaway.glb','object_names':list(cut.geometry),'bounds_source':'interiors/layout.json'})
    world.export(OUT/'AERIE_V_furnished.glb')
    (OUT/'validation.json').write_text(json.dumps({'furnished_trays_replace_blank_trays':True,'additional_assembly_pieces':0,'floor_records':records,'table_count':len(table_checks),'all_tables_physically_floor_supported':True,'printing':'Fused floors+walls+T-leg furniture. Localized supports beneath table tops/bearing beams may be required. No extra printed furniture pieces.'},indent=2))
    (REF/'render_manifest.json').write_text(json.dumps(render_manifest,indent=2))
    (OUT/'desk_access_validation.json').write_text(json.dumps({'all_checks_passed':True,'method':'Full 32x48x65 occupied box: central arrival, sampled rotation, frontal approach with 2mm gap, and reversible exit along the same path. Knee insertion separately checked in furniture validation. No real-building accessibility certification.','desks':approach_checks},indent=2))
    print(json.dumps({'furnished_trays':3,'table_count':len(table_checks),'all_checks':'PASS','parts_added':0,'tray_sizes':[r['dimensions_mm'] for r in records]},indent=2))
if __name__=='__main__':build()
