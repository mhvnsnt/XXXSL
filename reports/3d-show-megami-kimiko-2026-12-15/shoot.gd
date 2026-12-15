extends SceneTree
const OUT := "/home/hatch/workspace/3d-show-casting/pictures"
const PWA := "/home/hatch/workspace/3d-show-casting/landing/pwa/examples"
func _init() -> void: _run()
func _load(p:String)->Node3D:
	var doc:=GLTFDocument.new(); var st:=GLTFState.new()
	var err:=doc.append_from_file(p,st); print("GLB ",p," err=",err)
	if err!=OK: return null
	return doc.generate_scene(st) as Node3D
func _aabb(n:Node)->AABB:
	var box:=AABB(); var first:=true; var stack:Array[Node]=[n]
	while not stack.is_empty():
		var c:Node=stack.pop_back()
		if c is MeshInstance3D and (c as MeshInstance3D).visible:
			var mi:=c as MeshInstance3D; var b:AABB=mi.global_transform*mi.get_aabb()
			if b.size.y>0.01:
				box=b if first else box.merge(b); first=false
		for ch in c.get_children(): stack.append(ch)
	return box
func _find_anim(n:Node)->AnimationPlayer:
	if n is AnimationPlayer: return n
	for c in n.get_children():
		var r:=_find_anim(c)
		if r: return r
	return null
func _skels(n:Node,out:Array)->void:
	if n is Skeleton3D: out.append(n)
	for c in n.get_children(): _skels(c,out)
func _copy_pose(inst:Node)->void:
	var sk:Array=[]; _skels(inst,sk)
	if sk.size()<2: return
	var src:Skeleton3D=sk[0]
	for k in range(1,sk.size()):
		var dst:Skeleton3D=sk[k]
		for i in dst.get_bone_count():
			var nm:=dst.get_bone_name(i); var j:=src.find_bone(nm)
			if j>=0:
				dst.set_bone_pose_position(i,src.get_bone_pose_position(j))
				dst.set_bone_pose_rotation(i,src.get_bone_pose_rotation(j))
				dst.set_bone_pose_scale(i,src.get_bone_pose_scale(j))
func _run() -> void:
	DirAccess.make_dir_recursive_absolute(OUT)
	DirAccess.make_dir_recursive_absolute(OUT+"/frames")
	var world:=Node3D.new(); root.add_child(world)
	var env:=WorldEnvironment.new(); var e:=Environment.new()
	e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.12,0.13,0.16)
	e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color=Color(0.8,0.82,0.88); e.ambient_light_energy=1.0
	env.environment=e; world.add_child(env)
	var sun:=DirectionalLight3D.new(); sun.rotation_degrees=Vector3(-50,-30,0); sun.light_energy=1.7; world.add_child(sun)
	var fill:=DirectionalLight3D.new(); fill.rotation_degrees=Vector3(-20,140,0); fill.light_energy=0.5; world.add_child(fill)
	var fm:=MeshInstance3D.new(); var plane:=PlaneMesh.new(); plane.size=Vector2(30,30); fm.mesh=plane
	var fmat:=StandardMaterial3D.new(); fmat.albedo_color=Color(0.25,0.26,0.3); fm.material_override=fmat; world.add_child(fm)
	var cam:=Camera3D.new(); cam.fov=40; world.add_child(cam); cam.current=true
	var girls=[
		{"name":"megami","glb":"/home/hatch/workspace/3d-show-casting/landing/decoded/megami-godot-png.glb","overlay":"","anim":""},
		{"name":"kimiko","glb":"/home/hatch/workspace/3d-show-casting/landing/decoded/kimiko-godot-png.glb","overlay":"/home/hatch/workspace/3d-show-casting/landing/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb","anim":"KirikoIdle"},
	]
	var only:=OS.get_cmdline_user_args()
	for g in girls:
		if only.size()>0 and not (g.name in only): continue
		var inst:=Node3D.new(); world.add_child(inst)
		var body:=_load(g.glb); if body==null: continue
		inst.add_child(body)
		if g.overlay!="":
			var ov:=_load(g.overlay)
			if ov: inst.add_child(ov); print("OVERLAY ",g.name," aabb=",_aabb(ov))
		await process_frame; await process_frame; await process_frame
		var ap:=_find_anim(inst)
		if ap: print("ANIMS ",g.name," ",ap.get_animation_list())
		if ap and g.anim!="" and ap.has_animation(g.anim): ap.play(g.anim)
		await process_frame; await process_frame; _copy_pose(inst); await process_frame
		var h:float=1.72; var cy:float=0.88
		# front full body
		cam.position=Vector3(0,cy,h*1.55); cam.look_at(Vector3(0,cy,0),Vector3.UP)
		await process_frame; await process_frame
		print("SHOT ",g.name," front ",root.get_texture().get_image().save_png(OUT+"/"+g.name+"-fullbody-front.png"))
		# three-quarter
		inst.rotation_degrees.y=35
		await process_frame; await process_frame
		print("SHOT ",g.name," tq ",root.get_texture().get_image().save_png(OUT+"/"+g.name+"-fullbody-threequarter.png"))
		inst.rotation_degrees.y=0
		# face
		cam.position=Vector3(0,1.55,0.72); cam.look_at(Vector3(0,1.52,0),Vector3.UP)
		await process_frame; await process_frame
		print("SHOT ",g.name," face ",root.get_texture().get_image().save_png(OUT+"/"+g.name+"-face.png"))
		# movement frames: slow turn + anim if any
		cam.position=Vector3(0,cy,h*1.55); cam.look_at(Vector3(0,cy,0),Vector3.UP)
		for i in 60:
			inst.rotation_degrees.y=sin(float(i)/60.0*TAU)*28.0
			await process_frame; _copy_pose(inst); await process_frame
			root.get_texture().get_image().save_png(OUT+"/frames/"+g.name+"-%03d.png"%i)
		world.remove_child(inst); inst.queue_free(); await process_frame
	print("DONE"); quit()
