#!/usr/bin/env python3
# gate_glb.py — THE gate (boss's order, 2026-12-05).
#
# Every GLB must pass BOTH checks before it can ship:
#   1. The official Khronos glTF Validator (vendored release binary in
#      vendor/gltf_validator-*) reports ZERO errors.
#   2. Source-match: the GLB carries everything its source has —
#      header length == file size (no truncation), skin joints >= source
#      bones, morph targets >= source shape keys, and (when the source
#      inventory records bone parents) every joint's nearest joint
#      ancestor matches its source parent (a flattened hierarchy FAILs).
#   3. Texture completeness (added 2026-12-05, boss's order — the hole
#      that let texture-less exports ship): when the source inventory
#      records materials/images, every source texture must be PRESENT
#      in the GLB and REFERENCED by a material, and every textured
#      source material must carry its diffuse (and its normal, when
#      the source records one) in the export. Source-independent: an
#      embedded image that is a tiny placeholder (1x1 / <200 bytes)
#      yet referenced as a texture FAILs — that is the stub damage
#      class. A source inventory that records no texture data leaves
#      textures UNVERIFIED (warning), never silently passed.
#
# Usage:
#   python3 gate_glb.py <file.glb> [--source <inventory-or-manifest.json>]
#                       [--report <out.json>] [--no-validator]
# Exit 0 = PASS, 3 = FAIL. A FAILing file must be quarantined, never
# swapped into models/ (run_export_standard.sh enforces this).
import glob
import json
import os
import re
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find_validator():
    hits = sorted(glob.glob(os.path.join(
        HERE, 'vendor', 'gltf_validator-*', 'gltf_validator')))
    return hits[-1] if hits else None


def parse_glb(path):
    """Return (gltf_json, declared_len, file_size). Raises on bad header."""
    size = os.path.getsize(path)
    with open(path, 'rb') as f:
        head = f.read(20)
        if len(head) < 20 or head[:4] != b'glTF':
            raise ValueError('not a GLB file')
        declared = struct.unpack('<I', head[8:12])[0]
        jlen = struct.unpack('<I', head[12:16])[0]
        if 20 + jlen > size:
            raise ValueError('JSON chunk overruns file (truncated)')
        return json.loads(f.read(jlen)), declared, size


def parse_glb_bin(path):
    """Return the BIN chunk bytes (b'' when the GLB has none)."""
    with open(path, 'rb') as f:
        data = f.read()
    jlen = struct.unpack('<I', data[12:16])[0]
    off = 20 + jlen
    if off + 8 > len(data):
        return b''
    blen, btype = struct.unpack('<II', data[off:off + 8])
    return data[off + 8:off + 8 + blen]


