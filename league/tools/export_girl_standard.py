# export_girl_standard.py — THE standard exporter (boss's order, 2026-12-05).
#
# Thin runner over the OFFICIAL Khronos glTF 2.0 exporter (io_scene_gltf2)
# that ships with Blender, driven by the LOCKED no-loss preset in
# export_preset_locked.json (same folder). It replaces the retired custom
# scripts (export_girl.py / _v2 / _v3 / _lite in .girlwork/quarantine/),
# which damaged files with bone renaming, scene pruning, and silent
# fallback retries that dropped normal maps and morphs.
#
# This script:
#   * opens the source .blend READ-ONLY (never saves it),
#   * inventories the source (every armature: bone names, parents, depth;
#     every mesh object: shape-key count excluding Basis),
#   * exports the scene with the locked preset — no renaming, no pruning,
#     no fallbacks; any exporter error FAILS the run,
#   * writes the source inventory JSON next to the GLB for gate_glb.py.
#
# Usage:
#   blender -b <source.blend> --python export_girl_standard.py -- \
#       <out.glb> <inventory.json>
#
# Exit codes: 0 = exported + inventory written (gate still decides ship);
#             2 = locked preset property missing in this Blender build;
#             3 = export failed (nothing silently degraded).
import bpy
import json
import re
import os
import struct
import sys

# ---------------------------------------------------------------- preset
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'export_preset_locked.json')) as f:
    PRESET = json.load(f)
KW = dict(PRESET['locked_kwargs'])

# Properties that MUST exist in this Blender's exporter; if the build lacks
# one, we stop instead of exporting with a silently weaker setting.
REQUIRED = ['export_def_bones', 'export_morph', 'export_skins',
            'export_rest_position_armature', 'export_apply']

argv = sys.argv[sys.argv.index('--') + 1:]
OUT, INV_PATH = argv[0], argv[1]
# Optional 3rd arg "inventory": write the source inventory and exit
# BEFORE exporting (used by the staged chain, which gates part exports
# against the FULL source inventory). Export behavior is unchanged.
INVENTORY_ONLY = len(argv) > 2 and argv[2] == 'inventory'

# ---------------------------------------------------------------- inventory
def bone_depth(bone):
    d, b = 0, bone
    while b.parent is not None:
        d += 1
        b = b.parent
    return d

inventory = {'armatures': {}, 'meshes': {}, 'source_blend': bpy.data.filepath}
# FIX 42 (Sojourn SHAPE KEYS SHORT 341<351): inventory counted
# EVERY mesh object incl. excluded-collection rig controls
# (cs_*/WGT-*) and maker-excluded variants (Sojourn_Futa-
# Separate, 20 keys) the exporter never gathers (view layer
# only). Census exportable = in view layer; excluded meshes
# NAMED in inventory, gate compares exportable keys only.
_view_layer_names = {ob.name for ob in bpy.context.view_layer.objects}
for ob in bpy.data.objects:
    if ob.type == 'ARMATURE':
        bones = {}
        max_depth = 0
        for b in ob.data.bones:
            bones[b.name] = b.parent.name if b.parent else None
            max_depth = max(max_depth, bone_depth(b))
        # FIX 86: census whether this armature actually
        # skins an exportable mesh (Millie: MILLIE 99-bone
        # rig + RIG-MILLIE 925; skin joints 926, gate
        # summed both = 1024 false BONES SHORT). Gate
        # counts skinned armatures only, excluded named;
        # old inventories keep strict sum-all.
        _skinned = sorted(
            m.name for m in bpy.data.objects
            if m.type == 'MESH'
            and m.name in _view_layer_names
            and any(mod.type == 'ARMATURE'
                    and mod.object is ob
                    for mod in m.modifiers))
        inventory['armatures'][ob.name] = {
            'bone_count': len(bones), 'bone_parents': bones,
            'max_depth': max_depth,
            'exportable': ob.name in _view_layer_names,
            'skinned_meshes': _skinned}
    elif ob.type == 'MESH':
        kb = ob.data.shape_keys.key_blocks if ob.data.shape_keys else []
        # FIX 92: wardrobe alternates (maker-excluded/hidden
        # outfit) are PRESERVED in the package, selectable
        # and fitted when chosen, default-off. They are
        # exportable/censused like the default look; only
        # node visibility separates them from default render.
        _role = ob.get('xxxsl_wardrobe_role')
        inventory['meshes'][ob.name] = {
            'shape_keys': max(0, len(kb) - 1),  # exclude Basis
            # FIX 73: names + mesh datablock so gate can name
            # exactly which morph vanished (Malevola eyes).
            'shape_key_names': [k.name for k in kb[1:]],
            'mesh_data': ob.data.name,
            'verts': len(ob.data.vertices),
            'wardrobe_role': _role,
            'default_on': ob.get('xxxsl_default_on'),
            'selectable': ob.get('xxxsl_selectable'),
            'exportable': ob.name in _view_layer_names
            or _role in ('alternate', 'default')}

