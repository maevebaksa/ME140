"""Render the actual CAD in Blender. No generative image substitution.

Run Blender --background --python render_scene.py -- floor_1|floor_2|floor_3|exterior.
Dimensions in source GLBs are mm; one mm is rendered as 0.01 Blender units.
Only finishes, route markings and small teaching props are visual-only.
"""
from pathlib import Path
import bpy, math, json, sys
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'presentation'; OUT.mkdir(exist_ok=True)
RAW=ROOT/'render'/'raw'; RAW.mkdir(exist_ok=True)
asset=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'floor_1'
S=.01
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)

def material(name,color,rough=.6,metal=0,texture=None):
    m=bpy.data.materials.new(name);m.use_nodes=True
    n=m.node_tree.nodes;p=n.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*color,1)
    p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if texture:
        tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=38 if texture=='floor' else 6
        tex.inputs['Detail'].default_value=2
        tc=n.new('ShaderNodeTexCoord');mapping=n.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY'
        mapping.inputs[1].default_value=(1,30,3) if texture=='wood' else (1,1,1)
        m.node_tree.links.new(tc.outputs['Generated'],mapping.inputs[0]);m.node_tree.links.new(mapping.outputs[0],tex.inputs['Vector'])
        bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.12;bump.inputs['Distance'].default_value=.001
        m.node_tree.links.new(tex.outputs['Fac'],bump.inputs['Height']);m.node_tree.links.new(bump.outputs[0],p.inputs['Normal'])
        if texture=='wood':
            ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(.48,.36,.23,1);ramp.color_ramp.elements[1].color=(.69,.56,.39,1)
            m.node_tree.links.new(tex.outputs['Fac'],ramp.inputs[0]);m.node_tree.links.new(ramp.outputs[0],p.inputs['Base Color'])
    return m

M={
 'wall':material('warm mineral-white panels',(.71,.73,.72),.78),
 'floor':material('matte gray resilient floor',(.31,.34,.35),.85,texture='floor'),
 'wood':material('unfinished pale birch plywood',(.63,.51,.35),.65,texture='wood'),
 'frame':material('off-white powder-coated steel',(.65,.68,.67),.48,.15),
 'structure':material('graphite lift structure',(.10,.14,.16),.48,.25),
 'cabinet':material('stone gray cabinet',(.37,.41,.41),.6),
 'felt':material('muted blue acoustic felt',(.16,.26,.30),.95,texture='floor'),
 'roof':material('blue-black solar roof',(.045,.085,.12),.35,.3),
 'bark':material('natural bark',(.22,.12,.065),.95,texture='floor'),
 'yellow':material('ochre route edge',(.61,.42,.08),.7),
 'paper':material('off-white paper',(.82,.80,.74),.8),
 'screen':material('unlit blue-gray screen',(.075,.14,.18),.28),
 'green':material('plant leaf',(.13,.25,.08),.8),
 'clay':material('terracotta',(.36,.15,.085),.9),
}

def cube(name,lo,hi,mat,bevel=0):
    lo,hi=Vector(lo)*S,Vector(hi)*S
    bpy.ops.mesh.primitive_cube_add(size=1,location=(lo+hi)/2)
    o=bpy.context.object;o.name=name;o.dimensions=hi-lo
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(M[mat])
    if bevel:
        mod=o.modifiers.new('small manufactured edge','BEVEL');mod.width=bevel*S;mod.segments=2
        o.modifiers.new('weighted corner normals','WEIGHTED_NORMAL')
    return o

if asset=='exterior':
    path=ROOT/'model/furnished/AERIE_V_furnished.glb'
    if not path.exists():path=ROOT/'model/AERIE_V_assembled.glb'
else:path=ROOT/'references'/f'{asset}_cutaway.glb'
bpy.ops.import_scene.gltf(filepath=str(path))
for o in list(bpy.context.scene.objects):
    if o.type!='MESH':continue
    # Trimesh source uses Z-up, while GLB import assumes glTF's Y-up convention.
    o.matrix_world=Matrix.Rotation(-math.pi/2,4,'X') @ Matrix.Scale(S,4) @ o.matrix_world
    name=o.name.lower()
    key='wall'
    if '_top' in name:key='wood'
    elif '_frame' in name:key='frame'
    elif 'elevator' in name:key='structure'
    elif '_base' in name:key='floor'
    elif 'stump' in name:key='bark'
    elif 'roof' in name:key='roof'
    elif 'alcove' in name or name.endswith('-q') or '-q_' in name or 'felt' in name:key='felt'
    elif 'cabinet' in name or any(x in name for x in ['-s1','-s2','-s','-h','-f']):key='cabinet'
    o.data.materials.clear();o.data.materials.append(M[key])
    mod=o.modifiers.new('realistic edge highlight','BEVEL');mod.width=.10*S;mod.segments=2
    o.modifiers.new('weighted normals','WEIGHTED_NORMAL')

