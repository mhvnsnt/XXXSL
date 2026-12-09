import bpy
sc = bpy.context.scene
print("compositing_node_group:", sc.compositing_node_group)
print("sequence editor:", sc.sequence_editor)
print("view transform:", sc.view_settings.view_transform, "| look:", sc.view_settings.look, "| exposure:", sc.view_settings.exposure)
print("display device:", sc.display_settings.display_device)
print("film_transparent:", sc.render.film_transparent)
print("cycles device:", sc.cycles.device, "| samples:", sc.cycles.samples)
print("use_border:", sc.render.use_border, "| use_crop:", sc.render.use_crop_to_border)
