extends SceneTree
var env_data={}
func _init(): _run()
func load_glb(p):
 var doc=GLTFDocument.new(); var st=GLTFState.new()
 var err=doc.append_from_file(p,st); print("GLB ",p," err=",err)
 return doc.generate_scene(st) if err==OK else null
func find_all(n,cls,out):
 if is_instance_of(n,cls): out.append(n)
 for c in n.get_children(): find_all(c,cls,out)
func aabb(n):
 var box=AABB(); var first=true; var mis=[]; find_all(n,MeshInstance3D,mis)
 for mi in mis:
  if not mi.visible: continue
  var b=mi.global_transform*mi.get_aabb()
  if b.size.y>0.05 and b.size.y<2.5 and b.size.x<2.0:
   box=b if first else box.merge(b); first=false
 return box
func hide_named(n,s):
 if n is MeshInstance3D and s in n.name: n.visible=false; print("HIDE ",n.name)
 for c in n.get_children(): hide_named(c,s)
func _run():
 env_data=JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/3d-show-alive/work/envelopes.json"))
 var world=Node3D.new(); root.add_child(world)
 var we=WorldEnvironment.new(); var e=Environment.new()
 e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.1,0.12,0.14)
 e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color=Color(0.85,0.87,0.9); e.ambient_light_energy=0.85
 we.environment=e; world.add_child(we)
 var sun=DirectionalLight3D.new(); sun.rotation_degrees=Vector3(-45,-25,0); sun.light_energy=1.4; world.add_child(sun)
 var fill=DirectionalLight3D.new(); fill.rotation_degrees=Vector3(-15,150,0); fill.light_energy=0.4; world.add_child(fill)
 var setn=load_glb("/home/hatch/workspace/3d-show-ep1/locker_room_set.glb")
 if setn: world.add_child(setn)
 var cam=Camera3D.new(); cam.fov=42; world.add_child(cam); cam.current=true
 var defs=[
  {"name":"kiriko","glb":"/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb","x":-1.15,"anim":"KirikoIdle","overlay":"/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb","bodyhide":"/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb","hide":"Kiriko Mesh","start":1.0,"yfix":-1.0},
  {"name":"adri","glb":"/home/hatch/workspace/3d-show-ep1/models/Adri-served.glb","x":0.0,"anim":"AdriIdle","start":3.6},
  {"name":"megami","glb":"/home/hatch/workspace/3d-show-alive/work/megami-capture.glb","x":1.15,"anim":"","start":6.4,"scale":1.5},
 ]
 var girls=[]
 for d in defs:
  var inst=Node3D.new(); inst.position=Vector3(d.x,0,0.4); world.add_child(inst)
  var body=load_glb(d.glb); inst.add_child(body)
  if d.has("hide"): hide_named(body,d.hide)
  if d.has("bodyhide"): var bh=load_glb(d.bodyhide); inst.add_child(bh)
  if d.has("overlay"): var ov=load_glb(d.overlay); inst.add_child(ov)
  if d.name=="adri" and FileAccess.file_exists("/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb"):
   var dr=load_glb("/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb"); inst.add_child(dr); print("ADRI DRESSED overlay")
  if d.name=="adri" and FileAccess.file_exists("/home/hatch/workspace/3d-show-alive/work/adri-dress.glb"):
   var dr2=load_glb("/home/hatch/workspace/3d-show-alive/work/adri-dress.glb"); inst.add_child(dr2); print("ADRI DRESS overlay")
  if d.name=="megami":
   hide_named(inst,"Full"); hide_named(inst,"Hair.001")
   var stack=[inst]
   while not stack.is_empty():
    var c=stack.pop_back()
    if c.name=="afro_Parvati": c.position+=Vector3(0,-0.42,0); print("AFRO moved")
    for ch in c.get_children(): stack.append(ch)
  if d.has("scale"): inst.scale=Vector3.ONE*d.scale
  await process_frame; await process_frame
  var box=aabb(inst); print("AABB ",d.name," ",box)
  inst.position.y-=box.position.y
  if d.has("yfix"): inst.position.y+=d.yfix
  await process_frame; box=aabb(inst); print("GROUNDED ",d.name," miny=",box.position.y," h=",box.size.y," cx=",box.get_center().x)
  inst.position.x += d.x-box.get_center().x
  var aps=[]; find_all(inst,AnimationPlayer,aps)
  var ap=aps[0] if aps.size()>0 else null
  if ap: print("ANIMS ",d.name," ",ap.get_animation_list())
  var skels=[]; find_all(inst,Skeleton3D,skels)
  print("SKELS ",d.name," ",skels.size(), " bones ", skels[0].get_bone_count() if skels.size() else 0)
  var mis=[]; find_all(inst,MeshInstance3D,mis)
  for mi in mis:
   if mi.mesh and mi.mesh.get_blend_shape_count()>0:
    var names=[]; for i in mi.mesh.get_blend_shape_count(): names.append(mi.mesh.get_blend_shape_name(i))
    print("BLEND ",d.name," ",mi.name," ",names.filter(func(s): return "Mouth" in s or "mouth" in s))
  girls.append({"d":d,"inst":inst,"ap":ap,"skels":skels,"mis":mis,"base_y":inst.position.y,"h":box.size.y})
 # probe frame
 cam.position=Vector3(0,1.35,4.6); cam.look_at(Vector3(0,1.05,0.2),Vector3.UP)
 await process_frame; await process_frame
 root.get_texture().get_image().save_png("/home/hatch/workspace/3d-show-alive/work/probe-wide.png")
 print("PROBE saved")
 if OS.get_cmdline_user_args().has("probe"): quit(); return
 # timeline 11s
 var fps=15; var total=11*fps
 for f in total:
  var t=float(f)/fps
  for gi in girls.size():
   var g=girls[gi]; var d=g.d
   if g.ap and d.anim!="" and g.ap.has_animation(d.anim):
    if not g.ap.is_playing(): g.ap.play(d.anim)
    g.ap.advance(1.0/fps)
   # procedural life: breathing bob + sway (Megami full, others subtle on top of idle)
   var amp=0.012 if d.name=="megami" else 0.004
   g.inst.position.y=g.base_y+sin(t*1.6+gi*2.1)*amp
   g.inst.rotation_degrees.y=sin(t*0.5+gi*1.7)*4.0
   # speech envelope
   var env=env_data[d.name]; var idx=int((t-d.start)*30)
   var v=0.0
   if idx>=0 and idx<env.size(): v=float(env[idx])
   # jaw bones + eyelids on every skeleton
   var blink=0.0
   var bt=fmod(t+gi*1.37,3.4)
   if bt<0.22: blink=sin(bt/0.22*PI)
   for sk in g.skels:
    for bn in ["lowerJaw"]:
     var bi=sk.find_bone(bn)
     if bi>=0:
      var rest=sk.get_bone_rest(bi)
      sk.set_bone_pose_rotation(bi,rest.basis.get_rotation_quaternion()*Quaternion(Vector3.RIGHT, v*0.38))
    for bn in ["lEyelidUpper","rEyelidUpper","eyelidUpper.L","eyelidUpper.R"]:
     var bi=sk.find_bone(bn)
     if bi>=0:
      var rest=sk.get_bone_rest(bi)
      sk.set_bone_pose_rotation(bi,rest.basis.get_rotation_quaternion()*Quaternion(Vector3.RIGHT, blink*0.55))
    if d.name=="megami":
     for bn in ["Head","Neck"]:
      var bi=sk.find_bone(bn)
      if bi>=0:
       var rest=sk.get_bone_rest(bi)
       sk.set_bone_pose_rotation(bi,rest.basis.get_rotation_quaternion()*Quaternion(Vector3.UP,sin(t*0.6)*0.08)*Quaternion(Vector3.RIGHT,sin(t*0.9)*0.04))
   # Megami mouth morphs
   if d.name=="megami":
    for mi in g.mis:
     if mi.mesh:
      for i in mi.mesh.get_blend_shape_count():
       var nm=mi.mesh.get_blend_shape_name(i)
       if nm=="ZMouth Open Vertical": mi.set_blend_shape_value(i,v*0.8)
       if nm=="Mouth Open Wide": mi.set_blend_shape_value(i,v*0.35)
  # camera: wide, slow push
  var cz=lerpf(4.6,3.9,t/11.0)
  cam.position=Vector3(sin(t*0.25)*0.15,1.35,cz); cam.look_at(Vector3(0,1.05,0.2),Vector3.UP)
  await process_frame; await process_frame
  root.get_texture().get_image().save_jpg("/home/hatch/workspace/3d-show-alive/work/frames/f%04d.jpg"%f,0.85)
 print("DONE"); quit()
