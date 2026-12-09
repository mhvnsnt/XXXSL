import bpy, json, sys, os
from mathutils import Vector

def main():
    argv = sys.argv[sys.argv.index('--')+1:]
    out_json = argv[0]
    out_png = argv[1]
    data = {}
    data['blender_version_file'] = bpy.data.version
    data['objects_total'] = len(bpy.data.objects)
    objs = []
    for o in bpy.data.objects:
        e = {'name': o.name, 'type': o.type}
        if o.type == 'MESH':
            e['verts'] = len(o.data.vertices)
            e['polys'] = len(o.data.polygons)
            e['materials'] = [m.name if m else None for m in o.data.materials]
            e['modifiers'] = [{'name': m.name, 'type': m.type} for m in o.modifiers]
            e['particles'] = len(o.particle_systems)
            if o.data.shape_keys:
                kb = o.data.shape_keys.key_blocks
                e['shape_keys'] = {'count': len(kb), 'names': [k.name for k in kb]}
            else:
                e['shape_keys'] = {'count': 0, 'names': []}
            # vertex groups count
            e['vgroups'] = len(o.vertex_groups)
            # parent armature
            for m in o.modifiers:
                if m.type == 'ARMATURE' and m.object:
                    e['armature_mod'] = m.object.name
            if o.parent and o.parent.type == 'ARMATURE':
                e['parent_armature'] = o.parent.name
        if o.type == 'ARMATURE':
            bones = o.data.bones
            e['bone_count'] = len(bones)
            e['bone_names'] = [b.name for b in bones]
            e['pose_bone_count'] = len(o.pose.bones) if o.pose else 0
        objs.append(e)
    data['objects'] = objs
    # images
    imgs = []
    for im in bpy.data.images:
        imgs.append({'name': im.name, 'packed': im.packed_file is not None,
                     'filepath': im.filepath, 'size': list(im.size),
                     'source': im.source})
    data['images'] = imgs
    data['materials_total'] = len(bpy.data.materials)
    data['textures_nodes'] = len(bpy.data.textures) if hasattr(bpy.data, 'textures') else 0
    data['actions'] = [{'name': a.name, 'frame_range': list(a.frame_range)} for a in bpy.data.actions]
    data['rigidbody_world'] = bpy.context.scene.rigidbody_world is not None if bpy.context.scene else False
    data['cameras'] = [o.name for o in bpy.data.objects if o.type == 'CAMERA']
    data['lights'] = [o.name for o in bpy.data.objects if o.type == 'LIGHT']
    data['collections'] = [c.name for c in bpy.data.collections]
    data['world'] = bpy.data.worlds[0].name if bpy.data.worlds else None
    # custom props on objects hinting rig type (MHX, ARP, Rigify)
    hints = {}
    for o in bpy.data.objects:
        props = {}
        try:
            for k in o.keys():
                if k not in ('_RNA_UI',):
                    v = o[k]
                    if isinstance(v, (str, int, float)):
                        props[k] = v
        except Exception:
            pass
        if props:
            hints[o.name] = props
    data['object_custom_props'] = hints
    with open(out_json, 'w') as f:
        json.dump(data, f, indent=1, default=str)

    # ---- front render ----
    try:
        render_front(out_png)
    except Exception as ex:
        data['render_error'] = str(ex)
        with open(out_json, 'w') as f:
            json.dump(data, f, indent=1, default=str)

def render_front(out_png):
    scene = bpy.context.scene
    # make all collections visible for the picture record
    def unhide(lc):
        lc.exclude = False
        lc.hide_viewport = False
        for ch in lc.children:
            unhide(ch)
    try:
        unhide(scene.view_layers[0].layer_collection)
    except Exception:
        pass
    for o in bpy.data.objects:
        o.hide_render = False
    # world bbox from the largest skinned/armature-bound meshes only
    # (skip gizmo/helper meshes so framing is tight on the character)
    cand = []
    for o in bpy.data.objects:
        if o.type == 'MESH' and len(o.data.vertices) > 500:
            has_arm = any(m.type == 'ARMATURE' for m in o.modifiers) or (o.parent and o.parent.type == 'ARMATURE')
            cand.append((len(o.data.vertices), o, has_arm))
    pool = [c for c in cand if c[2]] or cand
    mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3)
    found = False
    for _, o, _ in pool:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
            found = True
    if not found:
        return
    center = (mins + maxs) / 2
    size = maxs - mins
    height = max(size.z, 0.1)
    width = max(size.x, 0.1)
    # create camera in front (-Y looking +Y), light
    cam_data = bpy.data.cameras.new('InspCam')
    cam = bpy.data.objects.new('InspCam', cam_data)
    scene.collection.objects.link(cam)
    dist = height * 1.9 + 1.0
    cam.location = (center.x, mins.y - dist, center.z)
    cam.rotation_euler = (1.5707963, 0, 0)
    cam_data.clip_end = dist * 10 + 100
    scene.camera = cam
    # sun light
    ld = bpy.data.lights.new('InspSun', 'SUN'); ld.energy = 3.0
    lo = bpy.data.objects.new('InspSun', ld)
    scene.collection.objects.link(lo)
    lo.rotation_euler = (0.9, 0.2, 0.4)
    ld2 = bpy.data.lights.new('InspFill', 'SUN'); ld2.energy = 1.2
    lo2 = bpy.data.objects.new('InspFill', ld2)
    scene.collection.objects.link(lo2)
    lo2.rotation_euler = (1.2, -0.3, 2.6)
    # reset pose? leave as authored (T/A pose as shipped)
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.light = 'STUDIO'
    scene.display.shading.color_type = 'MATERIAL'
    scene.render.resolution_x = 700
    scene.render.resolution_y = 900
    scene.render.film_transparent = False
    if not scene.world:
        w = bpy.data.worlds.new('InspWorld'); scene.world = w
    scene.world.color = (0.25, 0.25, 0.28)
    scene.render.filepath = out_png
    bpy.ops.render.render(write_still=True)

main()
