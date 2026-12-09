import bpy
rig = bpy.data.objects["Female Rig"]
print("bones:", len(rig.data.bones), "| neutral_bone in rig:", "neutral_bone" in rig.data.bones)
if "neutral_bone" in rig.data.bones:
    b = rig.data.bones["neutral_bone"]
    print("parent:", b.parent.name if b.parent else None, "| use_deform:", b.use_deform)