# Texture inventory (2026-12-05): gate_glb.py verifies every source
# texture lands in the export. Before this, the inventory recorded no
# materials/images at all, so a texture-less export could pass the
# gate — the hole this closes. Only materials actually carried by a
# mesh in the scene are recorded.
def _walk_images(node):
    """All TEX_IMAGE nodes reachable backward from `node`."""
    out, visited, stack = [], set(), [node]
    while stack:
        nd = stack.pop()
        if id(nd) in visited:
            continue
        visited.add(id(nd))
        if nd.type == 'TEX_IMAGE' and nd.image:
            out.append(nd)
        for inp in nd.inputs:
            for l in inp.links:
                stack.append(l.from_node)
    return out


def _pick_from_node(node, sock_name=None):
    """The semantic pick of a texture chain: follow it down, at Mix
    nodes take the first COLOR input (never the Factor — a factor
    image is a mask/driver, not the slot's map), through groups and
    utility nodes."""
    depth = 0
    while node is not None and depth < 10:
        depth += 1
        if node.type == 'TEX_IMAGE':
            return node.image.name if node.image else None
        nxt = None
        if node.type in ('MIX', 'MIX_RGB'):
            for cand in ('A', 'Color1', 'Color', 'Result'):
                inp = node.inputs.get(cand)
                if inp is not None and inp.links:
                    nxt = (inp.links[0].from_node,
                           inp.links[0].from_socket.name)
                    break
        elif node.type == 'GROUP' and node.node_tree:
            for gn in node.node_tree.nodes:
                if gn.type == 'GROUP_OUTPUT':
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
            return None
        node, sock_name = nxt
    return None


def _base_color_pick(principled):
    links = principled.inputs['Base Color'].links
    if not links:
        return None
    return _pick_from_node(links[0].from_node, links[0].from_socket.name)


# Map-role classifier + no-diffuse census (run #11): COPIED
# verbatim from ci/prep_materials.py — keep in sync. Inventory
# records diffuse_pick + no_diffuse_source evidence so the gate
# passes proven solid/alpha-only materials (bra/lingerie/
# eyebrow: no diffuse map ships) while still failing a diffuse
# that existed in source but was lost in export.
ROLE_TOKENS = {
    "roughness": {"r", "rh", "rough", "roughness"},
    "normal": {"n", "nm", "norm", "normal", "normalmap", "nrrc", "nrm"},  # FIX 59 NRRC, FIX 61 nrm
    "alpha": {"a", "alpha", "opacity", "transparent",
              "transparency", "atos"},  # FIX 59 SF6 ATOS
    "diffuse": {"d", "d2", "albedo", "albd", "basecolor", "base",
                "diffuse", "color", "colour", "cm", "dif", "texture"},  # FIX 59 ALBD, FIX 61 dif/texture
    "other": {"gloss", "glossiness", "sss", "height", "bump", "displacement", "metallic",
              "metallicity", "metalness", "specular", "specularity",
              "translucency", "ao", "occlusion", "mask", "cmask", "dmask",
              "dmgmask", "msk", "msk4", "emission",  # FIX 59 SF6 masks
              "emissive", "cavity", "thickness", "sheen", "coat",
              "b", "s", "srm", "spc", "micro", "bm", "sm", "tm",
              "wetmap", "trasparency"},  # FIX 52 _B; FIX 61 DAZ _S specular/SRM/SPC/micro
}
# Capital single-letter suffix on a lowercase stem: ArmsR, HeadN,
# HairD, AccessoriesA (DAZ convention). Lowercase attached letters
# (headd) stay unclassified — 'head' would false-positive.
ROLE_SUFFIX = {"R": "roughness", "N": "normal", "D": "diffuse",
               "A": "alpha", "B": "other", "S": "other"}  # FIX 52 ArmsB; FIX 61 ArmsS specular


