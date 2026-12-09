"""Valentina skin glTF twins + fix_export driver.

The author's four 'Valentina Skin - *' materials are layered overlay
shaders (skin color mixed with Dirt / Wet Skin / Veins / MicroSkin detail
through group nodes). Blender renders the full tree correctly, but the
glTF exporter cannot follow the mixing network and latched onto the
overlay images: attempt 1 exported Dirt as baseColorTexture, 'Wet Skin'
as metallicRoughnessTexture and 'Wet Skin Height' as normalTexture for
all four skin materials (grey mottled marble look in-engine).

Same remedy the fix pipeline already uses for Hair-BSDF materials
(hair_twin): build faithful Principled twins carrying the author's actual
per-surface maps, on the SAME material datablocks (names/slots unchanged),
in memory only — the working-copy blend is never saved.

Per-surface maps (from the author's own TEX_IMAGE nodes):
  Legs: Legs_Color / Legs_Normal            (UDIM tile 1003, repeat wrap)
  Arms: Arms_Color / Arms_Normal            (UDIM tile 1004, repeat wrap)
  Body: Body_Color / Base_Normal_Map tile1002 / Base_Roughness tile1002
  Head: Base_Color_02 / Base_Normal_Map_03 tile1001
All sampled on the render-active 'Base Multi UDIM' layer with REPEAT wrap
(the author's plain images are single UDIM tiles; wrap makes U∈[n,n+1]
land on the tile, exactly as in the author's Eevee setup).

Usage: blender -b <workcopy valentina.blend> --python twin_driver.py -- <cfg.json>
Then execs fix_export.py in-process with the same argv.
"""
import bpy, os, sys

BLEND_DIR = os.path.dirname(bpy.data.filepath)
TEX = os.path.join(BLEND_DIR, "textures")

def load_tile_image(name, filename):
    img = bpy.data.images.get(name)
    if img is None:
        img = bpy.data.images.load(os.path.join(TEX, filename))
        img.name = name
    img.colorspace_settings.name = "Non-Color"
    try:
        img.extension = "REPEAT"
    except Exception:
        pass
    return img

def get_img(name):
    img = bpy.data.images[name]
    try:
        img.extension = "REPEAT"
    except Exception:
        pass
    return img

def rebuild(mat_name, color_img, normal_img, rough_img=None, rough_scalar=0.5):
    mat = bpy.data.materials[mat_name]
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Roughness"].default_value = rough_scalar
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = color_img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if normal_img is not None:
        ntex = nt.nodes.new("ShaderNodeTexImage")
        ntex.image = normal_img
        nmap = nt.nodes.new("ShaderNodeNormalMap")
        nt.links.new(ntex.outputs["Color"], nmap.inputs["Color"])
        nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    if rough_img is not None:
        rtex = nt.nodes.new("ShaderNodeTexImage")
        rtex.image = rough_img
        nt.links.new(rtex.outputs["Color"], bsdf.inputs["Roughness"])
    print("TWIN rebuilt", mat_name, "color=", color_img.name,
          "normal=", normal_img.name if normal_img else None,
          "rough=", rough_img.name if rough_img else rough_scalar)

body_normal = load_tile_image("Base_Normal_Map@tile1002", "Base_Normal_Map.1002.jpg")
head_normal = load_tile_image("Base_Normal_Map_03@tile1001", "Base_Normal_Map_03.1001.jpg")
body_rough = load_tile_image("Base_Roughness@tile1002", "Base_Roughness.1002.jpg")

rebuild("Valentina Skin - Legs", get_img("Legs_Color"), get_img("Legs_Normal"))
rebuild("Valentina Skin - Arms", get_img("Arms_Color"), get_img("Arms_Normal"))
rebuild("Valentina Skin - Body", get_img("Body_Color"), body_normal, rough_img=body_rough)
rebuild("Valentina Skin - Head", get_img("Base_Color_02"), head_normal)

# hand off to the standard fix pipeline, same argv contract
FIX = "/home/hatch/workspace/xxxsl-game/defect-study/fix/fix_export.py"
exec(compile(open(FIX).read(), FIX, "exec"))
