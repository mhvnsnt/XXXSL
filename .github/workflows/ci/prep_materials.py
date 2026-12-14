# prep_materials.py — run INSIDE Blender on a WORKING COPY blend.
# Usage:
#   blender -b <working.blend> --python prep_materials.py -- \
#       <out_working.blend> [report.json]
#
# Why (Shadowheart run #5, 2026-12-14): export succeeded (517 joints,
# 3,486 morphs) but gate failed on material-texture wiring the
# official Khronos exporter cannot read:
#   - normal maps (eyes_n, headn) and a diffuse (headd) absent from
#     the GLB: maker node chains (Bump/group/mix/separate-combine)
#     between TEX_IMAGE and the Principled slot. The exporter only
#     carries a slot map it can recognize: direct TEX_IMAGE into
#     Base Color / Alpha / Roughness / Metallic / Emission, and
#     TEX_IMAGE -> Normal Map node -> Principled Normal.
#   - eyemoisture/tear materials exported with NO diffuse: same
#     chain-recognition limit (or no Principled at all).
#   - validator "Value 1.45 out of range" x2: a Principled factor
#     authored above the glTF [0,1] schema range (Specular IOR
#     Level is the classic: Blender soft range lets scripts set
#     1.45; KHR_materials_specular specularFactor max is 1).
#
# Repair doctrine (boss law: never degrade source, never loosen
# gate): working copy only, source blend never saved, NOTHING is
# deleted — original chain nodes stay in the tree, disconnected.
# The exact same image datablock the inventory picks for a slot is
# re-wired DIRECT into that slot, so the exporter carries the exact
# texture. Every repair and every clamp is printed + JSON-reported.
# A slot whose chain has no image pick is left exactly as authored.
import json
import os
import re
import sys

try:
    import bpy
except ImportError:  # unit tests import the pure functions only
    bpy = None

# Principled scalar inputs whose glTF schema range is [0, 1].
# Blender's UI soft ranges let makers/scripts exceed these; the
# exporter writes them through and the Khronos validator errors.
# IOR itself is NOT here: 1.45 is a legal KHR_materials_ior value.
CLAMP_01 = {
    "Metallic", "Roughness", "Alpha", "Specular IOR Level",
    "Specular Tint", "Transmission Weight", "Coat Weight",
    "Coat Roughness", "Sheen Weight", "Sheen Roughness",
    "Subsurface Weight", "Anisotropic", "Iridescence",
    "Iridescence Roughness",
}
# Slots repaired by direct TEX_IMAGE wiring when a pick exists.
DIRECT_SLOTS = ("Base Color", "Alpha", "Roughness", "Metallic",
                "Emission Color")
NORMAL_SLOTS = ("Normal", "Coat Normal")


def clamp_decision(name, value):
    """Pure: clamped value if name is a [0,1] factor out of range."""
    if name in CLAMP_01 and isinstance(value, (int, float)):
        if value < 0.0:
            return 0.0
        if value > 1.0:
            return 1.0
    return None


def normal_candidate(diffuse_name, image_names):
    """Pure: paired normal-map name for a diffuse pick, from the
    material's own slot images. headd->headn, hair_d->hair_n,
    body->body_n. Returns the image name or None."""
    if not diffuse_name:
        return None
    stem = re.sub(r"\.(png|jpe?g|tga|dds|bmp|webp|tiff?)$", "",
                  diffuse_name, flags=re.I)
    cands = []
    if stem.endswith(("d", "D")):
        cands.append(stem[:-1] + "n")
    cands += [stem + "_n", stem + "n", stem + "_normal"]
    by_lower = {n.lower(): n for n in image_names}
    for c in cands:
        if c.lower() in by_lower:
            return by_lower[c.lower()]
    return None


def walk_tex_nodes(node):
    out, visited, stack = [], set(), [node]
    while stack:
        nd = stack.pop()
        if nd is None or id(nd) in visited:
            continue
        visited.add(id(nd))
        if nd.type == "TEX_IMAGE" and nd.image:
            out.append(nd)
        for inp in nd.inputs:
            for link in inp.links:
                stack.append(link.from_node)
    return out


def pick_from_node(node, sock_name=None):
    """Semantic pick of a texture chain (same doctrine as the
    inventory in export_girl_standard.py: at Mix take first COLOR
    input, never the Factor/mask). Returns (image_name, tex_node)."""
    depth = 0
    while node is not None and depth < 12:
        depth += 1
        if node.type == "TEX_IMAGE":
            return (node.image.name if node.image else None), node
        nxt = None
        if node.type in ("MIX", "MIX_RGB"):
            for cand in ("A", "Color1", "Color", "Result"):
                inp = node.inputs.get(cand)
                if inp is not None and inp.links:
                    nxt = (inp.links[0].from_node,
                           inp.links[0].from_socket.name)
                    break
        elif node.type == "GROUP" and node.node_tree:
            for gn in node.node_tree.nodes:
                if gn.type == "GROUP_OUTPUT":
                    inp = gn.inputs.get(sock_name)
                    if inp is not None and inp.links:
                        nxt = (inp.links[0].from_node,
                               inp.links[0].from_socket.name)
                    break
        if nxt is None:
            for inp in node.inputs:
                if inp.links:
                    nxt = (inp.links[0].from_node,
                           inp.links[0].from_socket.name)
                    break
        if nxt is None:
            return None, None
        node, sock_name = nxt
    return None, None