def classify_map_role(name):
    """Pure: map role from image name. 'Xi Yue_Rh_<UDIM>.jpg' ->
    roughness; 'ArmsD.jpg' -> diffuse; unknown names -> 'unknown'
    (eligible diffuse candidate; known non-diffuse never is)."""
    stem = re.sub(r"\.(png|jpe?g|tga|dds|bmp|webp|tiff?|exr|hdr)$",
                  "", name or "", flags=re.I)
    stem = re.sub(r"\.texout$", "", stem, flags=re.I)  # FIX 59
    stem = re.sub(r"[._]<UDIM>$", "", stem, flags=re.I)
    stem = re.sub(r"[._]1\d{3}$", "", stem)
    tokens = [t for t in re.split(r"[^A-Za-z0-9]+", stem) if t]
    if tokens:
        last = tokens[-1].lower()
        for role, words in ROLE_TOKENS.items():
            if last in words:
                return role
        # joined forms: BaseColor, NormalMap, RoughnessMap
        joined = re.sub(r"[^a-z]", "", stem.lower())
        # FIX 61 joined packed suffixes: GlassesSRM, shoesSPC
        if joined.endswith(("srm", "spc")):
            return "other"
        if "bumpy" in joined or "maskmap" in joined or "blendmap" in joined or \
                re.match(r"^section\d+$", joined):
            return "other"  # FIX 102/106 masks never diffuse
        if joined.endswith("dif"):
            return "diffuse"
        if joined.endswith("nrm"):
            return "normal"
        for role, words in ROLE_TOKENS.items():
            if any(joined.endswith(w) for w in words
                   if len(w) >= 4 or w == "sss"):
                return role
        # contains forms (run #9): OpacityCutout01_Thin is an
        # alpha map, AlbedoVariation01_Light_Thin is diffuse,
        # LipsRoughnessMakeup is roughness — role word buried
        # mid-name, last token says nothing. Non-diffuse first
        # so a buried opacity/roughness never reads diffuse.
        for role in ("alpha", "roughness", "normal", "other",
                     "diffuse"):
            if any(w in joined for w in ROLE_TOKENS[role]
                   if len(w) >= 5):
                return role
    if len(stem) >= 2 and stem[-1] in ROLE_SUFFIX \
            and stem[-2].islower():
        return ROLE_SUFFIX[stem[-1]]
    return "unknown"