def image_dimensions(raw):
    """(width, height) from PNG IHDR or JPEG SOF headers, else None."""
    if len(raw) >= 24 and raw[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', raw[16:24])
    if len(raw) >= 4 and raw[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(raw):
            if raw[i] != 0xFF:
                i += 1
                continue
            marker = raw[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack('>HH', raw[i + 5:i + 9])
                return (w, h)
            seg = struct.unpack('>H', raw[i + 2:i + 4])[0]
            if seg < 2:
                return None
            i += 2 + seg
    return None


def norm_img(name):
    """Normalize an image name for source<->GLB matching. Pipelines
    spell the same image differently: file extension or '_jpg'-style
    suffix, Blender .001 duplicate suffix, spaces vs underscores,
    '!' sanitized to '_', UDIM sources recorded as '<udim>' while the
    export carries the baked '.1001' tile. None of that is identity;
    the alphanumeric core is."""
    n = os.path.basename(str(name or '')).lower()
    n = re.sub(r'\.\d{3}$', '', n)
    n = re.sub(r'\.(png|jpe?g|tga|dds|bmp|webp|tiff?|texout)$', '', n)
    n = re.sub(r'\.\d{3}$', '', n)
    n = n.replace('<udim>', '_udim')
    n = re.sub(r'\.10\d\d$', '_udim', n)
    n = re.sub(r'[^a-z0-9]+', '_', n).strip('_')
    n = re.sub(r'_(png|jpe?g|tga|dds|bmp|webp|tiff?|texout)$', '', n)
    n = re.sub(r'_10\d\d$', '_udim', n)
    return n


def alpha_merged_image_names(diffuse, alpha):
    """Exact normalized names of an alpha-merged baseColor
    image for recorded diffuse+alpha constituents.

    Khronos names it '<diffuse>_<alpha>' (Shadowheart).
    Cammy export #61: diffuse file is double-extension
    'esf009_000_02_hair_albd.texout.png'; exporter strips
    only '.png' from the diffuse constituent before joining,
    so merged name normalizes to
    '<diffuse>_texout_<alpha>' while source census strips
    '.texout' as extension. Accept ONLY those two exact
    spellings of the recorded pair — wrong diffuse or wrong
    alpha still FAILs (no prefix/speculative matching)."""
    if not diffuse or not alpha:
        return set()
    return {diffuse + '_' + alpha,
            diffuse + '_texout_' + alpha}


def alpha_merged_match(name, diffuse, alpha):
    """FIX 81: exact alpha-merged spellings incl. UDIM tile
    infix. Tifa Teeth export #91: diffuse
    'G8_1FBaseMouthMapD_1006.jpg' (census norm
    'g8_1fbasemouthmapd_udim') + alpha MapB_1006 merged
    to 'g8_1fbasemouthmapd_1006_g8_1fbasemouthmapb_udim'
    -- exporter keeps the tile number on the diffuse
    constituent, norm_img only folds a TRAILING tile.
    Accept diffuse stem + '_10xx_' + exact alpha (and
    texout variant); wrong diffuse/alpha still FAILs."""
    if not name or not diffuse or not alpha:
        return False
    if name in alpha_merged_image_names(diffuse, alpha):
        return True
    if diffuse.endswith('_udim'):
        stem = re.escape(diffuse[:-len('_udim')])
        return bool(re.fullmatch(
            stem + r'_10\d\d_(texout_)?' + re.escape(alpha),
            name))
    return False


def norm_mat(name):
    """Normalize a material name: pipelines prefix materials with
    'GLB_' - sometimes twice ('GLB_GLB_...' in the shipped fleet);
    source inventories record the bare name. The prefix is not part
    of the material's identity. Neither is a UDIM tile suffix: the
    exporter splits a UDIM material into per-tile materials named
    '<mat>.1001' etc., and Blender appends '.001'-style duplicate
    suffixes; both are spelling, not identity (same doctrine as
    norm_img)."""
    n = str(name or '').strip()
    while n.lower().startswith('glb_'):
        n = n[4:]
    n = re.sub(r'\.10\d\d$', '', n)
    n = re.sub(r'\.\d{3}$', '', n)
    return n.lower()


def grey_material_names(materials):
    """FIX 20: exported materials whose baseColorFactor is
    flat 0.8 grey (Blender unauthored default; defect gate
    is_grey, same 0.01 tolerance), NAMED. Solo #6: the
    export gate passed a GLB the defect gate then failed
    2/32 grey — this check fails it HERE, before commit."""
    out = []
    for m in materials:
        f = m.get('baseColorFactor') or []
        if len(f) >= 3 and all(abs(float(c) - 0.8) < 0.01
                               for c in f[:3]):
            out.append(m.get('name') or '<unnamed>')
    return out


def duplicate_hair_nodes(g):
    """FIX 20: duplicate hair variant mesh nodes by stem
    ('Shadowheart Hair' / 'Shadowheart Hair - Default').
    Exactly one per stem may RENDER (solo #6 both did).
    FIX 101: wardrobe alternates stamped visible=false
    are preserved selectable, not duplicates."""
    import re as _re
    groups = {}
    for n in g.get('nodes', []):
        if 'mesh' not in n:
            continue
        name = n.get('name') or ''
        if 'hair' not in name.lower():
            continue
        _vis = ((n.get('extensions') or {}).get(
            'KHR_node_visibility') or {}).get('visible')
        _ward = (n.get('extras') or {}).get(
            'xxxsl_wardrobe') or {}
        if _vis is False or \
                _ward.get('role') == 'alternate':
            continue
        stem = _re.sub(r'\s*[-_]\s*default\s*$', '', name,
                       flags=_re.I)
        stem = _re.sub(r'\.\d{3}$', '', stem).lower()
        groups.setdefault(stem, []).append(name)
    return {k: v for k, v in sorted(groups.items())
            if len(v) > 1}


SKIN_MAT_RE = re.compile(
    r"body|head|arms?|legs?|skin|genitals|mouth|scalp|"
    r"hands?|feet|face|neck|torso", re.I)
ALPHA_OK_MAT_RE = re.compile(
    r"hair|lash|brow|lace|stocking|tear|eyemoisture|"
    r"transparent|glass|veil|sheer|net|mesh", re.I)


def skin_color_primitives(primitives, materials):
    """FIX 30: primitives with a skin material carrying
    COLOR_0/COLOR_1. Export #29: GenitalsColor (mean
    RGB 0.059) exported COLOR_0+COLOR_1 on every
    Genesis9.001 skin primitive; Godot multiplies
    COLOR_0 into albedo = mottled skin (solo #7-#12).
    Fail HERE, named, before chunk/commit."""
    out = []
    for pr in primitives or []:
        idx = pr.get('material')
        if idx is None or idx >= len(materials or []):
            continue
        name = materials[idx].get('name') or ''
        if not SKIN_MAT_RE.search(name) or \
                ALPHA_OK_MAT_RE.search(name):
            continue
        cols = [a for a in pr.get('attributes', [])
                if a.startswith('COLOR_')]
        if cols:
            out.append('%s/%s %s' % (pr.get('mesh'),
                                     name, cols))
    return out


# FIX 33: skin normal/roughness restored (solo #16 cage
# overlay proven, PBR textures exonerated); FIX 31 SKIN
# PBR TEXTURE gate rule removed. MATERIAL NONE stays.


def material_none_primitives(primitives):
    """FIX 32: primitives with no material. Collision
    cage / physics proxies export material-None and
    Godot renders them default-white over the body
    (solo #7-#15 mottled skin). Fail HERE, named."""
    return [pr.get('mesh') for pr in primitives or []
            if pr.get('material') is None]


def texture_facts(g, bin_data):
    """Images / textures / per-material texture slots of a GLB."""
    views = g.get('bufferViews', [])
    images = []
    for img in g.get('images', []):
        row = {'name': img.get('name', ''), 'mime': img.get('mimeType'),
               'bytes': None, 'size': None, 'stub': False}
        bv = img.get('bufferView')
        if bv is not None and bv < len(views):
            v = views[bv]
            start = v.get('byteOffset', 0)
            raw = bin_data[start:start + v['byteLength']]
            row['bytes'] = v['byteLength']
            row['size'] = image_dimensions(raw)
            if v['byteLength'] < 200 or (row['size'] and
                                         (row['size'][0] <= 1 or
                                          row['size'][1] <= 1)):
                row['stub'] = True
        images.append(row)
    textures = []
    bad_textures = []
    for i, t in enumerate(g.get('textures', [])):
        src = t.get('source')
        if src is None or src >= len(images):
            bad_textures.append(i)
        textures.append(src)
    def slot_img(tex_ref):
        if tex_ref is None:
            return None
        ti = tex_ref.get('index')
        if ti is None or ti >= len(textures):
            return None
        return textures[ti]
    materials = []
    referenced = set()
    for m in g.get('materials', []):
        pbr = m.get('pbrMetallicRoughness', {})
        row = {'name': m.get('name', ''),
               'baseColorFactor': pbr.get('baseColorFactor',
                                           [1, 1, 1, 1]),
               'baseColor': slot_img(pbr.get('baseColorTexture')),
               'normal': slot_img(m.get('normalTexture')),
               'metallicRoughness': slot_img(
                   pbr.get('metallicRoughnessTexture')),
               'emissive': slot_img(m.get('emissiveTexture')),
               'occlusion': slot_img(m.get('occlusionTexture'))}
        # FIX 29 dump: texCoord + KHR_texture_transform +
        # alphaMode per material (solo #12 identical through
        # UV fixes; prove what the GLB actually carries).
        def _slot_fact(ref):
            if not isinstance(ref, dict):
                return None
            return {'index': ref.get('index'),
                    'texCoord': ref.get('texCoord', 0),
                    'transform': (ref.get('extensions') or {})
                    .get('KHR_texture_transform')}
        row['slots'] = {
            'baseColor': _slot_fact(pbr.get('baseColorTexture')),
            'normal': _slot_fact(m.get('normalTexture')),
            'metallicRoughness': _slot_fact(
                pbr.get('metallicRoughnessTexture'))}
        # FIX 60: factors in dump -- Cammy tints logged in prep
        # but never reached GLB; prove baseColorFactor etc.
        row['metallicFactor'] = pbr.get('metallicFactor', 1)
        row['roughnessFactor'] = pbr.get('roughnessFactor', 1)
        _ext = m.get('extensions') or {}
        row['specularFactor'] = (_ext.get(
            'KHR_materials_specular') or {}).get(
                'specularFactor')
        row['clearcoatFactor'] = (_ext.get(
            'KHR_materials_clearcoat') or {}).get(
                'clearcoatFactor')
        row['sheenColorFactor'] = (_ext.get(
            'KHR_materials_sheen') or {}).get(
                'sheenColorFactor')
        row['alphaMode'] = m.get('alphaMode', 'OPAQUE')
        row['extensions'] = sorted((m.get('extensions')
                                    or {}).keys())
        for k in ('baseColor', 'normal', 'metallicRoughness',
                  'emissive', 'occlusion'):
            if row[k] is not None:
                referenced.add(row[k])
        # Extension slots (KHR_materials_clearcoat / _specular /
        # _sheen / _transmission ...) carry real texture references
        # too; an image used only through an extension is USED.
        def _walk_tex(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k.endswith('Texture') and isinstance(v, dict):
                        ii = slot_img(v)
                        if ii is not None:
                            referenced.add(ii)
                    _walk_tex(v)
            elif isinstance(o, list):
                for v in o:
                    _walk_tex(v)
        _walk_tex(m.get('extensions') or {})
        materials.append(row)
    return {'images': images, 'textures': textures,
            'bad_textures': bad_textures, 'materials': materials,
            'referenced_images': referenced}


def glb_facts(g):
    nodes = g.get('nodes', [])
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get('children', []):
            parent[c] = i

    def depth(i):
        d = 0
        while i in parent:
            i = parent[i]
            d += 1
        return d

    joints = set()
    skins = []
    for s in g.get('skins', []):
        skins.append(list(s.get('joints', [])))
        joints.update(s.get('joints', []))
    joint_depths = {j: depth(j) for j in joints}
    morphs = {}
    target_names = {}
    total_targets = 0
    for m in g.get('meshes', []):
        names = list((m.get('extras') or {}).get(
            'targetNames') or [])
        n = len(names)
        morphs[m.get('name', '?')] = n
        target_names[m.get('name', '?')] = names
        total_targets += n
    prims = []
    for m in g.get('meshes', []):
        for pr in m.get('primitives', []):
            prims.append({
                'mesh': m.get('name', '?'),
                'material': pr.get('material'),
                'attributes': sorted(
                    (pr.get('attributes') or {}).keys())})
    return {
        'primitives': prims,
        'extensions_used': g.get('extensionsUsed', []),
        'joints': len(joints),
        'skins': skins,
        'joint_names': {j: nodes[j].get('name', '') for j in joints},
        'max_joint_depth': max(joint_depths.values()) if joint_depths else 0,
        'morph_targets_total': total_targets,
        'morphs_by_mesh': morphs,
        'target_names_by_mesh': target_names,
        'mesh_count': len(g.get('meshes', [])),
        'parent': parent,
        'nodes': nodes,
        'joint_set': joints,
    }


def wardrobe_defects(g, wardrobe):
    """Pure (FIX 92): wardrobe alternates must be PRESERVED
    in the GLB (node present, selectable extras) and kept
    out of the default render (KHR_node_visibility
    visible=false, default_on=false). A missing alternate
    is deletion loss; a visible alternate stacks loose on
    the fitted default. Both FAIL, named."""
    defects = []
    nodes = {n.get('name'): n for n in g.get('nodes', [])}
    for name, entry in sorted((wardrobe or {}).items()):
        node = nodes.get(name)
        if node is None:
            defects.append(
                'WARDROBE LOST: %r in manifest, no GLB node '
                '(FIX 92)' % name)
            continue
        extras = (node.get('extras') or {}).get(
            'xxxsl_wardrobe') or {}
        if extras.get('role') != entry.get('role'):
            defects.append(
                'WARDROBE UNSTAMPED: %r extras role %r != '
                'manifest %r (FIX 92)'
                % (name, extras.get('role'),
                   entry.get('role')))
        if entry.get('role') == 'alternate':
            visible = ((node.get('extensions') or {}).get(
                'KHR_node_visibility') or {}).get('visible')
            if visible is not False or \
                    extras.get('default_on') is not False:
                defects.append(
                    'WARDROBE STACKS ON DEFAULT: %r alternate '
                    'visible=%r default_on=%r (FIX 92)'
                    % (name, visible,
                       extras.get('default_on')))
            if extras.get('selectable') is not True:
                defects.append(
                    'WARDROBE NOT SELECTABLE: %r (FIX 92)'
                    % name)
    return defects


def source_reference(path):
    """Normalize the three recorded source-inventory formats."""
    with open(path) as f:
        m = json.load(f)
    ref = {'bones': None, 'shape_keys': None, 'bone_parents': None,
           'armature_parents': None, 'format': None, 'tex': None,
           'excluded_meshes': [], 'wardrobe': {}}
    if 'armatures' in m:  # export_girl_standard.py inventory
        ref['format'] = 'standard-inventory'
        # FIX 86: count bones of armatures that actually
        # skin an exportable mesh when the inventory
        # carries that census (Millie MILLIE 99 skins
        # nothing exported; RIG-MILLIE 925 -> joints 926).
        # Excluded armatures NAMED, never silent. No
        # census / none skinned -> strict sum-all (old
        # inventories unchanged, no loosening).
        _arms = m['armatures']
        _skinned_arms = {
            n: a for n, a in _arms.items()
            if a.get('skinned_meshes')}
        if _skinned_arms and any(
                'skinned_meshes' in a for a in _arms.values()):
            ref['bones'] = sum(a['bone_count']
                               for a in _skinned_arms.values())
            ref['excluded_armatures'] = sorted(
                n for n in _arms if n not in _skinned_arms)
        else:
            ref['bones'] = sum(a['bone_count']
                               for a in _arms.values())
            ref['excluded_armatures'] = []
        # FIX 42: excluded-collection meshes (rig controls,
        # maker-excluded variants) are named in the inventory
        # and never gathered by the exporter; census only
        # exportable keys. Old inventories lack the flag and
        # count everything (unchanged strictness).
        ref['shape_keys'] = sum(
            x['shape_keys'] for x in m.get('meshes', {}).values()
            if x.get('exportable', True))
        ref['excluded_meshes'] = m.get('excluded_meshes') or []
        ref['wardrobe'] = m.get('wardrobe') or {}
        # FIX 73: per-mesh key names (exportable only) so a
        # shortfall names the missing morph, not just counts.
        ref['shape_key_names'] = {
            (x.get('mesh_data') or name):
                list(x.get('shape_key_names') or [])
            for name, x in m.get('meshes', {}).items()
            if x.get('exportable', True)
            and x.get('shape_key_names')}
        ref['armature_parents'] = {
            name: a.get('bone_parents', {})
            for name, a in m['armatures'].items()}
        bp = {}
        for a in m['armatures'].values():
            bp.update(a.get('bone_parents', {}))
        ref['bone_parents'] = bp
        if 'materials' in m:  # texture inventory (2026-12-05 extension)
            # FIX 50: maker datablock name != file name (Mercy
            # Mercy_Body_D.jpg datablock -> Mercy_D.jpg file,
            # Mercy_Body_N -> Dva_Body_N). GLB image names come
            # from the file; translate census names through the
            # inventory filepath alias, exact recorded pair only.
            _alias = {}
            for _n, _v in (m.get('images') or {}).items():
                _fp = (_v or {}).get('filepath') or ''
                if _fp and norm_img(_fp) != norm_img(_n):
                    _alias[norm_img(_n)] = norm_img(_fp)
            def _tr(x):
                return _alias.get(x, x) if x else x
            mats, imgs = {}, set()
            for name, v in m['materials'].items():
                entry = {'image': _tr(norm_img(v['image'])) if v.get('image')
                         else None,
                         'normal': _tr(norm_img(v['normal'])) if v.get('normal')
                         else None,
                         'alpha': _tr(norm_img(v['alpha'])) if v.get('alpha')
                         else None,
                         'faces': v.get('faces'),
                         # Run #11 census: diffuse_pick is the
                         # Base Color pick ONLY when diffuse-class;
                         # no_diffuse_source + evidence prove the
                         # tree ships no diffuse map at all
                         # (solid/alpha-only by design).
                         'diffuse_pick': _tr(norm_img(v['diffuse_pick']))
                         if v.get('diffuse_pick') else None,
                         'no_diffuse_source': bool(
                             v.get('no_diffuse_source')),
                         'diffuse_evidence': v.get(
                             'diffuse_evidence'),
                         'census': 'diffuse_pick' in v}
                if entry['image'] or entry['normal'] or \
                        entry['no_diffuse_source']:
                    mats[norm_mat(name)] = entry
                if v.get('faces') == 0:
                    # Zero-polygon slot: exporter emits neither the
                    # material nor its maps; do not census them as
                    # losses (another material using the same image
                    # still censuses it through its own entry).
                    continue
                for f in v.get('images') or []:
                    imgs.add(_tr(norm_img(f)))
                if entry['image']:
                    imgs.add(entry['image'])
                if entry['normal']:
                    imgs.add(entry['normal'])
            # Blend partners (census-classified in the inventory):
            # images whose only Principled contact is a non-pick
            # branch of a Base Color mix have no glTF slot. They are
            # NAMED in the report, not counted as losses — unless one
            # is also a recorded diffuse/normal pick, which is never
            # excused.
            partners = {_tr(norm_img(p))
                        for p in m.get('blend_partners') or []}
            picks = {e[k] for e in mats.values()
                     for k in ('image', 'normal') if e[k]}
            partners -= picks
            imgs -= partners
            ref['tex'] = {'images': imgs, 'materials': mats,
                          'partners': partners}
    elif 'armature_bones_source' in m:  # models/manifests/<slug>.json
        ref['format'] = 'models-manifest'
        ref['bones'] = m['armature_bones_source']
        ref['shape_keys'] = sum(x.get('shape_keys_source', 0)
                                for x in m.get('meshes', [])
                                if x.get('carried'))
        mats, imgs = {}, set()
        for im in m.get('images', []):
            if im.get('carried') and im.get('exists_in_source'):
                imgs.add(norm_img(im['image']))
        for mt in m.get('materials', []):
            if not mt.get('carried') or mt.get('kind') != 'texture':
                continue
            entry = {'image': norm_img(mt['image']) if mt.get('image')
                     else None,
                     'normal': norm_img(mt['normal']) if mt.get('normal')
                     else None}
            if entry['image'] or entry['normal']:
                mats[norm_mat(mt['material'])] = entry
            if entry['image']:
                imgs.add(entry['image'])
            if entry['normal']:
                imgs.add(entry['normal'])
        if 'materials' in m or 'images' in m:
            # The manifest records a texture inventory — possibly an
            # empty one (her source genuinely carries no textures).
            ref['tex'] = {'images': imgs, 'materials': mats}
    elif 'armature_bones' in m:  # .girlwork export manifest
        ref['format'] = 'girlwork-manifest'
        bones = int(m.get('armature_bones') or 0)
        ref['shape_keys'] = sum(o.get('shape_keys', 0)
                                for o in m.get('source_objects', [])
                                if o.get('type') == 'MESH')
        ref['bones'] = bones
        bp = {}
        for amap in (m.get('bone_parents') or {}).values():
            bp.update(amap)
        ref['bone_parents'] = bp or None
    return ref


def hierarchy_mismatches(facts, bone_parents):
    nodes, parent, jset = facts['nodes'], facts['parent'], facts['joint_set']
    bad = []
    for j in jset:
        name = nodes[j].get('name', '')
        if name not in bone_parents:
            continue
        anc = parent.get(j)
        nearest = ''
        while anc is not None:
            if anc in jset:
                nearest = nodes[anc].get('name', '')
                break
            anc = parent.get(anc)
        if (bone_parents[name] or '') != nearest:
            bad.append('%s: glb parent %r != source parent %r'
                       % (name, nearest, bone_parents[name]))
    return bad


def hierarchy_mismatches_per_skin(facts, armature_parents):
    """Check each skin against ITS OWN armature's parent map.

    Multi-armature sources (e.g. a Rigify rig + its metarig) reuse bone
    names with different parents; a merged name->parent dict produces
    false mismatches. Per skin: pick the armature whose bone names best
    match the skin's joint names, then compare each joint's nearest
    same-skin joint ancestor to that armature's record.
    """
    nodes, parent = facts['nodes'], facts['parent']
    bad = []
    arm_maps = [m for m in armature_parents.values() if m]
    for skin_joints in facts.get('skins', []):
        jset = set(skin_joints)
        name_set = {nodes[j].get('name', '') for j in skin_joints}
        best, best_hit = None, -1
        for amap in arm_maps:
            hit = len(name_set & set(amap))
            if hit > best_hit:
                best, best_hit = amap, hit
        if not best:
            continue
        for j in skin_joints:
            name = nodes[j].get('name', '')
            if name not in best:
                continue
            anc = parent.get(j)
            nearest = ''
            while anc is not None:
                if anc in jset:
                    nearest = nodes[anc].get('name', '')
                    break
                anc = parent.get(anc)
            if (best[name] or '') != nearest:
                bad.append('%s: glb parent %r != source parent %r'
                           % (name, nearest, best[name]))
    return bad


def run_validator(path, _report_path=None):
    binary = find_validator()
    if not binary:
        return {'ran': False, 'reason': 'validator binary not found'}
    try:
        proc = subprocess.run([binary, '-o', path],
                              capture_output=True, timeout=900)
        rep = json.loads(proc.stdout.decode('utf-8', 'replace'))
        issues = rep.get('issues', {})
        return {'ran': True, 'errors': issues.get('numErrors', -1),
                'warnings': issues.get('numWarnings', -1),
                'infos': issues.get('numInfos', -1),
                'messages': [x.get('message', '')[:160]
                             for x in issues.get('messages', [])
                             if x.get('severity') == 0][:8]}
    except subprocess.TimeoutExpired:
        return {'ran': False, 'reason': 'validator timed out (>900 s)'}
    except Exception as e:
        return {'ran': False, 'reason': 'validator failed: %r' % (e,)[:200]}


def gate(path, source=None, do_validator=True, vreport=None):
    result = {'file': path, 'failures': [], 'warnings': []}
    try:
        g, declared, size = parse_glb(path)
    except Exception as e:
        result['failures'].append('unparseable GLB: %s' % e)
        result['verdict'] = 'FAIL'
        return result
    result['bytes'] = size
    if declared != size:
        result['failures'].append(
            'TRUNCATED: header declares %d bytes, file has %d'
            % (declared, size))
    facts = glb_facts(g)
    result['joints'] = facts['joints']
    result['max_joint_depth'] = facts['max_joint_depth']
    result['morph_targets'] = facts['morph_targets_total']
    result['morphs_by_mesh'] = facts['morphs_by_mesh']
    result['meshes'] = facts['mesh_count']
    if facts['joints'] >= 8 and facts['max_joint_depth'] <= 1:
        result['failures'].append(
            'FLAT HIERARCHY: %d joints, max depth %d'
            % (facts['joints'], facts['max_joint_depth']))
    if source:
        ref = source_reference(source)
        result['source'] = {k: ref[k] for k in ('bones', 'shape_keys',
                                                'format')}
        if ref.get('excluded_meshes'):
            result['source']['excluded_meshes'] = \
                ref['excluded_meshes']
        if ref.get('excluded_armatures'):
            result['source']['excluded_armatures'] = \
                ref['excluded_armatures']
        if ref.get('wardrobe'):
            result['wardrobe'] = ref['wardrobe']
            result['failures'] += wardrobe_defects(
                g, ref['wardrobe'])
        if ref['bones'] is not None and facts['joints'] < ref['bones']:
            result['failures'].append(
                'BONES SHORT: %d joints < %d source bones'
                % (facts['joints'], ref['bones']))
        if ref['shape_keys']:
            if facts['morph_targets_total'] < ref['shape_keys']:
                msg = ('SHAPE KEYS SHORT: %d targets < %d '
                       'source keys'
                       % (facts['morph_targets_total'],
                          ref['shape_keys']))
                # FIX 73: name missing morphs per mesh when
                # inventory carries names. Threshold unchanged.
                missing = {}
                for mesh_name, want in (
                        ref.get('shape_key_names') or {}).items():
                    have = facts['target_names_by_mesh'].get(
                        mesh_name, [])
                    gone = [n for n in want if n not in have]
                    if gone:
                        missing[mesh_name] = gone
                if missing:
                    result['missing_shape_keys'] = missing
                    msg += ' missing=%s' % missing
                result['failures'].append(msg)
        if ref['armature_parents']:
            bad = hierarchy_mismatches_per_skin(facts,
                                                ref['armature_parents'])
            if bad:
                result['failures'].append(
                    'HIERARCHY: %d joints have wrong parents, e.g. %s'
                    % (len(bad), bad[0]))
                result['hierarchy_mismatch_count'] = len(bad)
        elif ref['bone_parents']:
            bad = hierarchy_mismatches(facts, ref['bone_parents'])
            if bad:
                result['failures'].append(
                    'HIERARCHY: %d joints have wrong parents, e.g. %s'
                    % (len(bad), bad[0]))
                result['hierarchy_mismatch_count'] = len(bad)
    # --- texture completeness (2026-12-05 extension) ---
    try:
        bin_data = parse_glb_bin(path)
    except Exception:
        bin_data = b''
    tf = texture_facts(g, bin_data)
    # FIX 29: loud GLB dump (materials texCoord/transform/
    # alphaMode/extensions, primitives COLOR_0/TEXCOORD_n)
    print('GATE-DUMP29 extensionsUsed=%s'
          % facts.get('extensions_used'))
    for r in tf['materials']:
        print('GATE-DUMP29 material=%r alphaMode=%s '
              'extensions=%s slots=%s baseColorFactor=%s '
              'metallicFactor=%s roughnessFactor=%s '
              'specularFactor=%s clearcoatFactor=%s '
              'sheenColorFactor=%s'
              % (r['name'], r.get('alphaMode'),
                 r.get('extensions'), r.get('slots'),
                 r.get('baseColorFactor'),
                 r.get('metallicFactor'),
                 r.get('roughnessFactor'),
                 r.get('specularFactor'),
                 r.get('clearcoatFactor'),
                 r.get('sheenColorFactor')))
    for pr in facts.get('primitives', []):
        print('GATE-DUMP29 primitive mesh=%r material=%s '
              'attributes=%s'
              % (pr['mesh'], pr['material'],
                 pr['attributes']))
    tex_res = {
        'images': len(tf['images']),
        'textures': len(tf['textures']),
        'materials': len(tf['materials']),
        'materials_with_basecolor': sum(
            1 for r in tf['materials'] if r['baseColor'] is not None),
        'referenced_images': len(tf['referenced_images']),
        'stub_images': [r['name'] for r in tf['images'] if r['stub']],
        'status': 'NOT CHECKED (no source given)',
    }
    result['textures'] = tex_res
    # FIX 20 defect classes at export time (solo #6): grey
    # factor + duplicate hair variants fail HERE, named,
    # before chunk/commit — not at solo proof after landing.
    grey_names = grey_material_names(tf['materials'])
    result['grey_materials'] = grey_names
    if grey_names:
        result['failures'].append(
            'GREY FACTOR: %d/%d materials flat 0.8 grey %s'
            % (len(grey_names), len(tf['materials']), grey_names))
    skin_cols = skin_color_primitives(
        facts.get('primitives', []), tf['materials'])
    result['skin_color_primitives'] = skin_cols
    if skin_cols:
        result['failures'].append(
            'SKIN COLOR_0: %d skin primitives carry vertex '
            'color Godot multiplies into albedo %s'
            % (len(skin_cols), skin_cols[:8]))
    mat_none = material_none_primitives(
        facts.get('primitives', []))
    result['material_none_primitives'] = mat_none
    if mat_none:
        result['failures'].append(
            'MATERIAL NONE: %d primitives export with no '
            'material (cage/proxy overlay renders '
            'default-white) %s'
            % (len(mat_none), mat_none[:8]))
    dup_hair = duplicate_hair_nodes(g)
    result['duplicate_hair'] = dup_hair
    for stem, names in dup_hair.items():
        result['failures'].append(
            'DUPLICATE HAIR: %s variants %s export stacked; '
            'exactly one may render' % (stem, names))
    for ti in tf['bad_textures']:
        result['failures'].append(
            'TEXTURE: texture %d has no valid image source' % ti)
    for ii in sorted(tf['referenced_images']):
        if ii < len(tf['images']) and tf['images'][ii]['stub']:
            result['failures'].append(
                'STUB IMAGE: image %d (%s) is a placeholder but is '
                'referenced as a texture' % (ii, tf['images'][ii]['name']))
    if source:
        tex = ref.get('tex')
        if tex is None:
            tex_res['status'] = 'UNVERIFIED'
            result['warnings'].append(
                'TEXTURES UNVERIFIED: source inventory records no '
                'materials/images')
        else:
            tex_res['status'] = 'CHECKED'
            tex_res['source_images'] = len(tex['images'])
            if tex.get('partners'):
                tex_res['blend_partners'] = sorted(tex['partners'])
            glb_by_norm = {}
            for idx, r in enumerate(tf['images']):
                if norm_img(r['name']):
                    glb_by_norm.setdefault(norm_img(r['name']), idx)
                # The exporter channel-packs paired maps into ONE
                # image named '<A>-<B>' (metallic + roughness is the
                # standard pair). Both source maps ARE in the export,
                # in separate channels — register the merged image
                # under each constituent name as well, or the census
                # reports a loss that never happened.
                if '-' in r['name']:
                    for part in r['name'].split('-'):
                        if norm_img(part):
                            glb_by_norm.setdefault(norm_img(part), idx)
                # Alpha-merged diffuse (proven Shadowheart run #5):
                # when Alpha is a separate image, the Khronos
                # exporter merges it INTO the baseColor image and
                # names the result '<diffuse>_<alpha>' — RGB is the
                # exact diffuse, A is the exact alpha. Register the
                # merged image under BOTH constituents, but only
                # when both are recorded source images of this
                # export (no speculative prefix matching).
                merged = norm_img(r['name'])
                for want in sorted(tex['images']):
                    if merged.startswith(want + '_'):
                        rest = merged[len(want) + 1:]
                        # FIX 58: double-extension diffuse
                        # ('..._albd.texout.png', Cammy #61)
                        # keeps '_texout' infix in merged name;
                        # constituent after it must still be an
                        # exact recorded source image.
                        if rest.startswith('texout_'):
                            rest = rest[len('texout_'):]
                        if rest in tex['images']:
                            glb_by_norm.setdefault(want, idx)
                            glb_by_norm.setdefault(rest, idx)
                # FIX 81: UDIM tile infix merged form
                # '<diffuse-stem>_1006_<alpha>' (Tifa Teeth
                # #91); alpha may be a blend partner.
                for want in sorted(tex['images']):
                    if not want.endswith('_udim'):
                        continue
                    m81 = re.fullmatch(
                        re.escape(want[:-len('_udim')]) +
                        r'_10\d\d_(?:texout_)?(.+)', merged)
                    if m81 and (m81.group(1) in tex['images']
                                or m81.group(1) in
                                tex.get('partners', ())):
                        glb_by_norm.setdefault(want, idx)
                        glb_by_norm.setdefault(m81.group(1), idx)
            named = len(glb_by_norm)
            if tf['images'] and named * 2 < len(tf['images']):
                # GLB image names unusable: fall back to raw counts.
                if len(tf['images']) < len(tex['images']):
                    result['failures'].append(
                        'TEXTURES MISSING: source carries %d images, '
                        'export has %d (image names unusable for '
                        'per-image matching)'
                        % (len(tex['images']), len(tf['images'])))
                    tex_res['missing_images'] = ['<count-only check>']
            else:
                missing = [w for w in sorted(tex['images'])
                           if w not in glb_by_norm]
                if missing:
                    result['failures'].append(
                        'TEXTURES MISSING: %d source image(s) absent '
                        'from export, e.g. %s'
                        % (len(missing), missing[0]))
                    tex_res['missing_images'] = missing
                unref = [w for w in sorted(tex['images'])
                         if glb_by_norm.get(w) is not None
                         and glb_by_norm[w] not in tf['referenced_images']]
                if unref:
                    result['failures'].append(
                        'TEXTURES UNREFERENCED: %d source image(s) '
                        'embedded but used by no material, e.g. %s'
                        % (len(unref), unref[0]))
                    tex_res['unreferenced_images'] = unref
            def img_name(idx):
                if idx is None or idx >= len(tf['images']):
                    return None
                return norm_img(tf['images'][idx]['name'])
            glb_mats = {norm_mat(r['name']): r for r in tf['materials']}
            mat_bad = []
            solid_mats = []
            for mname, want in sorted(tex['materials'].items()):
                if want.get('faces') == 0:
                    # Material slot assigned to zero polygons: the
                    # exporter legitimately emits no such material
                    # (mouth-cavity class). Census records faces;
                    # absent faces data stays strict.
                    continue
                row = glb_mats.get(mname)
                if row is None:
                    mat_bad.append('%s: material absent from export'
                                   % mname)
                    continue
                if row['baseColor'] is None:
                    if want.get('no_diffuse_source') and not \
                            want.get('diffuse_pick'):
                        # Census-proven solid/alpha-only source
                        # material (run #11 bra/lingerie/eyebrow:
                        # package ships bump/metallicity/normal/
                        # opacity or no map, NO diffuse). Export
                        # material present with a baseColorFactor
                        # (glTF default [1,1,1,1] counts) = carried
                        # exactly; demanding a diffuse texture
                        # would demand a map that never existed.
                        # Named in report, never silent. A diffuse
                        # that EXISTED (diffuse_pick recorded, or
                        # census found one in tree so
                        # no_diffuse_source is False) still FAILs
                        # below — limits not loosened.
                        if row.get('baseColorFactor') is not None:
                            solid_mats.append(mname)
                        else:
                            mat_bad.append(
                                '%s: solid-color source material '
                                'lost its baseColorFactor' % mname)
                    else:
                        mat_bad.append(
                            '%s: no diffuse texture in export'
                            % mname)
                        continue
                if want.get('diffuse_pick') or (
                        want['image'] and not want.get('census')):
                    if 'emiss' in (want.get('diffuse_pick')
                                   or want['image']):
                        if img_name(row['emissive']) != (
                                want.get('diffuse_pick')
                                or want['image']):
                            mat_bad.append(
                                '%s: source emissive %s not carried in '
                                'the emissive slot'
                                % (mname,
                                   want.get('diffuse_pick')
                                   or want['image']))
                    elif img_name(row['baseColor']) != (
                            want.get('diffuse_pick')
                            or want['image']) \
                            and not (want.get('alpha') and
                                     alpha_merged_match(
                                         img_name(row['baseColor']),
                                         want.get('diffuse_pick')
                                         or want['image'],
                                         want['alpha'])):
                        # '<diffuse>_<alpha>' (or FIX 58
                        # '<diffuse>_texout_<alpha>' for
                        # double-extension diffuse files) is
                        # the exporter's alpha-merged baseColor
                        # image: RGB exact diffuse, A exact
                        # alpha — present, not lost.
                        mat_bad.append(
                            '%s: diffuse is %s, source carries %s'
                            % (mname, img_name(row['baseColor']),
                               want.get('diffuse_pick')
                               or want['image']))
                if want['normal'] and want['normal'] != want['image']:
                    if img_name(row['normal']) != want['normal']:
                        mat_bad.append(
                            '%s: normal is %s, source carries %s'
                            % (mname, img_name(row['normal']),
                               want['normal']))
            if solid_mats:
                tex_res['solid_color_materials'] = sorted(solid_mats)
            if mat_bad:
                result['failures'].append(
                    'MATERIAL TEXTURES: %d source material(s) lost '
                    'their maps, e.g. %s' % (len(mat_bad), mat_bad[0]))
                tex_res['material_failures'] = mat_bad
    if do_validator:
        val = run_validator(path)
        result['validator'] = val
        if val.get('ran') and val.get('errors', 0) > 0:
            result['failures'].append(
                'KHRONOS VALIDATOR: %d errors' % val['errors'])
        elif not val.get('ran'):
            result['failures'].append(
                'KHRONOS VALIDATOR DID NOT RUN: %s' % val.get('reason'))
    result['verdict'] = 'FAIL' if result['failures'] else 'PASS'
    return result


def main():
    args = sys.argv[1:]
    path = args[0]
    source = report = None
    do_validator = True
    i = 1
    while i < len(args):
        if args[i] == '--source':
            source = args[i + 1]; i += 2
        elif args[i] == '--report':
            report = args[i + 1]; i += 2
        elif args[i] == '--no-validator':
            do_validator = False; i += 1
        else:
            i += 1
    res = gate(path, source, do_validator)
    text = json.dumps(res, indent=1)
    if report:
        with open(report, 'w') as f:
            f.write(text)
    print(text)
    sys.exit(0 if res['verdict'] == 'PASS' else 3)


if __name__ == '__main__':
    main()
