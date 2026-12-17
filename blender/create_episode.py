import bpy, math, os
from mathutils import Vector
OUT=os.path.abspath(os.environ.get("OUTPUT_DIR","output/blender")); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
def mat(n,c,metal=0,rough=.55,em=None,strength=0):
 m=bpy.data.materials.new(n); m.diffuse_color=(*c,1); m.use_nodes=True; p=m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value=(*c,1); p.inputs["Metallic"].default_value=metal; p.inputs["Roughness"].default_value=rough
 if em: p.inputs["Emission Color"].default_value=(*em,1); p.inputs["Emission Strength"].default_value=strength
 return m
navy=mat("Midnight sky",(.012,.025,.07)); stone=mat("Floating island",(.12,.18,.23)); ivory=mat("Lighthouse ivory",(.82,.77,.62)); red=mat("Beacon roof",(.42,.075,.09)); gold=mat("Antique brass",(.72,.39,.09),.72,.24); skin=mat("Adam skin",(.66,.36,.25)); coat=mat("Adam coat",(.035,.12,.19)); hair=mat("Adam hair",(.012,.025,.04)); blue=mat("Magic blue",(.08,.35,.9),.1,.2,(.08,.38,1),5); amber=mat("Lantern amber",(1,.4,.08),0,.25,(1,.22,.025),3); cloud=mat("Cloud silver",(.55,.68,.82),0,.95)
def sphere(n,loc,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=loc); o=bpy.context.object; o.name=n; o.scale=scale; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cyl(n,loc,r,depth,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=depth,location=loc); o=bpy.context.object; o.name=n; o.data.materials.append(m); b=o.modifiers.new("Soft edges","BEVEL"); b.width=.05; b.segments=3; o.modifiers.new("Weighted normals","WEIGHTED_NORMAL"); return o
def cube(n,loc,scale,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=n; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); b=o.modifiers.new("Rounded edges","BEVEL"); b.width=.06; b.segments=3; o.modifiers.new("Weighted normals","WEIGHTED_NORMAL"); return o
world=bpy.data.worlds.new("Twilight"); bpy.context.scene.world=world; world.use_nodes=True; world.node_tree.nodes["Background"].inputs[0].default_value=(.012,.025,.07,1); world.node_tree.nodes["Background"].inputs[1].default_value=.35
def area(n,loc,power,color,size,target):
 bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object; l.name=n; l.data.energy=power; l.data.color=color; l.data.shape="DISK"; l.data.size=size; l.rotation_euler=(Vector(target)-l.location).to_track_quat("-Z","Y").to_euler()
area("Moon key",(-7,-8,10),1700,(.42,.65,1),8,(0,0,1)); area("Warm rim",(5,4,8),2200,(1,.42,.19),7,(0,0,2))
bpy.ops.object.light_add(type="POINT",location=(0,0,5.3)); bpy.context.object.data.energy=500; bpy.context.object.data.color=(.12,.48,1); bpy.context.object.data.shadow_soft_size=2
cyl("Island crown",(0,0,0),4.3,1,stone)
bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=2.7,radius2=4,depth=3,location=(0,0,-1.7)); bpy.context.object.name="Tapered floating rock"; bpy.context.object.data.materials.append(stone)
for i in range(18):
 a=i*math.tau/18; sphere("Cloud grass",(3.7*math.cos(a),3.7*math.sin(a),.48),(.42,.38,.16),cloud)
cyl("Lighthouse foot",(0,0,.8),.9,.55,ivory); cyl("Lighthouse tower",(0,0,2.25),.62,2.6,ivory); cyl("Lantern balcony",(0,0,3.62),.9,.18,gold); cyl("Glowing lantern",(0,0,4),.72,.62,blue); cyl("Red roof",(0,0,4.43),.85,.22,red)
bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.86,radius2=.08,depth=.75,location=(0,0,4.9)); bpy.context.object.data.materials.append(red)
for a in range(4):
 ang=a*math.pi/2; cube("Lantern frame",(.68*math.cos(ang),.68*math.sin(ang),4),(.07,.07,.7),gold)