def paired_diffuse_for_alpha(alpha_name, image_names):
    """Pure (run #11): diffuse datablock paired with an alpha
    map in the tree — EyelashesA -> EyelashesD. The diffuse may
    exist as a datablock with no node in this material's tree
    (lash-1: package ships EyelashesD.jpg + EyelashesA.jpg, tree
    wires only the alpha). Exact stem swap only, never a guess
    among unrelated diffuse maps."""
    if not alpha_name or classify_map_role(alpha_name) != "alpha":
        return None
    stem = re.sub(r"\.(png|jpe?g|tga|dds|bmp|webp|tiff?)$", "",
                  alpha_name, flags=re.I)
    cands = []
    if stem.endswith(("a", "A")):
        cands += [stem[:-1] + "d", stem[:-1] + "_d",
                  stem[:-1] + "D", stem[:-1] + "_D"]
    for suf in ("alpha", "opacity", "transparent", "transparency"):
        if stem.lower().endswith(suf):
            root = stem[:len(stem) - len(suf)].rstrip("_- ")
            cands += [root + x for x in
                      ("d", "_d", "D", "_D", "Albedo", "_Albedo",
                       "BaseColor", "_BaseColor", "Color",
                       "_Color", "Diffuse", "_Diffuse")]
    def norm(x):
        x = re.sub(r"\.(png|jpe?g|tga|dds|bmp|webp|tiff?)$", "",
                   x, flags=re.I)
        return re.sub(r"[^a-z0-9]", "", x.lower())
    by_norm = {norm(n): n for n in image_names}
    for c in cands:
        hit = by_norm.get(norm(c))
        if hit and classify_map_role(hit) in ("diffuse", "unknown"):
            return hit
    return None


def no_diffuse_evidence(tree_names, all_image_names=()):
    """Pure (run #11): evidence dict when a material's tree
    carries NO diffuse-class/unclassified image and no paired
    diffuse datablock exists for its alpha maps — solid-color /
    alpha-card by source design (bra/lingerie: bump/metallicity/
    normal/opacity only; eyebrow: no map at all). None when a
    diffuse candidate exists anywhere (then prep must wire it
    and the gate must still demand it)."""
    roles = {n: classify_map_role(n) for n in sorted(tree_names)}
    if any(r in ("diffuse", "unknown") for r in roles.values()):
        return None
    for n, r in roles.items():
        if r == "alpha" and paired_diffuse_for_alpha(
                n, all_image_names):
            return None
    return {"tree_images": roles,
            "class": "solid/alpha-only, no diffuse map in source"}


def _reached_principleds(tree):
    """FIX 97 (Lara export #111 material alias): Principled
    nodes reachable backward from the ACTIVE Material Output
    Surface. Inventory used to take the LAST Principled in
    node order -- GP_Torso/Torso reached principled[0]
    (battledress diffuse) while inventory recorded
    principled[1] (newdiffuse, output-unreached), and
    sinchichiqa reached battle_dress while inventory
    recorded honor_guard. Gate then failed the CORRECT
    reached diffuse as an alias mismatch. Census only what
    the active output reaches; unreached branches feed
    nothing the exporter carries."""
    reached = []
    for node in tree.nodes:
        if node.type != 'OUTPUT_MATERIAL':
            continue
        if not getattr(node, 'is_active_output', True):
            continue
        stack, seen = [node], set()
        while stack:
            nd = stack.pop()
            if id(nd) in seen:
                continue
            seen.add(id(nd))
            if nd.type == 'BSDF_PRINCIPLED' and \
                    not any(nd is r for r in reached):
                reached.append(nd)
            for inp in nd.inputs:
                for link in inp.links:
                    stack.append(link.from_node)
            if nd.type == 'GROUP' and nd.node_tree:
                for gn in nd.node_tree.nodes:
                    if gn.type == 'BSDF_PRINCIPLED' and \
                            not any(gn is r for r in reached):
                        reached.append(gn)
    return reached


def _is_mute_driver_path(data_path):
    """FIX 97 pure: driver path targets a shape-key mute."""
    return (data_path or '').endswith('.mute') and \
        'key_blocks' in (data_path or '')