layout=json.loads((ROOT/'interiors/layout.json').read_text(encoding='utf-8'))
anchors={}
if asset!='exterior':
    f=layout['floors'][int(asset[-1])-1];z=f['walking_z']
    for x in [-22,22]:cube('floor route marking',[x-.3,-75,z+.02],[x+.3,39,z+.05],'yellow')
    for item in f['items']:
        x0,y0,x1,y1=item['bounds'];cx,cy=(x0+x1)/2,(y0+y1)/2;top=z+item['height']
        anchors[item['id']]=[cx,cy,top]
        if item['kind']=='table':
            # Modest, individually modeled objects; all are supported on the actual top.
            if item['id'] in ['F1-QD','F1-T','F1-P','F2-I1','F2-I2']:
                cube('closed notebook '+item['id'],[cx-4,cy-3,top],[cx+4,cy+3,top+.7],'paper',.15)
                cube('notebook spine '+item['id'],[cx-4,cy-3,top],[cx-3.5,cy+3,top+.75],'felt',.1)
            if item['id']=='F1-T':
                for k in range(3):cube('community brochure',[cx-7+k*5,cy-3,top],[cx-3+k*5,cy+3,top+.3],'paper')
            if item['id']=='F2-C':
                for k in range(4):cube('team task card',[cx-8+k*4,cy-5,top],[cx-5+k*4,cy+1,top+.1],'paper')
            if item['id']=='F2-C':
                for k in range(3):
                    cube('seedling pot',[cx-7+k*5,cy-2,top],[cx-3+k*5,cy+2,top+3],'clay',.3)
                    cube('seedling stem',[cx-5.3+k*5,cy-.3,top+3],[cx-4.7+k*5,cy+.3,top+7],'green')
            if item['id']=='F2-D':
                cube('demonstration base',[cx-5,cy-3,top],[cx+5,cy+3,top+1],'frame',.2)
                cube('demonstration upright',[cx-.6,cy-.6,top+1],[cx+.6,cy+.6,top+9],'frame',.2)
            if item['id']=='F3-W':
                cube('cutting mat',[cx-9,cy-8,top],[cx+9,cy+8,top+.1],'felt')
                cube('prototype upright',[cx-5,cy-4,top+.1],[cx-3,cy+4,top+6],'wood',.1)
                cube('prototype base',[cx-5,cy-4,top+.1],[cx+5,cy+4,top+1],'wood',.1)
            if item['id']=='F3-R':
                cube('robot chassis',[cx-5,cy-3,top+1],[cx+5,cy+3,top+2],'frame',.3)
                for xx in [-4,4]:
                    for yy in [-3.7,3.7]:
                        bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.017,depth=.012,location=((cx+xx)*S,(cy+yy)*S,(top+1.7)*S),rotation=(math.pi/2,0,0))
                        bpy.context.object.data.materials.append(M['frame'])
        elif item['id']=='F1-H':
            cube('interactive STEM exhibit face',[x1+.01,y0+2,z+8],[x1+.12,y1-2,top-2],'screen')
            for yy in [y0+5,y0+13,y0+21]:
                cube('exhibit timeline panel',[x1+.13,yy,z+13],[x1+.17,yy+4,top-7],'paper')
        elif item['id']=='F3-F':
            # Small enclosed fabrication machine and its visible structural frame.
            px=x0+15;py=(y0+y1)/2
            cube('fabricator base',[px-9,py-7,top],[px+9,py+7,top+2],'frame',.3)
            for xx in [-8,8]:
                for yy in [-6,6]:cube('fabricator post',[px+xx-.6,py+yy-.6,top+2],[px+xx+.6,py+yy+.6,top+18],'frame')
            cube('fabricator top',[px-9,py-7,top+17],[px+9,py+7,top+19],'frame',.3)
    target=Vector((0,0,(z+23)*S));location=target+Vector((0,-3.5,4.7));ortho=3.2
else:
    target=Vector((0,-.26,1.95));location=target+Vector((4.0,-6.0,3.0));ortho=6.8
    anchors={'elevator':[0,-130,320],'tray':[82,-20,184],'stump':[20,-45,40],'roof':[10,5,391]}

# White studio background with gentle contact shadows; avoid theatrical lighting.
floor_z=0 if asset=='exterior' else (z-5)*S-.005
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,floor_z-.01))
ground=bpy.context.object;ground.name='studio background'
ground.data.materials.append(material('warm white background',(.91,.92,.91),.8))
world=bpy.context.scene.world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.78,.83,.87,1);world.node_tree.nodes['Background'].inputs[1].default_value=.45
for name,loc,power,size in [('large window',(-3,-4,7),850,5),('soft fill',(4,1,5),500,4)]:
    bpy.ops.object.light_add(type='AREA',location=Vector(loc)+Vector((0,0,target.z)))
    o=bpy.context.object;o.name=name;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=location)
cam=bpy.context.object;cam.rotation_euler=(target-location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=ortho
scene=bpy.context.scene;scene.camera=cam
scene.render.engine='CYCLES';scene.cycles.samples=48;scene.cycles.use_denoising=True
scene.render.resolution_x=2400;scene.render.resolution_y=1800;scene.render.resolution_percentage=100
if '--preview' in sys.argv:scene.cycles.samples=12;scene.render.resolution_percentage=50
scene.render.image_settings.file_format='PNG';scene.render.filepath=str(RAW/f'{asset}.png')
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene.render.film_transparent=False
bpy.context.view_layer.update()
screen={}
for k,p in anchors.items():
    q=world_to_camera_view(scene,cam,Vector(p)*S);screen[k]=[q.x*2400,(1-q.y)*1800]
(RAW/f'{asset}_anchors.json').write_text(json.dumps(screen,indent=2),encoding='utf-8')
bpy.ops.wm.save_as_mainfile(filepath=str(RAW/f'{asset}.blend'))
bpy.ops.render.render(write_still=True)