for z in (1.45,2.1,2.75): cube("Warm tower window",(0,-.626,z),(.23,.035,.35),amber)
root=bpy.data.objects.new("ADAM | character root",None); bpy.context.collection.objects.link(root)
def parent(o): o.parent=root; return o
parent(sphere("Adam coat",(0,0,0),(.48,.32,.78),coat)); parent(sphere("Adam face",(0,0,1.02),(.34,.31,.43),skin)); parent(sphere("Adam hair",(0,.015,1.29),(.37,.34,.25),hair))
for x in (-.22,-.08,.08,.22): parent(sphere("Hair locks",(x,-.12,1.39),(.13,.19,.19),hair))
for x in (-.13,.13): parent(sphere("Eyes",(x,-.296,1.08),(.045,.025,.055),navy))
for x in (-.34,.34):
 arm=parent(cube("Coat sleeve",(x,0,.1),(.2,.24,.68),coat)); arm.rotation_euler[1]=-.18 if x<0 else .18
for x in (-.19,.19): parent(cube("Boots",(x,-.015,-.72),(.24,.42,.18),navy))
root.location=(-2,-2,.95); root.keyframe_insert(data_path="location",frame=1); root.location=(-1.5,-1.5,.95); root.keyframe_insert(data_path="location",frame=240)
comp=cyl("Ancient compass",(-.72,-2,1.55),.34,.12,gold); needle=cube("Glowing compass needle",(-.72,-2,1.63),(.045,.05,.46),blue)
for o in (comp,needle):
 o.keyframe_insert(data_path="location",frame=1); o.location.z+=.24; o.keyframe_insert(data_path="location",frame=120); o.location.z-=.24; o.keyframe_insert(data_path="location",frame=240); o.rotation_euler[2]=math.tau; o.keyframe_insert(data_path="rotation_euler",frame=240)
for row in range(3):
 for i in range(12):
  x=-12+i*2.2+(row%2)*.8; y=5+row*3; z=-1.2+row*.65; o=sphere("Drifting cloud bank",(x,y,z),(1.8,.85,.58),cloud); o.keyframe_insert(data_path="location",frame=1); o.location.x-=2.2; o.keyframe_insert(data_path="location",frame=240)
sphere("Sky backdrop",(0,0,-16),(42,42,18),navy)
bpy.ops.object.camera_add(location=(8,-15,7)); cam=bpy.context.object; cam.name="Cinematic camera"; scene=bpy.context.scene; scene.camera=cam
def camera_key(f,loc,target):
 cam.location=loc; cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler(); cam.keyframe_insert(data_path="location",frame=f); cam.keyframe_insert(data_path="rotation_euler",frame=f)
camera_key(1,(8,-15,7),(0,0,2)); camera_key(120,(5,-12,6),(0,0,2.2)); camera_key(240,(2.5,-10,5.2),(0,0,2.4)); cam.data.lens=48; cam.data.dof.use_dof=True; cam.data.dof.focus_object=root; cam.data.dof.aperture_fstop=5.6
scene.frame_start=1; scene.frame_end=240; scene.render.fps=24; scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=100; scene.render.image_settings.file_format="PNG"; scene.render.image_settings.color_mode="RGB"; scene.render.film_transparent=False
engines=bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys(); scene.render.engine="BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
if hasattr(scene,"eevee"): scene.eevee.taa_render_samples=16
scene.view_settings.view_transform="AgX"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"letters_from_clouds.blend"))
scene.frame_set(120); scene.render.filepath=os.path.join(OUT,"preview.png"); bpy.ops.render.render(write_still=True)
scene.render.filepath=os.path.join(OUT,"frame_"); scene.frame_set(1); bpy.ops.render.render(animation=True)
print("BLENDER_SCENE_RENDER_COMPLETE",OUT)