def _mat_texture_info(mat):
    info = {'image': None, 'normal': None, 'alpha': None,
            'images': [], 'blend_partners': [],
            'diffuse_pick': None, 'no_diffuse_source': False,
            'diffuse_evidence': None, 'tree_images': []}
    if mat is None or not mat.use_nodes:
        return info
    # Census only the images that actually FEED the Principled BSDF
    # (walked backward through whatever nodes the maker chained in).
    # A TEX_IMAGE sitting on a dangling shader branch feeds nothing
    # and no exporter can carry it; censusing it would fail every
    # export for a loss that never happened. Images on live branches
    # (diffuse/normal/roughness chains alike) are all recorded, and
    # gate_glb.py requires every one of them in the export — with ONE
    # named exception: an image that feeds Principled slots but is
    # the semantic pick of NONE of them (a second diffuse blended
    # per-pixel into Base Color by an SSS-style factor, a right-eye
    # variant behind the left-eye pick, an AO multiplied into a tint
    # chain) has no slot of its own in glTF — the format carries one
    # map per slot and the exporter takes the pick. Those are
    # recorded as blend_partners and NAMED in the gate report —
    # documented, never silently dropped, and never excused if one
    # is also a material's diffuse/normal pick.
    slot_images = {}
    slot_picks = {}
    # FIX 97: census output-reached Principled(s) only.
    # No reached Principled (broken wiring prep would have
    # failed loud) falls back to all, never silent-empty.
    _reached = _reached_principleds(mat.node_tree)
    _all_pr = [n for n in mat.node_tree.nodes
               if n.type == 'BSDF_PRINCIPLED']
    _census_pr = _reached or _all_pr
    principled = _census_pr[0] if _census_pr else None
    # FIX 98 (Lara export #113): sinchichiqa dress/leather
    # torso carry FOUR output-reached Principleds (honor_guard
    # + battle_dress variants). Census took diffuse pick from
    # principled[0] (honor) but slot_picks/normal last-wins
    # from principled[3] (battle), while Khronos exports ONE
    # Principled -- the first reached (GLB diffuse+normal
    # both honor) -- so gate failed the correct normal.
    # Census ONE principled (first output-reached) for picks/
    # images/normal; maps feeding only the other reached
    # Principleds have no glTF slot and are named
    # blend_partners below, never silently dropped.
    _other_pr_images = set()
    for n in _census_pr[1:]:
        for inp in n.inputs:
            for l in inp.links:
                for tn in _walk_images(l.from_node):
                    _other_pr_images.add(tn.image.name)
    if principled is not None:
        for inp in principled.inputs:
            for l in inp.links:
                slot_picks[inp.name] = _pick_from_node(
                    l.from_node, l.from_socket.name)
                for tn in _walk_images(l.from_node):
                    slot_images.setdefault(tn.image.name,
                                           set()).add(inp.name)
    # Images wired into a 'glTF Settings' group's Occlusion input are
    # carried by the exporter as occlusionTexture — a real slot, so
    # they are required like any other slot's images.
    for n in mat.node_tree.nodes:
        if n.type == 'GROUP' and n.node_tree and \
                n.node_tree.name.lower() == 'gltf settings':
            inp = n.inputs.get('Occlusion')
            if inp is not None:
                for l in inp.links:
                    slot_picks['Occlusion'] = _pick_from_node(
                        l.from_node, l.from_socket.name)
                    for tn in _walk_images(l.from_node):
                        slot_images.setdefault(tn.image.name,
                                               set()).add('Occlusion')
    pick = _base_color_pick(principled) if principled else None
    if principled is not None:
        # Alpha pick: gate_glb.py accepts the exporter's
        # alpha-merged '<diffuse>_<alpha>' baseColor image only
        # against this recorded pair.
        info['alpha'] = slot_picks.get('Alpha')
    # Principled inputs with no glTF home in this exporter at all:
    # a texture driving Subsurface Scale is dropped whole (proven on
    # Lilith: spine_sss is the slot's only image and appears nowhere
    # in the export). An image feeding ONLY such slots is the same
    # documented class as a blend partner — named, not counted lost.
    # FIX 42: Emission Strength texture likewise has no glTF
    # slot (KHR_materials_emissive_strength is scalar-only);
    # Sojourn's 8 *_emission_strength maps are this class.
    NON_CARRIED_SLOTS = {'Subsurface Scale', 'Emission Strength',
        # FIX 46: gloss/specular-strength class -- Principled
        # specular/coat/sheen/subsurface weight inputs have no
        # texture slot in this exporter (KHR_materials_specular
        # carries specularColor/Texture only via glTF Settings
        # group); Widowmaker_Hair_G gloss map fed such a slot
        # and gate demanded it as TEXTURES MISSING.
        'Specular IOR Level', 'Specular Tint', 'Coat Weight',
        'Coat Roughness', 'Sheen Weight', 'Sheen Roughness',
        'Subsurface Weight', 'Transmission Weight'}
    partners = sorted(
        name for name, slots in slot_images.items()
        if all(s in NON_CARRIED_SLOTS or slot_picks.get(s) != name
               for s in slots)
        # FIX 46/50: gloss/specular map (_G/_S/gloss/specular) is inverted roughness/specular
        # with no direct glTF slot; named partner unless it is
        # the diffuse/normal pick itself.
        or (re.search(r'(?i)(^|[_\- ])(g|gloss|glossiness|glossmap|s|spec|specular|b|bump|height)(\.|_|$)', name)
            or re.search(r'[a-z]B(_|\.|$)', name)  # FIX 52 ArmsB bump
            and name not in (pick, slot_picks.get('Normal'))))
    # FIX 98: other-reached-Principled maps named partners
    # unless already required/carried by the censused one.
    partners = sorted(set(partners) | {
        name for name in _other_pr_images
        if name not in slot_images
        and name not in (pick, slot_picks.get('Normal'))})
    info['blend_partners'] = partners
    info['images'] = sorted(set(slot_images) - set(partners))
    info['image'] = pick
    # Whole-tree census (groups incl., dangling nodes incl.):
    # a diffuse-class image anywhere in the tree means a diffuse
    # EXISTED; gate demands it. None anywhere + no paired
    # diffuse datablock for the tree's alpha maps = solid/
    # alpha-only by source design, evidence recorded.
    tree_names = set()
    for n in mat.node_tree.nodes:
        for tn in _walk_images(n):
            tree_names.add(tn.image.name)
        if n.type == 'GROUP' and n.node_tree:
            for gn in n.node_tree.nodes:
                for tn in _walk_images(gn):
                    tree_names.add(tn.image.name)
    info['tree_images'] = sorted(tree_names)
    if pick and classify_map_role(pick) in ('diffuse', 'unknown'):
        info['diffuse_pick'] = pick
    evidence = no_diffuse_evidence(
        tree_names, [i.name for i in bpy.data.images])
    stamp = mat.get('xxxsl_no_diffuse_source')
    if evidence is not None:
        info['no_diffuse_source'] = True
        info['diffuse_evidence'] = evidence
    elif stamp:
        # Prep stamped it but census now sees a diffuse: census
        # wins, material stays strict; stamp recorded for audit.
        info['diffuse_evidence'] = {'prep_stamp': str(stamp),
                                    'census': 'diffuse exists'}
    # FIX 98: normal from the SAME censused Principled as
    # the diffuse pick, never last-reached-wins.
    for n in ([principled] if principled is not None else []):
        for link in n.inputs['Normal'].links:
            src = link.from_node
            if src.type == 'NORMAL_MAP':
                for l2 in src.inputs['Color'].links:
                    if l2.from_node.type == 'TEX_IMAGE' and l2.from_node.image:
                        info['normal'] = l2.from_node.image.name
    return info