def slot_pick(principled, slot):
    inp = principled.inputs.get(slot)
    if inp is None or not inp.links:
        return None, None, None
    link = inp.links[0]
    name, tex = pick_from_node(link.from_node, link.from_socket.name)
    return name, tex, link.from_node


def is_direct(principled, slot):
    inp = principled.inputs.get(slot)
    return bool(inp and inp.links
                and inp.links[0].from_node.type == "TEX_IMAGE")


def chain_types(node):
    seen, stack, types = set(), [node], []
    while stack:
        nd = stack.pop()
        if nd is None or id(nd) in seen:
            continue
        seen.add(id(nd))
        types.append(nd.type)
        for inp in nd.inputs:
            for link in inp.links:
                stack.append(link.from_node)
    return types


def new_tex_node(tree, image, ref_node=None):
    node = tree.nodes.new("ShaderNodeTexImage")
    node.image = image
    node.label = "XXXSL prep direct wire (exact source texture)"
    if ref_node is not None:
        for attr in ("interpolation", "extension", "projection"):
            try:
                setattr(node, attr, getattr(ref_node, attr))
            except Exception:  # noqa: BLE001 - cosmetic copy only
                pass
        vec = ref_node.inputs.get("Vector")
        if vec is not None and vec.links:
            tree.links.new(vec.links[0].from_socket,
                           node.inputs["Vector"])
    return node