inventory['materials'] = {}
_face_counts = {}
for ob in bpy.data.objects:
    if ob.type != 'MESH':
        continue
    _slot_mats = [s.material.name if s.material else None
                  for s in ob.material_slots]
    for _poly in ob.data.polygons:
        if _poly.material_index < len(_slot_mats):
            _n = _slot_mats[_poly.material_index]
            if _n:
                _face_counts[_n] = _face_counts.get(_n, 0) + 1
for ob in bpy.data.objects:
    if ob.type != 'MESH':
        continue
    for slot in ob.material_slots:
        mat = slot.material
        if mat is not None and mat.name not in inventory['materials']:
            _info = _mat_texture_info(mat)
            # Faces assigned: a zero-face slot material is skipped
            # by the exporter by design; gate must not demand it.
            _info['faces'] = _face_counts.get(mat.name, 0)
            inventory['materials'][mat.name] = _info
inventory['blend_partners'] = sorted(
    {p for v in inventory['materials'].values()
     for p in v.get('blend_partners', [])})
inventory['images'] = {
    img.name: {'size': list(img.size),
               'filepath': os.path.basename(img.filepath)
               if img.filepath else ''}
    for img in bpy.data.images}

total_bones = sum(a['bone_count'] for a in inventory['armatures'].values())
total_keys = sum(m['shape_keys'] for m in inventory['meshes'].values()
                 if m.get('exportable', True))