def repair_material(mat, report):
    entry = {"material": mat.name, "repairs": [], "clamps": []}
    if not mat.use_nodes or mat.node_tree is None:
        entry["note"] = "no node tree; left as authored"
        report["materials"].append(entry)
        return
    tree = mat.node_tree
    principleds = [n for n in tree.nodes
                   if n.type == "BSDF_PRINCIPLED"]
    # Census every slot image (for paired-normal / diffuse rescue).
    slot_images = {}
    for pr in principleds:
        for inp in pr.inputs:
            for link in inp.links:
                for tn in walk_tex_nodes(link.from_node):
                    slot_images.setdefault(tn.image.name,
                                           set()).add(inp.name)
    if not principleds:
        # Transparent/glass-only shader (eyemoisture class): the
        # exporter finds no Principled and drops every map. Add a
        # Principled carrying the tree's first texture as diffuse +
        # alpha; original nodes stay, disconnected from output.
        tex_nodes = [n for n in tree.nodes
                     if n.type == "TEX_IMAGE" and n.image]
        outputs = [n for n in tree.nodes
                   if n.type == "OUTPUT_MATERIAL"]
        if tex_nodes and outputs:
            pr = tree.nodes.new("ShaderNodeBsdfPrincipled")
            pr.label = "XXXSL prep Principled (exporter-readable)"
            tex = new_tex_node(tree, tex_nodes[0].image,
                               tex_nodes[0])
            tree.links.new(tex.outputs["Color"],
                           pr.inputs["Base Color"])
            if "Alpha" in tex.outputs:
                tree.links.new(tex.outputs["Alpha"],
                               pr.inputs["Alpha"])
            tree.links.new(pr.outputs["BSDF"],
                           outputs[0].inputs["Surface"])
            entry["repairs"].append(
                "no Principled in source tree; added Principled "
                "with exact texture %s as diffuse+alpha"
                % tex_nodes[0].image.name)
            principleds = [pr]
        else:
            entry["note"] = "no Principled, no texture; untouched"
            report["materials"].append(entry)
            return
    for pr in principleds:
        # Clamp out-of-range [0,1] factors (unlinked scalars only;
        # a linked factor is the maker's graph, reported not cut).
        for inp in pr.inputs:
            if inp.links:
                continue
            val = getattr(inp, "default_value", None)
            fixed = clamp_decision(inp.name, val)
            if fixed is not None:
                inp.default_value = fixed
                entry["clamps"].append(
                    "%s %r -> %r (glTF schema [0,1])"
                    % (inp.name, val, fixed))
        # Direct-wire slot picks the exporter cannot recognize.
        for slot in DIRECT_SLOTS:
            if slot not in pr.inputs or is_direct(pr, slot):
                continue
            name, tex, head = slot_pick(pr, slot)
            if not name:
                continue
            node = new_tex_node(tree, bpy.data.images[name], tex)
            out = "Alpha" if slot == "Alpha" else "Color"
            tree.links.new(node.outputs[out], pr.inputs[slot])
            entry["repairs"].append(
                "%s: chain %s -> direct TEX_IMAGE %s"
                % (slot, ">".join(chain_types(head)), name))
        # Diffuse rescue: Base Color carries no pick but the
        # material's other slots hold a diffuse-class image
        # (eyemoisture/tear: map wired only into Alpha/transparent
        # branch). Wire that exact image as diffuse too.
        if "Base Color" in pr.inputs and not is_direct(pr,
                                                       "Base Color"):
            name, _tex, _head = slot_pick(pr, "Base Color")
            if not name:
                alpha_name, alpha_tex, _ = slot_pick(pr, "Alpha")
                rescue = alpha_name
                if not rescue and slot_images:
                    rescue = sorted(slot_images)[0]
                if rescue:
                    node = new_tex_node(tree,
                                        bpy.data.images[rescue],
                                        alpha_tex)
                    tree.links.new(node.outputs["Color"],
                                   pr.inputs["Base Color"])
                    entry["repairs"].append(
                        "Base Color: no diffuse pick in source "
                        "chain; wired exact material texture %s "
                        "direct (transparent-material rescue)"
                        % rescue)
        # Normal repair: exporter needs TEX_IMAGE -> Normal Map ->
        # Principled Normal, nothing in between.
        for slot in NORMAL_SLOTS:
            if slot not in pr.inputs:
                continue
            inp = pr.inputs[slot]
            ok = False
            if inp.links and inp.links[0].from_node.type == \
                    "NORMAL_MAP":
                nm = inp.links[0].from_node
                col = nm.inputs.get("Color")
                ok = bool(col and col.links and
                          col.links[0].from_node.type == "TEX_IMAGE")
            if ok:
                continue
            name, tex, head = slot_pick(pr, slot)
            if not name and slot == "Normal":
                diffuse, _t, _h = slot_pick(pr, "Base Color")
                name = normal_candidate(diffuse, slot_images)
                tex = None
                if name:
                    for tn in tree.nodes:
                        if tn.type == "TEX_IMAGE" and tn.image \
                                and tn.image.name == name:
                            tex = tn
                            break
            if not name:
                continue
            strength = 1.0
            if inp.links:
                for nd in [inp.links[0].from_node]:
                    s = nd.inputs.get("Strength")
                    if s is not None and not s.links:
                        strength = s.default_value
            node = new_tex_node(tree, bpy.data.images[name], tex)
            try:
                node.image.colorspace_settings.name = "Non-Color"
            except Exception:  # noqa: BLE001 - reported below
                entry["repairs"].append(
                    "%s: WARNING could not set Non-Color on %s"
                    % (slot, name))
            nm = tree.nodes.new("ShaderNodeNormalMap")
            nm.label = "XXXSL prep normal wire"
            nm.inputs["Strength"].default_value = strength
            tree.links.new(node.outputs["Color"],
                           nm.inputs["Color"])
            tree.links.new(nm.outputs["Normal"], pr.inputs[slot])
            entry["repairs"].append(
                "%s: chain %s -> TEX_IMAGE %s -> Normal Map "
                "(strength %r preserved)"
                % (slot,
                   ">".join(chain_types(head)) if head else "paired",
                   name, strength))
    report["materials"].append(entry)
    for line in entry["repairs"] + entry["clamps"]:
        print("PREP %s: %s" % (mat.name, line))


def main(argv):
    out_blend = argv[0]
    report_path = argv[1] if len(argv) > 1 else None
    report = {"materials": [], "census": []}
    # Census: faces per material + object visibility, so an absent
    # material (mouth cavity class) is explained, not guessed:
    # exporter skips materials assigned to zero polygons.
    faces = {}
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        slot_mats = [s.material.name if s.material else None
                     for s in ob.material_slots]
        for poly in ob.data.polygons:
            if poly.material_index < len(slot_mats):
                name = slot_mats[poly.material_index]
                if name:
                    faces[name] = faces.get(name, 0) + 1
    used_mats = {}
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        for slot in ob.material_slots:
            if slot.material is not None:
                used_mats[slot.material.name] = slot.material
                report["census"].append({
                    "object": ob.name,
                    "material": slot.material.name,
                    "faces": faces.get(slot.material.name, 0),
                    "hide_render": bool(ob.hide_render),
                    "hide_viewport": bool(ob.hide_viewport)})
    for name in sorted(used_mats):
        repair_material(used_mats[name], report)
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    n_rep = sum(len(m["repairs"]) for m in report["materials"])
    n_clamp = sum(len(m["clamps"]) for m in report["materials"])
    print("PREP done: %d materials, %d repairs, %d clamps -> %s"
          % (len(report["materials"]), n_rep, n_clamp, out_blend))
    if report_path:
        os.makedirs(os.path.dirname(report_path) or ".",
                    exist_ok=True)
        with open(report_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
        print("prep report:", report_path)
    return 0


if __name__ == "__main__" and bpy is not None:
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:]))