excluded = sorted(n for n, m in inventory['meshes'].items()
                  if not m.get('exportable', True))
inventory['excluded_meshes'] = excluded
if excluded:
    print('SOURCE INVENTORY excluded-collection meshes (named, '
          'not censused): %s' % excluded)
inventory['wardrobe'] = {
    name: {'node': name, 'role': m.get('wardrobe_role'),
           'default_on': m.get('default_on'),
           'selectable': m.get('selectable'),
           'fitted_required': True, 'preserved': True}
    for name, m in inventory['meshes'].items()
    if m.get('wardrobe_role') in ('alternate', 'default')}
if inventory['wardrobe']:
    print('WARDROBE92 manifest: %s' % {
        n: e['role'] for n, e in inventory['wardrobe'].items()})
print('SOURCE INVENTORY: %d bones, %d shape keys, %d meshes, '
      '%d materials, %d images'
      % (total_bones, total_keys, len(inventory['meshes']),
         len(inventory['materials']), len(inventory['images'])))

# ---------------------------------------------------------------- prep
# The official exporter skips MUTED shape keys. Makers routinely ship
# dial sets (DAZ-style FBM/PBM morphs) muted at value 0 — the key DATA
# is in the source and the law says every key comes through. Unmuting
# is an in-memory session toggle only: the source file is never saved,
# muted keys sit at value 0 so the Basis shape does not change, and no
# key, bone, or object is added, removed, or renamed by this step.
# FIX 97 (Lara export #111: 362 targets < 5161 keys):
# corrective/facs keys (pJCM*, facs_*) ship MUTED with a
# DRIVER on key_blocks["X"].mute. Unmuting alone loses:
# depsgraph evaluation during export re-runs the driver
# and re-mutes, Khronos skips muted keys. 4800 unmuted,
# only the 362 non-driven keys exported. Remove mute
# drivers in this export session only (source untouched,
# key data/values unchanged), then unmute. Value drivers
# stay -- morph data exports regardless of driven weight.
_mute_drivers = 0
for _sk in bpy.data.shape_keys:
    _ad = _sk.animation_data
    if not _ad:
        continue
    for _drv in list(_ad.drivers):
        if _is_mute_driver_path(_drv.data_path):
            _ad.drivers.remove(_drv)
            _mute_drivers += 1
if _mute_drivers:
    print('PREP-KEYS97 removed %d shape-key mute driver(s) '
          'in export session (source untouched)'
          % _mute_drivers)
unmuted = 0
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ob.data.shape_keys:
        for kb in ob.data.shape_keys.key_blocks:
            if kb.mute:
                kb.mute = False
                unmuted += 1
if unmuted:
    print('PREP: unmuted %d shape keys in memory (source untouched)'
          % unmuted)

if INVENTORY_ONLY:
    inventory['preset'] = PRESET['preset_name']
    with open(INV_PATH, 'w') as f:
        json.dump(inventory, f, indent=1)
    print('INVENTORY ONLY ->', INV_PATH)
    sys.exit(0)

# ---------------------------------------------------------------- wardrobe
def stamp_wardrobe_visibility(path, wardrobe):
    """FIX 92: alternates ship IN the GLB, hidden from the
    default render by KHR_node_visibility visible=false
    (Godot converts it to Node3D.visible) + extras carrying
    the wardrobe manifest entry. Selectable in the Locker:
    flipping visible/default_on shows the fitted piece.
    Default pieces get extras default_on=true, no hiding.
    BIN chunk byte-identical; JSON chunk re-padded."""
    alternates = {n for n, e in wardrobe.items()
                  if e.get('role') == 'alternate'}
    if not wardrobe:
        return []
    with open(path, 'rb') as f:
        data = f.read()
    magic, version, _length = struct.unpack('<III', data[:12])
    if magic != 0x46546C67:
        raise RuntimeError('wardrobe stamp: not a GLB')
    clen, ctype = struct.unpack('<II', data[12:20])
    if ctype != 0x4E4F534A:
        raise RuntimeError('wardrobe stamp: no JSON chunk')
    gltf = json.loads(data[20:20 + clen])
    rest = data[20 + clen:]
    stamped = []
    for node in gltf.get('nodes', []):
        entry = wardrobe.get(node.get('name'))
        if not entry:
            continue
        extras = dict(node.get('extras') or {})
        extras['xxxsl_wardrobe'] = entry
        node['extras'] = extras
        if entry.get('role') == 'alternate':
            ext = dict(node.get('extensions') or {})
            ext['KHR_node_visibility'] = {'visible': False}
            node['extensions'] = ext
        stamped.append(node.get('name'))
    missing = sorted(set(wardrobe) - set(stamped))
    if missing:
        raise RuntimeError(
            'wardrobe stamp: manifest nodes missing in GLB %s'
            % missing)
    if alternates:
        used = gltf.setdefault('extensionsUsed', [])
        if 'KHR_node_visibility' not in used:
            used.append('KHR_node_visibility')
    payload = json.dumps(gltf, separators=(',', ':')).encode()
    payload += b' ' * (-len(payload) % 4)
    out = struct.pack('<III', magic, version,
                      12 + 8 + len(payload) + len(rest))
    out += struct.pack('<II', len(payload), ctype) + payload + rest
    with open(path, 'wb') as f:
        f.write(out)
    print('WARDROBE92 stamped %d wardrobe node(s), '
          'alternates default-hidden: %s'
          % (len(stamped), sorted(alternates)))
    return stamped


# ---------------------------------------------------------------- export
props = bpy.ops.export_scene.gltf.get_rna_type().properties
missing = [k for k in REQUIRED if k not in props]
if missing:
    print('FATAL: this Blender build lacks locked properties:', missing)
    sys.exit(2)
kw = {k: v for k, v in KW.items() if k in props}
# FIX 73 (Malevola 668<670, Eye L/R -1 each): sparse-accessor
# omit-empty can drop a zero-delta morph target whole. No-loss
# law: force sparse shape keys OFF when this Blender has the
# props, whatever the preset/default says. Loud, never silent.
for _k in ('export_try_sparse_sk', 'export_try_omit_sparse_sk'):
    if _k in props:
        kw[_k] = False
        print('PREP-KEYS73 %s=False (empty morphs kept)' % _k)
kw['filepath'] = OUT
try:
    bpy.ops.export_scene.gltf(**kw)
except Exception as e:
    print('EXPORT FAILED (no fallback, nothing degraded):', repr(e)[:300])
    sys.exit(3)

try:
    stamp_wardrobe_visibility(OUT, inventory.get('wardrobe') or {})
except Exception as e:
    print('WARDROBE92 STAMP FAILED (alternates would stack '
          'on default):', repr(e)[:300])
    sys.exit(3)
inventory['glb_bytes'] = os.path.getsize(OUT)
inventory['preset'] = PRESET['preset_name']
with open(INV_PATH, 'w') as f:
    json.dump(inventory, f, indent=1)
print('EXPORTED', OUT, inventory['glb_bytes'], 'bytes; inventory ->', INV_PATH)
