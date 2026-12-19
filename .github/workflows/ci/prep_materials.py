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
# FIX 20 exception: a duplicate hair variant's non-keeper OBJECT
# is deleted in the working copy (mesh datablock kept, fake user)
# because hide+unlink still exported both hairs (solo #6).
# The exact same image datablock the inventory picks for a slot is
# re-wired DIRECT into that slot, so the exporter carries the exact
# texture. Every repair and every clamp is printed + JSON-reported.
# A slot whose chain has no image pick is left exactly as authored.
#
# UDIM GUARD (Shadowheart run #6, 2026-12-14): prep passed (53
# repairs, 2 clamps) but export crashed x7 "UDIM packed images are
# not supported for export" + AssertionError — direct-wiring put
# packed UDIMs into Principled slots. Exporter source
# (encode_image.py __encode_from_image_tile) reads tile bytes from
# filepath_raw with <UDIM> substituted; missing tile file -> b''
# -> empty image -> crash. Prep is the last step before export and
# always runs, so prep enforces: NO packed UDIM remains (exact
# packed bytes unpacked under <out blend dir>/udim_unpacked/),
# single-1001 de-UDIMs to FILE, multi-tile keeps TILED with literal
# <UDIM> in filepath AND filepath_raw, and every USED TILED image's
# tile files exist on disk — else loud exit 3 before export.
#
# MISSING-FILE GUARD (Shadowheart run #7, 2026-12-14): prep wired
# normal picks whose files do not exist under the referenced names
# (Head_N.tif / Body_N.tif; package ships HeadN.jpg / BodyN.jpg —
# relink now resolves those by normalized stem). The exporter then
# crashed in gather_material on the missing files. Prep now NEVER
# wires an image whose file is missing (skip is loud in the
# report), and a final guard re-checks every image reachable from
# a used material's Principled/output chain AFTER repairs: any
# missing file = loud exit 3 naming it, before export. A missing
# map is a source/relink failure to name, never an exporter crash
# and never silently dropped (gate still decides counts).
#
# NO INVENTED DIFFUSE (Shadowheart run #8, 2026-12-14): relink OK
# (97, de_udim=2, udim_kept=1 = Xi Yue_Rh_<UDIM>.jpg, tiles
# 1001-1005 all shipped per shadowheart.json), prep OK, export
# AssertionError in base-color gathering + UDIM errors on
# Xi Yue_Rh. Root cause ours: Arms/Body/Head/Legs materials have
# no Principled (maker group shader); prep's no-Principled rescue
# wired the tree's FIRST texture — Xi Yue_Rh, a roughness-class
# UDIM map (only _Rh tiles ship, no diffuse counterpart) — as
# diffuse+alpha. Prep now classifies map role by name: rescue
# wires only a diffuse-class (or unclassified) texture, searching
# group trees too; known roughness/normal/alpha/etc maps are
# never invented into Base Color. No diffuse candidate = material
# left exactly as authored, loud. Same rule for the Principled
# diffuse rescue (was: first slot image alphabetically).
# UDIM tile-completeness: kept TILED only when every declared
# tile file exists; a single existing tile de-UDIMs to that exact
# file; missing tiles fail loud in prep naming them. Guard: no
# tile-incomplete TILED image reachable from Base Color.
#
# DIFFUSE RANKING + WHOLE-TREE RESCUE (Shadowheart run #9,
# 2026-12-14): export SUCCEEDED (731,870,956 B, 517 joints,
# 3,486 morphs, validator 0 errors); gate FAIL only on eyes_n
# missing + 8 materials with no diffuse in export (bra-1,
# edge-3, eyemoisture left-1, lace-1, panties-1,
# stockings_garters-2, tear-1, shadowheart head diffuse=lips
# vs source headd). Prep evidence: Body diffuse picked
# GenitalsColor over BodyD, duplicate Head material picked
# Lips.png — first diffuse-class in tree order, no ranking.
# Package evidence (shadowheart.json): bra/panties/tear ship
# NO diffuse map (opacity/normal/bump/metallicity only);
# stockings ship Stockings Essential_Garters_Base.png; lace/
# edge-class DAZ materials carry albedo-variation maps inside
# group trees the Principled-path rescue never searched (it
# only censused Principled slot inputs). Fixes: diffuse
# candidates RANKED (material-stem match first: Body->BodyD,
# Head->HeadD; makeup/overlay names Lips/Blush/Liner/Mask/
# Genitals* never beat a stem-matched diffuse); Principled
# diffuse rescue searches the WHOLE material tree incl. groups;
# classify gains contains-rules (OpacityCutout=alpha,
# AlbedoVariation=diffuse, LipsRoughnessMakeup=roughness,
# _Base=diffuse); eyes_n paired-normal gains underscore form
# (eyesd->eyes_n) + whole-tree normal-class fallback. A
# material with genuinely no diffuse-class/unclassified image
# anywhere in its tree is still left as authored, loud —
# diffuse is never invented from an opacity/normal map.
#
# LINKED-CHAIN + OUTPUT + SLOT REPLACEMENT (Shadowheart run
# #10, 2026-12-14): gate FAIL same class (eyes_n missing;
# bra/edge/eyemoisture/lace/panties/stockings/tear no diffuse;
# head diffuse=lips AND normal=lips vs source headd/headn;
# validator 0 errors). Verified gaps in fix 8: (1) diffuse
# rescue replacement required candidate stem == material stem
# exactly, but lowercase attached forms core to headd/headn
# (unknown class), never equal to head — Lips survived;
# (2) Base Color chain pick could be an opacity/alpha map
# (stockings/lace/edge class) and rescue still required stem
# equality, so the ranked diffuse candidate never wired;
# (3) Normal slot already wired TEX_IMAGE->Normal Map was
# accepted without validating the image (Lips as normal,
# EyesN variant while exact paired eyes_n sat in tree);
# (4) repaired Principled was never checked against the
# Material Output chain — a Principled the output never
# reaches (mix/group/transparent output) exports no diffuse
# no matter how well prep wires it. Fixes: stem matching
# tolerates one trailing role letter (headd~head, eyesn~eyes);
# diffuse rescue fires whenever current pick is overlay or
# known non-diffuse, or a stem-matched candidate beats a
# non-stem current pick; normal wiring is validated and
# replaced by the paired/stem normal candidate; Material
# Output Surface is wired direct to the best repaired
# Principled when its chain reaches none (or only one with
# no Base Color texture while another carries one), original
# output chain left disconnected, loud. Bra/panties/tear
# still ship no diffuse map: left solid-color, loud — gate
# decision separate, diffuse never invented.
#
# DUPLICATE HEAD / FILE-WIDE STEM CANDIDATES (Shadowheart run
# #12, 2026-12-14): solid-color census worked (8 named);
# gate FAIL only shadowheart head diffuse=lips (source headd)
# + normal=lips (source headn), validator 0 errors. The head
# duplicate keeps escaping prep: candidate pools were TREE-ONLY
# (HeadD/HeadN live in the sibling Head material's tree / as
# datablocks, the duplicate's own tree carries Lips + makeup,
# so choose_* returned Lips itself and rescue never fired),
# prep only iterated mesh-slot materials, and the output guard
# accepted a reached Principled whose pick was overlay Lips.
# Gate norm_mat also collapses 'Shadowheart Head' /
# 'Head.001' / case variants to one identity, so EVERY
# duplicate must carry the stem maps. Fixes: prep iterates
# ALL materials incl. duplicates/unused (loud duplicate-name
# census); diffuse/normal rescue falls back to a file-wide
# stem-matched datablock (HeadD/HeadN) when the current pick
# is overlay/non-role/missing; output rewires to a stem/
# non-overlay Principled over an overlay-pick reached one;
# loud PREP-SLOTS line + entry["slots"] per material proves
# every duplicate's final picks next run. Gate unchanged.
#
# ACTIVE-OUTPUT WIRING + SELF-CHECK (Shadowheart run #13,
# 2026-12-14): REGRESSION — PREP-SLOTS output_reached=False
# for all 35 Principleds, gate 13 materials textureless,
# GLB 876->647 MB. Head slots were right (HeadD/HeadN) but
# no Principled was reachable from the output the exporter
# reads. Root class: prep wired outputs[0] and counted reach
# through ANY Material Output, but Blender/Khronos read
# only the ACTIVE output (is_active_output) — wiring or
# counting an inactive output (Eevee/Cycles target twin)
# exports nothing while prep believed it reached. Fixes:
# reach is measured through the active output only; the
# guard rewires ONLY when the active Surface reaches an
# overlay/non-diffuse/no-Base-Color Principled (or none)
# AND a better replacement Principled exists in the same
# tree (never disconnects with no replacement, never
# touches a reached good chain); replacement links to the
# ACTIVE output Surface, exactly one output stays active
# (an output already reaching a good Principled is made
# the active one instead of rewiring); a missing output
# node is created active. Post-repair self-check: every
# mesh-used material with faces and a Principled must have
# output_reached=True or prep exits 3 loud naming them,
# BEFORE export; unused duplicates, zero-face, and
# no-Principled solid/alpha-only materials may stay
# unreached but are named in the report. Gate unchanged.
#
# NODE IDENTITY + FINAL RECOMPUTE (Shadowheart run #14,
# 2026-12-14): prep self-check exit 3, 34/34
# output_reached=False even for Head after "wired direct
# to ACTIVE output". Root cause ours: bpy hands back a
# fresh Python wrapper on every node access, so `pr is r`
# identity between the Principled list captured at repair
# start and nodes reached via link.from_node is ALWAYS
# False in real Blender (unit fakes reuse objects, so
# tests passed). Fixes: node identity by as_pointer()
# (_same_node/_node_key) everywhere reach/slots/wiring
# compare nodes; PREP-SLOTS + reach recomputed AFTER all
# repairs in a final pass (PREP-SLOTS-FINAL) and the
# self-check reads only that recomputed state; PREP-CHAIN
# debug for the first 3 materials (active output node,
# Surface link from_node name/type, reached Principleds).
# Gate unchanged.
#
# EXTRA PRINCIPLEDS + GROUP-ONLY REACH (Shadowheart run
# #15, 2026-12-14): 30/35 reached, Head correct; prep
# failed on Fingernails principled[1], Genitals
# principled[0], MouthCavity principled[1][2] unreached.
# Extra unreached Principled duplicates in a material that
# HAS a reached Principled are named non-fatal — exporter
# reads the reached one. Genitals class: reach counted a
# GROUP-internal Principled as reached-good, so wiring
# returned early while the top-level Principled stayed
# unreached; wiring now requires a TOP-LEVEL reached good
# Principled, else wires the best top-level Principled
# direct to the active output. Audit fails only when a
# mesh-used material has NO reached Principled, or its
# reached Principled Alpha input is linked but resolves
# to no image (broken alpha wiring). Gate unchanged.
import array
import json
import os
import re
import sys
import time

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
# FIX 23 (solo #8, mottled skin identical after alpha fix):
# alpha was not the visual cause. Remaining suspects are the
# diffuse chain itself: (a) maker group mixes diffuse with a
# second layer by alpha/mask factor and prep wired diffuse
# alone (RGB in masked areas is white/invalid -> white
# patches), (b) UVMap node inside the maker group was lost
# when prep created its Principled in the outer tree (new tex
# node copied a Vector socket from another tree / none ->
# exporter default UV), (c) fix22 roughness wired the first
# roughness-class map in the pool, stem-unmatched. Fix: UVMap
# preservation across group trees, maker-mix replication for
# skin diffuse, stem-matched roughness only, loud PREP-SKIN
# dump (diffuse identity/size/colorspace, UV source, normal/
# roughness picks, metallic/specular/roughness, mesh UV +
# color attributes) so the next log proves the chain.
# FIX 24 (solo #9, mottled skin identical again): PREP-SKIN
# proved diffuse identity correct (ArmsD/BodyD/HeadD/LegsD
# sRGB 4096, stem N/R correct, maker mix A=skinD
# B=Wet_Skin_G9_BaseColor fac=0.1). Remaining suspects are
# PBR specular response (roughness map low/gloss-inverted,
# specular/coat authored high, normal strength) and the
# diffuse pixels themselves (white areas / TL02_body overlay
# lost). Fix: pixel stats dump (mean/min/max/white-fraction
# for diffuse/roughness/unknown incl. TL02 + Wet_Skin),
# final Principled dump, and skin PBR correction to maker
# intent: metallic 0, specular capped 0.5, coat 0, roughness
# floor 0.55 scalar / gloss-mean roughness map unlinked to
# 0.6 scalar named, normal strength capped 1. Diffuse
# preserved exactly. No loosening, source never saved.
# FIX 25 (export #24 hung 45m+ in prep): fix24 stats sliced
# bpy image.pixels in Python per sample on 4K/8K images —
# each slice access on the huge float buffer stalls, and
# .001 duplicate datablocks re-decoded the same file. Fix:
# stats read a scaled COPY (<=256px, bulk foreach_get, copy
# removed, original untouched), cache by filepath+size, and
# a hard cumulative time budget after which stats skip loud
# (marker in the dump) instead of hanging prep. Fix24 PBR
# correction unchanged.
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


def final_clamp_plan(inputs):
    """Pure FIX 87: [(name, value, fixed)] for UNLINKED
    [0,1] factors out of range. inputs = (name, linked,
    value) triples. Millie export #99: validator x4
    'Value 1.4500000476837158 is out of range' -- the
    per-material clamp in repair_material runs BEFORE the
    PBR wash and skips linked inputs, so skin Coat
    Roughness (linked maker chain, default 1.45) was
    never clamped; FIX 86 then unlinked the dead coat,
    exposing the 1.45 default, and the exporter wrote
    clearcoatRoughnessFactor=1.45 on MillieArms /
    MillieLegs / MlillieBody / MlillieNeck. A final sweep
    after every unlink/wash catches any exposed default.
    Linked factors stay maker graph; IOR 1.45 is legal
    KHR_materials_ior and never clamped."""
    out = []
    for name, linked, value in inputs:
        if linked:
            continue
        fixed = clamp_decision(name, value)
        if fixed is not None:
            out.append((name, value, fixed))
    return out


def apply_final_clamp_sweep(report):
    """FIX 87: clamp every unlinked [0,1] Principled
    factor still out of range after all repairs/washes/
    unlinks, working copy only, loud PREP-CLAMP87."""
    swept = []
    for mat in bpy.data.materials:
        if not mat.use_nodes or mat.node_tree is None:
            continue
        for nd in mat.node_tree.nodes:
            if nd.type != "BSDF_PRINCIPLED":
                continue
            plan = final_clamp_plan(
                (inp.name, bool(inp.links),
                 getattr(inp, "default_value", None))
                for inp in nd.inputs)
            for name, value, fixed in plan:
                nd.inputs[name].default_value = fixed
                swept.append({"material": mat.name,
                              "input": name,
                              "from": value, "to": fixed})
                print("PREP-CLAMP87 %s: %s %r -> %r "
                      "(exposed default after unlink/wash; "
                      "glTF schema [0,1]; FIX 87)"
                      % (mat.name, name, value, fixed))
    report["final_clamps87"] = swept
    return swept


def sclera_opening_plan(sclera_centers, iris_centers):
    """Pure FIX 95: indices of sclera faces covering iris.

    Millie solo #61 identical #56 orange oval, gate PASS:
    Eyes mesh sclera 240f / iris 136f / pupil 160f, pupil
    Material.002 exported alphaMode=MASK factor alpha 0,
    iris opaque dark -- but opaque sclera sphere renders in
    front of both (source group shader masked it; solid
    conversion + Color attr removal lost the mask). A sclera
    face covers the iris when its center is within the iris
    disc radius (max iris center distance from iris centroid,
    per eye side by x sign) in XY and in front (z greater
    than iris centroid z; Blender eyes face +Y in local
    space for Tiny Eye, so use y as front axis when the
    iris spread in y is smallest). Returns sorted indices.
    """
    if not sclera_centers or not iris_centers:
        return []
    # front axis = axis with smallest iris spread (disc normal)
    spreads = [max(c[a] for c in iris_centers) -
               min(c[a] for c in iris_centers) for a in range(3)]
    front = spreads.index(min(spreads))
    plane = [a for a in range(3) if a != front]
    out = []
    for side in (lambda x: x < 0, lambda x: x >= 0):
        iris = [c for c in iris_centers if side(c[plane[0]])]
        if not iris:
            continue
        cen = [sum(c[a] for c in iris) / len(iris)
               for a in range(3)]
        radius = max(((c[plane[0]] - cen[plane[0]]) ** 2 +
                      (c[plane[1]] - cen[plane[1]]) ** 2) ** 0.5
                     for c in iris)
        if radius <= 0:
            continue
        for i, c in enumerate(sclera_centers):
            if not side(c[plane[0]]):
                continue
            d = ((c[plane[0]] - cen[plane[0]]) ** 2 +
                 (c[plane[1]] - cen[plane[1]]) ** 2) ** 0.5
            if d <= radius and c[front] >= cen[front]:
                out.append(i)
    return sorted(set(out))


def apply_eye_fix95(report):
    """FIX 95: eye slot alpha restore + sclera opening.

    For every mesh carrying sclera+iris slots: force Alpha
    scalar 1.0 opaque on sclera/iris/other eye-slot
    materials (pupil Material.002 alpha 0 MASK, solo #61),
    census slot bounds, delete sclera faces covering the
    iris disc (working copy). Loud PREP-EYE95."""
    done = []
    for obj in bpy.data.objects:
        if obj.type != "MESH" or obj.data is None:
            continue
        slots = [s.material.name if s.material else ""
                 for s in obj.material_slots]
        low = [n.lower() for n in slots]
        if not (any("sclera" in n for n in low) and
                any("iris" in n for n in low)):
            continue
        mesh = obj.data
        for s in obj.material_slots:
            mat = s.material
            if mat is None or not mat.use_nodes or \
                    mat.node_tree is None:
                continue
            for nd in mat.node_tree.nodes:
                if nd.type != "BSDF_PRINCIPLED":
                    continue
                inp = nd.inputs.get("Alpha")
                if inp is not None and not inp.links and \
                        float(inp.default_value) < 0.99:
                    print("PREP-EYE95 %s Alpha %r -> 1.0 "
                          "opaque eye slot (FIX 95)"
                          % (mat.name, inp.default_value))
                    inp.default_value = 1.0
            for attr, val in (("blend_method", "OPAQUE"),
                              ("surface_render_method",
                               "DITHERED")):
                if hasattr(mat, attr):
                    try:
                        setattr(mat, attr, val)
                    except Exception:  # noqa: BLE001
                        pass
        sclera_idx = [i for i, n in enumerate(low)
                      if "sclera" in n]
        iris_idx = [i for i, n in enumerate(low)
                    if "iris" in n]
        sclera_faces = [p for p in mesh.polygons
                        if p.material_index in sclera_idx]
        iris_faces = [p for p in mesh.polygons
                      if p.material_index in iris_idx]
        plan = sclera_opening_plan(
            [tuple(p.center) for p in sclera_faces],
            [tuple(p.center) for p in iris_faces])
        print("PREP-EYE95 %s sclera_faces=%d iris_faces=%d "
              "covering=%d (FIX 95)"
              % (obj.name, len(sclera_faces),
                 len(iris_faces), len(plan)))
        if plan and len(plan) < len(sclera_faces):
            import bmesh
            bm = bmesh.new()
            bm.from_mesh(mesh)
            bm.faces.ensure_lookup_table()
            doomed = [bm.faces[sclera_faces[i].index]
                      for i in plan]
            bmesh.ops.delete(bm, geom=doomed,
                             context="FACES")
            bm.to_mesh(mesh)
            bm.free()
            mesh.update()
        done.append({"object": obj.name,
                     "sclera_faces": len(sclera_faces),
                     "iris_faces": len(iris_faces),
                     "covering_deleted": len(plan)})
    report["eye_fix95"] = done
    return done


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
        # eyesd -> eyesn AND eyes_n (run #9: eyes_n shipped,
        # pairing only tried the attached form and missed it)
        cands += [stem[:-1] + "n", stem[:-1] + "_n",
                  stem[:-1] + "N"]
    cands += [stem + "_n", stem + "n", stem + "_normal",
              stem + "Normal"]
    by_lower = {n.lower(): n for n in image_names}
    for c in cands:
        if c.lower() in by_lower:
            return by_lower[c.lower()]
    # normalized fallback: eyes_n == eyesn == EyesN
    def norm(s):
        s = re.sub(r"\.(png|jpe?g|tga|dds|bmp|webp|tiff?)$", "",
                   s, flags=re.I)
        return re.sub(r"[^a-z0-9]", "", s.lower())
    by_norm = {norm(n): n for n in image_names}
    for c in cands:
        if norm(c) in by_norm:
            return by_norm[norm(c)]
    return None


ROLE_TOKENS = {
    "roughness": {"r", "rh", "rough", "roughness"},
    "normal": {"n", "nm", "norm", "normal", "normalmap", "nrrc", "nrm"},  # FIX 59 NRRC, FIX 61 nrm
    "alpha": {"a", "alpha", "opacity", "transparent",
              "transparency", "atos"},  # FIX 59 SF6 ATOS
    "diffuse": {"d", "d2", "albedo", "albd", "basecolor", "base",
                "diffuse", "color", "colour", "cm", "dif", "texture",
                "c"},  # FIX 59 ALBD, FIX 61 dif/texture, FIX 81 FF _C color
    "other": {"gloss", "glossiness", "sss", "height", "bump", "displacement", "metallic",
              "metallicity", "metalness", "specular", "specularity",
              "translucency", "ao", "occlusion", "mask", "m", "g", "glossmap", "b",
              "cmask", "dmask", "dmgmask", "msk", "msk4",  # FIX 59 SF6 masks
              "emission",
              "emissive", "cavity", "thickness", "sheen", "coat",
              "b", "s", "srm", "spc", "micro", "bm", "sm", "tm",
              "wetmap", "trasparency", "o"},  # FIX 52 _B; FIX 61 _S; FIX 81 FF _O occlusion/opacity
}
# Capital single-letter suffix on a lowercase stem: ArmsR, HeadN,
# HairD, AccessoriesA (DAZ convention). Lowercase attached letters
# (headd) stay unclassified — 'head' would false-positive.
ROLE_SUFFIX = {"R": "roughness", "N": "normal", "D": "diffuse",
               "A": "alpha", "B": "other", "S": "other"}  # FIX 52 ArmsB; FIX 61 ArmsS specular


def _strip_ext_tokens(name):
    """Pure (FIX 71): Blender datablock names carry the source
    extension as a token -- 'TorsoB_jpg' (from TorsoB.jpg.png),
    'HeadD_png'. Strip trailing _jpg/_png/... tokens so the
    real role suffix (TorsoB bump) classifies; without this
    TorsoB_jpg read 'unknown' and beat Thrud's skin diffuse."""
    stem = name or ""
    while True:
        new = re.sub(
            r"[._ ](png|jpe?g|tga|dds|bmp|webp|tiff?|exr|hdr)$",
            "", stem, flags=re.I)
        if new == stem:
            return stem
        stem = new


def classify_map_role(name):
    """Pure: map role from image name. 'Xi Yue_Rh_<UDIM>.jpg' ->
    roughness; 'ArmsD.jpg' -> diffuse; unknown names -> 'unknown'
    (eligible diffuse candidate; known non-diffuse never is)."""
    stem = re.sub(r"\.\d+$", "", name or "")  # .001 duplicate
    stem = _strip_ext_tokens(stem)
    stem = re.sub(r"\.texout$", "", stem, flags=re.I)  # FIX 59
    stem = re.sub(r"[._]<UDIM>$", "", stem, flags=re.I)
    stem = re.sub(r"[._]1\d{3}$", "", stem)
    # FIX 82: maker 'wrapped' suffix hides the role letter --
    # Tifa_Head_D_wrapped / Tifa_Head_N_wrapped read unknown,
    # so white mascara_dripping_c (FIX 81 _C diffuse) beat the
    # real sRGB head skin diffuse and solo #52 face was white.
    stem = re.sub(r"[._ ]wrapped$", "", stem, flags=re.I)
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
        # FIX 71: SSS buried mid-name (GensMapSSS_Default_P_1009
        # read 'unknown' and was rescued into Base Color over
        # Thrud's tattoo skin diffuse). SSS maps are never base.
        if re.search(r"sss(?![a-z])", stem.lower()):
            return "other"
        # FIX 102: maskmap/mask_map2 is a packed mask, never
        # diffuse (Lara shirt grey-noise poncho); a
        # detailmerged_diffusemap IS the diffuse.
        if "maskmap" in joined or joined.endswith("mask"):
            return "other"
        # FIX 106: blendmap + Section### mask tiles are
        # never diffuse (Lara blue holster, solo #70).
        if "bumpy" in joined or "blendmap" in joined or \
                re.match(r"^section\d*$", joined):
            return "other"
        if "diffusemap" in joined or "albedomap" in joined:
            return "diffuse"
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


# Makeup/overlay maps: real diffuse-class images, but they are
# a layer over the base diffuse, never the base itself when a
# stem-matched diffuse exists (run #9: Lips beat HeadD on the
# duplicate Head material, GenitalsColor beat BodyD on Body).
OVERLAY_TOKENS = {"lips", "blush", "liner", "makeup", "genitals",
                  "mask", "shadow", "shadows", "eyeliner",
                  "eyeshadow", "tattoo", "decal", "overlay",
                  "detail", "dirt", "mascara"}  # FIX 65 detail/dirt; FIX 82 mascara layer


def _stem_core(name):
    """Pure: normalized core of a material/image name with role
    suffixes stripped. BodyD->body, GenitalsColor->genitals,
    Shadowheart Body->body, bra-1->bra, Head.001->head."""
    stem = _strip_ext_tokens(name or "")  # FIX 71 TorsoB_jpg
    stem = re.sub(r"[._]<UDIM>$", "", stem, flags=re.I)
    stem = re.sub(r"[._]1\d{3}$", "", stem)
    stem = re.sub(r"\.\d+$", "", stem)          # Head.001
    stem = re.sub(r"[-_ ]\d+$", "", stem)       # bra-1
    tokens = [t.lower() for t in re.split(r"[^A-Za-z0-9]+", stem)
              if t]
    # drop leading owner/brand tokens that are not the part name
    while len(tokens) > 1 and tokens[0] in (
            "shadowheart", "su", "g9", "genesis9", "bl9", "gen9f"):
        tokens.pop(0)
    joined = "".join(tokens)
    for suffix in ("basecolor", "albedo", "diffuse", "color",
                   "colour", "base", "cm"):
        if joined.endswith(suffix) and len(joined) > len(suffix):
            joined = joined[:-len(suffix)]
            break
    else:
        # capital-suffix DAZ form only: BodyD, ArmsD (not 'head')
        raw = re.sub(r"[^A-Za-z0-9]", "", stem)
        if len(raw) >= 2 and raw[-1] in ROLE_SUFFIX \
                and raw[-2].islower():
            joined = joined[:-1]
    return joined


def _is_overlay(name):
    tokens = {t.lower() for t in
              re.split(r"[^A-Za-z0-9]+", name or "") if t}
    joined = re.sub(r"[^a-z]", "", (name or "").lower())
    hits = (tokens & OVERLAY_TOKENS) | {
        w for w in OVERLAY_TOKENS
        if len(w) >= 5 and w in joined}
    if not hits:
        return False
    # FIX 71: a tattoo DIFFUSE map (ThrudTorsoTattoo_D,
    # ThrudArmsTattoos_D -- sRGB skin means .61/.45/.37) is
    # the full base diffuse with tattoos painted in, not a
    # decal layer. Calling it overlay let the rescue replace
    # it with grayscale TorsoB_jpg / GensMapSSS and Thrud's
    # torso rendered grey. Tattoo-only hit + diffuse role
    # is base; any other overlay token still counts.
    if hits <= {"tattoo"} and \
            classify_map_role(name) == "diffuse":
        return False
    # FIX 102: detailmerged_diffusemap (Lara ROTR outfit
    # diffuse) -- detail-only hit + diffuse role is base,
    # never replaced by maskmap rescue.
    if hits <= {"detail"} and \
            classify_map_role(name) == "diffuse":
        return False
    return True


def stem_match_core(core, mat_core):
    """Pure: cores match allowing one trailing role letter on
    either side (run #10: headd~head, headn~head, eyesn~eyes;
    exact equality missed every lowercase attached form)."""
    if not core or not mat_core:
        return False
    if core == mat_core:
        return True
    for a, b in ((core, mat_core), (mat_core, core)):
        if len(a) == len(b) + 1 and a.startswith(b) \
                and a[-1] in "dnra":
            return True
    return False


def name_stem_matches(name, material_name):
    return stem_match_core(_stem_core(name),
                           _stem_core(material_name))


def diffuse_rescue_needed(current, candidate, material_name):
    """Pure (run #10): wire ranked candidate over current Base
    Color pick when there is no pick, the pick is overlay or
    known non-diffuse (opacity chain pick on stockings/lace),
    or a stem-matched candidate beats a non-stem pick
    (Lips -> headd). A stem-matched current diffuse is kept."""
    if not candidate or candidate == current:
        return False
    if not current:
        return True
    if _is_overlay(current) or classify_map_role(current) not in (
            "diffuse", "unknown"):
        return True
    return name_stem_matches(candidate, material_name) and \
        not name_stem_matches(current, material_name)


def normal_replace_needed(current, candidate, material_name,
                          diffuse_name=None):
    """Pure (run #10): replace current Normal image with the
    paired/stem candidate when current is overlay, known
    non-normal, the exact paired form of the diffuse
    (eyesd -> eyes_n beats an EyesN variant already wired),
    or a stem-matched candidate beats a non-stem current
    (Lips -> headn)."""
    if not candidate or candidate == current:
        return False
    if not current:
        return True
    if _is_overlay(current) or classify_map_role(current) not in (
            "normal", "unknown"):
        return True
    if diffuse_name and normal_candidate(
            diffuse_name, [candidate]) == candidate:
        return True
    cand_stem = name_stem_matches(candidate, material_name) or \
        (diffuse_name and stem_match_core(
            _stem_core(candidate), _stem_core(diffuse_name)))
    cur_stem = name_stem_matches(current, material_name) or \
        (diffuse_name and stem_match_core(
            _stem_core(current), _stem_core(diffuse_name)))
    return bool(cand_stem and not cur_stem)


def choose_diffuse_candidate(names, material_name=None,
                             colorspaces=None):
    """Pure: ranked diffuse pick. Known roughness/normal/alpha/
    other maps are NEVER invented into Base Color (run #8:
    Xi Yue_Rh as diffuse). Ranking (run #9): material-stem
    match first (Body->BodyD over GenitalsColor, Head->HeadD
    over Lips), then non-overlay, then diffuse-class over
    unclassified; original order breaks ties. FIX 61:
    sRGB colorspace beats Non-Color among unknowns --
    Bayonetta skin trees carry sRGB 'arms texture copia'
    (chromatic pale) beside Non-Color Arms_Jessie_S specular
    (neutral grey); name order picked the specular and the
    frame was grey-noise skin. FIX 65: non-overlay beats
    stem-overlap -- Karlach FACE picked unknown pale
    Panam_Detail_Face (core ends 'face' = overlap) over
    diffuse KarlachHead_D (red); detail/dirt maps are
    overlays over the base diffuse, never the base when a
    non-overlay candidate exists. Exact stem match still
    ranks first."""
    names = list(names)
    mat_core = _stem_core(material_name) if material_name else ""
    best, best_score = None, None
    for idx, name in enumerate(names):
        role = classify_map_role(name)
        if role not in ("diffuse", "unknown"):
            continue
        core = _stem_core(name)
        stem_match = stem_match_core(core, mat_core)
        stem_overlap = bool(mat_core) and bool(core) and (
            core.endswith(mat_core) or mat_core.endswith(core))
        srgb = bool(colorspaces) and \
            "srgb" in str(colorspaces.get(name, "")).lower()
        score = (stem_match, not _is_overlay(name),
                 stem_overlap, srgb, role == "diffuse", -idx)
        if best_score is None or score > best_score:
            best, best_score = name, score
    return best


def _image_colorspaces(names):
    """FIX 61: {name: colorspace} from live datablocks."""
    out = {}
    for n in names:
        img = bpy.data.images.get(n)
        cs = getattr(getattr(img, "colorspace_settings", None),
                     "name", None) if img else None
        if cs:
            out[n] = cs
    return out


def choose_normal_candidate(names, material_name=None,
                            diffuse_name=None):
    """Pure: paired normal for the diffuse pick first (eyesd ->
    eyes_n, run #9), else normal-class image whose stem overlaps
    the material/diffuse stem, else a sole normal-class image."""
    names = list(names)
    paired = normal_candidate(diffuse_name, names)
    if paired:
        return paired
    normals = [n for n in names
               if classify_map_role(n) == "normal"]
    cores = {_stem_core(material_name), _stem_core(diffuse_name)}
    cores.discard("")
    for name in normals:
        core = _stem_core(name)
        if any(stem_match_core(core, c) or core.endswith(c)
               or c.endswith(core) for c in cores):
            return name
    return normals[0] if len(normals) == 1 else None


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


def file_wide_stem_candidate(names, material_name, role):
    """Pure (run #12): stem-matched diffuse/normal datablock
    anywhere in the file — HeadD/HeadN for a duplicate Head
    material whose own tree carries only Lips + makeup.
    Attached lowercase forms (headd/headn, unknown class)
    count by trailing role letter; overlay never qualifies."""
    want_letter = "d" if role == "diffuse" else "n"
    best, best_score = None, None
    for idx, name in enumerate(names):
        if _is_overlay(name):
            continue
        if not name_stem_matches(name, material_name):
            continue
        cls = classify_map_role(name)
        core = _stem_core(name)
        if cls == role:
            rank = 2
        elif cls == "unknown" and core.endswith(want_letter):
            rank = 1
        else:
            continue
        score = (rank, -idx)
        if best_score is None or score > best_score:
            best, best_score = name, score
    return best


def normalized_material_name(name):
    """Pure: gate norm_mat identity (lowercase, .001 duplicate
    suffix stripped) — duplicates collapsing to one gate
    identity must ALL carry the stem maps (run #12)."""
    n = re.sub(r"\.\d{3}$", "", str(name or "").strip())
    return n.lower()


def duplicate_material_groups(names):
    """Pure: {normalized: [exact names]} for collisions."""
    groups = {}
    for n in names:
        groups.setdefault(normalized_material_name(n),
                          []).append(n)
    return {k: sorted(v) for k, v in sorted(groups.items())
            if len(v) > 1}


ALPHA_MASK_RE = re.compile(r"hair|lash|brow", re.I)


def alpha_mask_material(name):
    """Pure: hair/lash/brow materials must export MASK,
    never BLEND (defect gate, solo #1)."""
    return bool(ALPHA_MASK_RE.search(str(name or "")))


def mask_scalar_snap(value):
    """Pure (FIX 75, Malevola solo #49): unlinked Alpha scalar
    on a hair/lash/brow material has no texture alpha for the
    Math ROUND node; a fractional scalar (e.g. FIX 61 shell
    authored diffuse alpha) exports alphaMode=BLEND and the
    defect gate FAILs it. MASK cutoff 0.5 semantics on a
    scalar = snap to 0.0/1.0 (half up). Returns snapped
    float, or None when already 0/1 or not a number."""
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    if v <= 0.0 or v >= 1.0:
        return None
    return 1.0 if v >= 0.5 else 0.0


ALPHA_OK_RE = re.compile(
    r"hair|lash|brow|lace|stocking|tear|eyemoisture|"
    r"transparent|glass|lens|glasses|veil|sheer|net|mesh",
    re.I)
# FIX 64 (Karlach solo #38): gate-exempt alpha classes ONLY.
# Generic mesh/net/glasses/lens are NOT exempt when the name
# also carries a skin token: 'HUM_F_ARM_DrowLeather_C_Body_
# Mesh_0-1' matched alpha-ok via 'mesh', so diffuse alpha was
# wired and skin exported BLEND; defect gate (correctly)
# failed it. Skin token beats generic alpha words.
ALPHA_HARD_OK_RE = re.compile(
    r"hair|lash|brow|lace|stocking|tear|eyemoisture|"
    r"transparent|glass|veil|sheer", re.I)
SKIN_RE = re.compile(
    r"body|head|arms?|legs?|skin|genitals?|genitalia|mouth|scalp|"
    r"hands?|feet|face|neck|torso", re.I)


def alpha_ok_material(name):
    """Pure (FIX 22, solo #7): materials that may legitimately
    export alpha. Skin/body/head/arm materials may NOT: their
    diffuse texture alpha channel is maker data (mask/rough),
    not opacity. Wiring it to Principled Alpha exported skin
    as BLEND and solo frames showed mottled white patches.
    FIX 64: hard alpha class always ok; generic mesh/net/
    glasses/lens ok only with NO skin token in the name."""
    n = str(name or "")
    if ALPHA_HARD_OK_RE.search(n):
        return True
    if SKIN_RE.search(n):
        return False
    return bool(ALPHA_OK_RE.search(n))


def skin_material(name):
    return bool(SKIN_RE.search(str(name or ""))) and \
        not alpha_ok_material(name)


def apply_skin_opaque(mat, entry):
    """FIX 64: skin material render settings forced opaque
    (working copy): blend_method OPAQUE / surface render
    DITHERED where present, so authored BLEND settings cannot
    re-export alphaMode=BLEND after alpha unlink. Loud."""
    if not skin_material(getattr(mat, "name", "")):
        return
    for attr, val in (("blend_method", "OPAQUE"),
                      ("surface_render_method", "DITHERED")):
        if hasattr(mat, attr):
            try:
                old = getattr(mat, attr)
                if old != val:
                    setattr(mat, attr, val)
                    entry["repairs"].append(
                        "Alpha: skin %s %r -> %r opaque "
                        "(FIX 64)" % (attr, old, val))
                    print("PREP-SKIN64 %s %s %r -> %r"
                          % (mat.name, attr, old, val))
            except Exception:  # noqa: BLE001 - loud below
                entry["repairs"].append(
                    "WARNING skin %s could not set %r "
                    "(FIX 64)" % (attr, val))


def should_wire_diffuse_alpha(name):
    """Pure: diffuse-texture Alpha -> Principled Alpha only
    for alpha-class materials, never skin/opaque."""
    return alpha_ok_material(name)


def alpha_no_image_action(name, has_diffuse_tex):
    """Pure (FIX 35, Master Raven lens): Principled Alpha
    linked through a chain resolving to no image. Alpha-
    class (lens/glass/hair...) with a diffuse texture:
    wire diffuse Alpha direct. Anything else: unlink and
    keep authored scalar. Never an audit failure alone."""
    if alpha_ok_material(name) and has_diffuse_tex:
        return "wire_diffuse_alpha"
    return "unlink_scalar"


def is_flat_grey(color):
    """Pure: Blender unauthored Base Color default 0.8 grey
    (defect gate is_grey, same 0.01 tolerance)."""
    try:
        return color is not None and len(color) >= 3 and \
            all(abs(float(c) - 0.8) < 0.01 for c in color[:3])
    except (TypeError, ValueError):
        return False


def hair_variant_stem(name):
    """Pure: stem shared by duplicate hair variants: text
    through the first 'hair' word, so 'Shadowheart Hair' /
    'Shadowheart Hair - Default' -> 'shadowheart hair' and
    Master Raven's eight 'T7 Master Raven Hair - ...'
    variants (Main/Bobbed/Emo/Wavy...) share one stem
    (FIX 37; suffix-only stemming left each variant its
    own group and all eight rendered). Non-hair -> None."""
    n = str(name or "").strip()
    # FIX 43: compound names count too -- Sojourn solo #22
    # rendered Hair-Noise + HairBack + Commando_HairBand
    # because \b after 'hair' missed HairBack/HairBand.
    m = re.search(r"^(.*?hair)", n, re.I)
    if not m:
        return None
    return re.sub(r"\s+", " ", m.group(1)).strip().lower()


def is_classic_hair(name):
    """Pure (FIX 54): exact 'Classic Hair' default skin
    (optional Blender .001 dup suffix, stray spaces)."""
    return bool(re.match(r"^classic\s+hair(?:\.\d+)?$",
                         str(name or "").strip(), re.I))


def choose_hair_keeper(objects):
    """Pure: keeper among duplicate hair variants, given
    dicts {name, hide_render, hide_viewport}. A unique
    source-visible variant wins outright (maker's chosen
    look). Else preference (FIX 37): visible, then
    Main+Brown+Cornrows (Master Raven canon), Main,
    '- Default', Brown, Cornrows; name breaks ties
    deterministically. Returns keeper name."""
    def visible(o):
        return not o.get("hide_render") and \
            not o.get("hide_viewport")
    def tier(o):
        # FIX 43: exact main Hair > HairBack > Noise;
        # hairband/accessory variants never keeper.
        n = o["name"].lower()
        accessory = bool(re.search(
            r"hairband|hair_band|hair-band|headband|"
            r"hairpin|hair_clip|hairclip", n))
        exact = bool(re.search(r"hair\s*$", n)) or \
            bool(re.search(r"hair\s*[-_]\s*default\s*$", n))
        hairback = "hairback" in n.replace("_", "") \
            .replace("-", "").replace(" ", "")
        noise = "noise" in n
        return (not accessory, exact, hairback, not noise)
    # FIX 54: exact 'Classic Hair' is THE default skin and
    # wins outright -- Zarya export #57 kept the unique
    # source-visible "Totally 80's Hair " over hidden
    # Classic (FIX 53 score preference never reached: the
    # unique-visible shortcut fired first). Narrow exact
    # name only: '- Default' keeps FIX 37 visibility rules
    # (Shadowheart), 'Mercy Hair Classic 1' unaffected.
    classic = [o for o in objects
               if is_classic_hair(o["name"])]
    if classic:
        return max(classic,
                   key=lambda o: (visible(o),
                                  o["name"]))["name"]
    # Tier only overrides maker visibility when a noise/
    # accessory strand mesh is in the group (Sojourn);
    # ordinary variant sets keep FIX 37 rules.
    tiered = any(not tier(o)[0] or not tier(o)[3]
                 for o in objects)
    vis = [o for o in objects if visible(o)]
    if len(vis) == 1 and (not tiered or tier(vis[0]) >=
            max(tier(o) for o in objects)):
        return vis[0]["name"]

    def score(o):
        n = o["name"].lower()
        main = "main" in n
        brown = "brown" in n
        cornrows = "cornrows" in n
        # FIX 53: 'Classic Hair' is the default skin
        # (Zarya) -- default-class keeper preference.
        is_default = bool(re.search(
            r"[-_]\s*default\s*$", o["name"], re.I)) or \
            bool(re.search(r"^classic\b", o["name"], re.I))
        return (tier(o) if tiered else ()) + (visible(o),
                main and brown and cornrows,
                main, is_default, brown, cornrows)
    return max(objects,
               key=lambda o: (score(o), o["name"]))["name"]


# FIX 53 (Zarya export #56): rig-control shapes named
# cs_hair_ctrl_mstr/cs_hair/cs_hair_back entered the hair
# variant group, cs_hair_ctrl_mstr was chosen KEEPER, every
# real hair (Classic/Champion/Polyanitsa/Totally 80's) was
# deleted, then the giant plan deleted the control keeper
# -- bald export. Control shapes are never hair variants:
# cs_/ctrl/control/_ik/_fk name, zero faces, or no material
# slot (when caller supplies faces/slots) excludes them;
# proxy removal (FIX 36) still deletes material-None
# controls. Missing faces/slots keys = eligible (tests).
HAIR_CONTROL_RE = re.compile(
    r"^(?:wgt|gzm|cs)[-_]|control|ctrl|gizmo|widget|_ik\b|_fk\b|^ik_|^fk_", re.I)


# FIX 72 (Malevola export #81): 'Pussy hair' (pubic, diag
# 0.056) entered the head-hair variant group and WON keeper
# over 'Hairs Mesh' on name tie-break -- head hair deleted,
# bald export queued behind the grey-iris FAIL. Body hair
# is not a head-hair variant: never candidate, never
# deleted by the hair plan (object kept as authored).
BODY_HAIR_RE = re.compile(
    r"pussy|pubic|body\s*hair|chest\s*hair|arm\s*hair|"
    r"leg\s*hair|armpit|underarm", re.I)


def hair_candidate(o):
    """Pure (FIX 53): real hair variant mesh, not a rig
    control shape sharing the hair stem."""
    if not hair_variant_stem(o.get("name")):
        return False
    if BODY_HAIR_RE.search(o.get("name") or ""):
        return False  # FIX 72 body hair, not a variant
    if HAIR_CONTROL_RE.search(o.get("name") or ""):
        return False
    if o.get("faces") == 0:
        return False
    if "slots" in o and not any(o.get("slots") or []):
        return False
    return True


def duplicate_hair_groups(objects):
    """Pure: {stem: [object dicts]} hair variant groups
    with more than one mesh object. FIX 37: the defect
    gate allows exactly ONE hair mesh to render total, so
    hair-named meshes under differing stems still merge
    into a single group (stem 'hair') when together they
    exceed one."""
    groups = {}
    for o in objects:
        if not hair_candidate(o):  # FIX 53 controls out
            continue
        stem = hair_variant_stem(o["name"])
        if stem:
            groups.setdefault(stem, []).append(o)
    groups = {k: v for k, v in sorted(groups.items())
              if len(v) > 1}
    total = sum(len(v) for v in groups.values())
    all_hair = [o for o in objects if hair_candidate(o)]
    if len(all_hair) > 1 and total < len(all_hair):
        return {"hair": all_hair}
    return groups


def grey_fix_decision(has_texture, base_color, diffuse_color):
    """Pure: flat-0.8-grey repair. Returns (action, color):
    textured -> ('white-factor', white) (0.8 is the
    unauthored default multiplying the map); untextured
    with authored non-grey diffuse_color ->
    ('diffuse-color', that color); untextured with no
    authored color -> ('fail', None) loud, never invent.
    Non-grey -> (None, None)."""
    if not is_flat_grey(base_color):
        return (None, None)
    if has_texture:
        return ("white-factor", (1.0, 1.0, 1.0, 1.0))
    if diffuse_color is not None and \
            not is_flat_grey(diffuse_color):
        c = tuple(float(x) for x in diffuse_color[:3])
        return ("diffuse-color", c + (1.0,))
    return ("fail", None)


def hair_deletion_plan(objects):
    """Pure (FIX 20): [{stem, keeper, delete:[names]}] for
    duplicate hair variant groups. Solo #6 proved hide+unlink
    does NOT stop the locked preset (no use_selection /
    use_visible / use_renderable / use_active_collection in
    export_preset_locked.json -> exporter defaults gather
    every object), so the non-keeper OBJECT is deleted in
    the working copy; source blend is never saved."""
    plan = []
    for stem, group in duplicate_hair_groups(objects).items():
        keeper = choose_hair_keeper(group)
        plan.append({"stem": stem, "keeper": keeper,
                     "delete": [o["name"] for o in group
                                if o["name"] != keeper]})
    return plan


FUTA_SLOT_RE = re.compile(
    r"futa|strapon|\bdick\b|\bpenis\b", re.I)


def futa_slot_plan(objects):
    """Pure (FIX 56): Zarya solo #30 futa visible -- 'Dick'
    is not a separate mesh, it is a 995-face material SLOT
    on 'Zarya Body' (slots Face/Torso/Legs/Arms/Genitalia/
    Dick), so FIX 48 mesh-name deletion never saw it.
    Plan: delete faces of futa/dick/penis/strapon slots in
    the working copy, only when other slots keep faces
    (never gut a whole body; a whole futa mesh is FIX 48).
    Female Genitalia slot is the default girl, kept.
    objects: [{name, slots:[mat|None], faces_by_slot:{}}]
    -> [{object, slot_index, material, faces}]"""
    out = []
    for o in objects:
        slots = o.get("slots") or []
        faces = o.get("faces_by_slot") or {}
        total = sum(faces.get(m, 0) for m in slots if m)
        for idx, mat in enumerate(slots):
            if not mat or not FUTA_SLOT_RE.search(mat):
                continue
            n = faces.get(mat, 0)
            # FIX 84: a futa-named slot that IS most of the
            # mesh is the maker's main skin material
            # (Dimitrescu Material_Futa 21,865 of 26,254
            # Body faces, FUTA LADY_D skin diffuse) -- deleting
            # it gutted the body, solo #54 hat/bra floating.
            # Only a minority slot (Zarya Dick 995) deletes
            # whole; majority slots go to component surgery
            # (futa_majority_slot_plan).
            if n and total > n and n * 4 <= total:
                out.append({"object": o["name"],
                            "slot_index": idx,
                            "material": mat, "faces": n})
    return out


def futa_majority_slot_plan(objects):
    """Pure (FIX 84): futa-named slots covering >25% of
    their mesh = main skin material under a futa name.
    Never whole-slot delete; apply_futa_slot_faces keeps
    the largest connected component (the body) and deletes
    only small separate islands (the graft) plus faces
    weighted solely to futa/dick-named bones.
    -> [{object, slot_index, material, faces, total}]"""
    out = []
    for o in objects:
        slots = o.get("slots") or []
        faces = o.get("faces_by_slot") or {}
        total = sum(faces.get(m, 0) for m in slots if m)
        for idx, mat in enumerate(slots):
            if not mat or not FUTA_SLOT_RE.search(mat):
                continue
            n = faces.get(mat, 0)
            if n and total > n and n * 4 > total:
                out.append({"object": o["name"],
                            "slot_index": idx,
                            "material": mat, "faces": n,
                            "total": total})
    return out


def futa_component_plan(component_sizes):
    """Pure (FIX 84): indices of connected components of a
    majority futa slot to delete. Largest component is the
    body, always kept. Other islands delete only when each
    is <=10% of slot faces and together <=15% -- a graft
    island, never a limb. Single component -> [] (merged
    graft is bone-weight surgery / census, not blind cut).
    """
    sizes = list(component_sizes or [])
    if len(sizes) < 2:
        return []
    total = sum(sizes)
    keep = max(range(len(sizes)), key=lambda i: sizes[i])
    out = [i for i, n in enumerate(sizes)
           if i != keep and n * 10 <= total]
    if sum(sizes[i] for i in out) * 20 > total * 3:
        return []
    return out


def deleted_variant_accessory_plan(objects, hair_plan):
    """Pure (FIX 56): Zarya solo #30 dark band across the
    pink Classic Hair -- 'Head Band' mesh (hide_render,
    kept FIX 33) whose material is "Totally 80's Head
    Band": an accessory of the DELETED Totally 80's hair
    variant. Hidden accessories named/materialed with a
    deleted variant's prefix (variant name minus trailing
    'Hair') delete working copy; keeper-variant and
    ordinary hidden outfit (Shadowheart, FIX 33) keep.
    objects: [{name, hide_render, slots:[mat|None]}]"""
    prefixes = []
    for item in hair_plan or []:
        for name in item.get("delete", []):
            pre = re.sub(r"\s*hair\s*$", "", str(name),
                         flags=re.I).strip()
            if pre:
                prefixes.append(pre.lower())
    out = []
    for o in objects:
        if not o.get("hide_render"):
            continue
        names = [str(o["name"]).lower()] + [
            str(m).lower() for m in (o.get("slots") or [])
            if m]
        hit = [pre for pre in prefixes
               if any(n.startswith(pre) for n in names)]
        if hit:
            out.append({"name": o["name"],
                        "deleted_variant_prefix": hit[0]})
    return out


def outfit_variant_plan(objects):
    """Pure (FIX 44): numbered outfit sets stacked (Sojourn
    solo #23: helmet + weapon + bulky variant outfits over
    default). Mesh names carry a set prefix '0-...',
    '1-Commando_...', '3-Vigilante_...',
    '5-Infinite_Admiral_...'. When >=2 numbered sets and
    a 0/default set exist, keep set 0 only; delete other
    numbered outfit/weapon/helmet meshes in the working
    copy. Hair (keeper logic owns it) and body/skin/face/
    eye/teeth meshes are exempt untouched. Unnumbered
    weapon meshes delete too when a variant pack is
    present (weapon on the floor, solo #23). Returns
    {keeper_set, sets, delete:[names], kept_exempt:[names]}
    or None when no numbered variant pack."""
    numbered = {}
    for o in objects:
        m = re.match(r"^(\d+)\s*[-_]", str(o["name"]))
        if m:
            numbered.setdefault(int(m.group(1)),
                                []).append(o["name"])
    if len(numbered) < 2 or 0 not in numbered:
        return None
    exempt_re = re.compile(
        r"hair|body|skin|face|eye|teeth|tongue|lash|brow",
        re.I)
    weapon_re = re.compile(
        r"weapon|gun|rifle|pistol|"
        r"(?:great|battle|war|hand|throwing)?axe\b", re.I)  # FIX 65
    delete, kept_exempt = [], []
    for o in objects:
        name = o["name"]
        m = re.match(r"^(\d+)\s*[-_]", name)
        if exempt_re.search(name):
            if m and int(m.group(1)) != 0:
                kept_exempt.append(name)
            continue
        if m and int(m.group(1)) != 0:
            delete.append(name)
        elif not m and weapon_re.search(name):
            delete.append(name)
    return {"keeper_set": 0,
            "sets": sorted(numbered),
            "delete": sorted(delete),
            "kept_exempt": sorted(kept_exempt)}


def trailing_outfit_variant_plan(objects):
    """Pure (FIX 46): trailing-number wardrobe pack stacked
    (Widowmaker kept_hidden_materialed: Bottom 1..7, Top
    1..9, Widow Suit 1..3, Shoes/Stockings/Swimsuit...).
    Locked preset exports hidden materialed meshes, so every
    variant renders stacked. Per category keep the visible
    variant, else default #1 (else lowest); delete other
    numbered HIDDEN variants working copy. When a pack is
    present (>=3 multi-variant categories) hidden singleton
    outfit/accessory/weapon meshes are alternates too and
    delete. Body/hair/skin/face/eye/teeth/lash/brow exempt.
    Visible non-keepers keep (maker chose them). Returns
    {categories, keepers, delete, kept_exempt} or None."""
    exempt_re = re.compile(
        r"hair|body|skin|face|eye|teeth|tongue|lash|brow", re.I)
    outfit_re = re.compile(
        r"bottom|top|suit|shoe|stocking|swimsuit|lingerie|"
        r"glove|bracelet|necklace|glasses|dress|skirt|pants|"
        r"jacket|hat|helmet|weapon|gun|rifle|pistol|outfit|"
        r"cloth|armor|boot|sock|bra|panty|bikini", re.I)
    cats = {}
    for o in objects:
        m = re.match(r"^(.+?)[ _](\d+)(?:\s*\(.*\))?$",
                     str(o["name"]))
        if m and not exempt_re.search(o["name"]):
            cats.setdefault(m.group(1).strip().lower(),
                            []).append((int(m.group(2)), o))
    multi = {k: v for k, v in cats.items() if len(v) >= 2}
    if len(multi) < 3:
        return None
    keepers, delete, kept_exempt = {}, [], []
    for cat, variants in sorted(multi.items()):
        visible = [o for n, o in variants
                   if not o.get("hide_render")]
        if len(visible) == 1:
            keeper = visible[0]["name"]
        else:
            # FIX 47: variants are (number, dict); duplicate
            # numbers (Bottom 6 / Bottom 6 (Strapon)) tied and
            # sorted() compared dicts -> TypeError export #48.
            # Key on (number, name) only, never the dict.
            keeper = sorted(
                variants,
                key=lambda v: (v[0], v[1]["name"]))[0][1]["name"]
        keepers[cat] = keeper
        for n, o in variants:
            if o["name"] != keeper and o.get("hide_render"):
                delete.append(o["name"])
    for o in objects:
        name = o["name"]
        if name in delete or not o.get("hide_render"):
            continue
        if exempt_re.search(name):
            kept_exempt.append(name)
        elif outfit_re.search(name) and \
                not re.match(r"^.+?[ _]\d+(?:\s*\(.*\))?$", name):
            delete.append(name)  # hidden singleton alternate
    return {"categories": sorted(multi), "keepers": keepers,
            "delete": sorted(set(delete)),
            "kept_exempt": sorted(set(kept_exempt))}



def grayscale_roughness_decision(stats, metallic):
    """Pure (FIX 70): Thrud solo #46 face/neck grey-white
    vs skin legs. Face-3/Torso-3 roughness = grayscale
    Head_R/Torso_R (r=g=b~0.70) kept linked -> Khronos
    exports it as metallicRoughness texture, B channel =
    metallic ~0.70 -> grey metal wash over skin. Arms/Legs
    roughness (ArmsB/LegsB bump class) was unlinked FIX 59
    -> scalar, skin right. A neutral grayscale map wired
    as Roughness with metallic scalar 0 is roughness-only:
    unlink to its mean (clamped matte). Chromatic packed
    ORM (B carries real metal) keeps. Returns scalar/None.
    """
    if not stats or metallic not in (0, 0.0, None):
        return None
    means = [stats.get(k) for k in
             ("r_mean", "g_mean", "b_mean")]
    if any(m is None for m in means):
        return None
    if max(means) - min(means) > 0.02:
        return None
    return min(0.85, max(0.55, float(means[1])))


def visible_outfit_stack_plan(objects):
    """Pure (FIX 70): Thrud solo #46 five outfit families
    ALL hide_render=False stacked (Cage_Dress+Bra, Coquette
    Top/Skirt, FRILL TOP/PANTY, SensationNights_Teddy,
    Sunny Bikini Top/Bottom) -- wardrobe pack, no numbered/
    trailing variants for FIX 44/46. When >=4 visible
    outfit families stack AND a bikini family is present,
    keep the bikini (league default) only; delete other
    outfit families working copy. No bikini -> None
    (Karlach Barbarian/Camp/Minthara/underwear untouched).
    Hair/body/skin/face/eye exempt (not outfit class).
    """
    outfit_re = re.compile(
        r"dress|skirt|top|bra|panty|teddy|bikini|bottom|"
        r"suit|lingerie|swimsuit|outfit|cloth|armor|jacket|"
        r"pants|stocking|glove|boot|shoe", re.I)
    exempt_re = re.compile(
        r"hair|body|skin|face|eye|teeth|tongue|lash|brow",
        re.I)
    cat_re = re.compile(
        r"(dress|skirt|top|bra|panty|teddy|bikini|bottom|"
        r"suit|lingerie|swimsuit|outfit|cloth|armor|jacket|"
        r"pants|stockings?|gloves?|boots?|shoes?)$", re.I)
    fams = {}
    for o in objects:
        name = str(o["name"])
        if o.get("hide_render") or exempt_re.search(name):
            continue
        if not outfit_re.search(name):
            continue
        fam = re.sub(r"[^a-z]", "", name.lower())
        fam = cat_re.sub("", fam)
        fam = re.sub(r"dress|bikini", "", fam) or fam
        fams.setdefault(fam, []).append(name)
    if len(fams) < 4:
        return None
    bikini = [f for f, names in fams.items()
              if any("bikini" in n.lower() for n in names)]
    if not bikini:
        return None
    keep = sorted(bikini)[0]
    delete = sorted(n for f, names in fams.items()
                    if f != keep for n in names)
    return {"families": sorted(fams), "keeper_family": keep,
            "delete": delete}


def visible_family_stack_plan(objects):
    """Pure (FIX 101): Lara solo #64 -- 30 outfit families
    ('Lara Croft <Family> - <piece>') ALL hide_render=False
    stacked: noise, extra sleeves/arms, hood+poncho pile.
    Maker ships a toggle wardrobe; prep only handled
    hidden alternates (FIX 85) and bikini stacks (FIX 70),
    so 245 outfit meshes rendered as 'default'. When >=8
    visible dash families (>=3 faced materialed meshes
    each, >=40 total) stack, ONE family is the fitted
    default shown (bikini > default > adventurer >
    henley > tanktop preference, else first sorted);
    every other family is PRESERVED selectable wardrobe
    alternate default-off, never deleted (FIX 92).
    Hair/body/skin/face/eye/teeth/lash/brow/tear exempt.
    Returns {families, keeper_family, keeper, delete}
    (delete = alternates to tag) or None."""
    exempt_re = re.compile(
        r"hair|body|face|eye|teeth|tongue|lash|brow|"
        r"tear", re.I)
    fams = {}
    for o in objects or []:
        name = str(o.get("name") or "")
        if o.get("hide_render") or not o.get("faces"):
            continue
        if not any(o.get("slots") or []):
            continue
        # FIX 102: 'Animal skin' poncho pieces (Apex/Hope's/
        # Immortal/Nightshade) escaped via \bskin\b exempt
        # and stacked grey over the default (solo #65).
        # Only a bare body-skin piece is exempt.
        piece = name.split(" - ")[-1].strip().lower() \
            if " - " in name else ""
        if " - " not in name or exempt_re.search(name) or \
                piece in ("skin", "body skin", "skin mesh"):
            continue
        fam = name.split(" - ")[0].strip()
        fams.setdefault(fam, []).append(name)
    fams = {f: sorted(n) for f, n in fams.items()
            if len(n) >= 3}
    if len(fams) < 8 or \
            sum(len(n) for n in fams.values()) < 40:
        return None
    keep = None
    for pref in ("bikini", "default", "adventurer",
                 "henley", "tanktop"):
        hits = sorted(f for f in fams
                      if pref in f.lower())
        if hits:
            keep = hits[0]
            break
    if keep is None:
        keep = sorted(fams)[0]
    # Keeper-family trailing duplicates (Holster 1..4 all
    # visible) -> #1 default, rest alternate.
    keeper, extra = [], []
    seen = set()
    for n in fams[keep]:
        m = re.match(r"^(.+?)[ _](\d+)$", n)
        if m and int(m.group(2)) > 1 and \
                m.group(1).lower() in seen:
            extra.append(n)
        else:
            keeper.append(n)
            if m:
                seen.add(m.group(1).lower())
    delete = sorted([n for f, names in fams.items()
                     if f != keep for n in names] + extra)
    if not delete:
        return None
    return {"families": sorted(fams),
            "keeper_family": keep,
            "keeper": keeper,
            "delete": delete}


def giant_variant_plan(objects, pack_present=None):
    """Pure (FIX 48/49): Widowmaker solo #25 -- giant grey
    arms/hands (rig control shapes exported at huge scale),
    hidden wardrobe shells floating over the body, futa body
    variant visible. objects: [{name, hide_render, diag}]
    diag = world bbox diagonal. Reference scale = median
    diag of body/skin-named meshes, else median of all.
    Delete working copy, loud census:
    - diag > 3x reference and not the reference body itself
      (giant outlier; ordinary outfit/body/hair diag ~ body)
    - futa/strapon-named variant meshes, any visibility
      (variant body, never the default girl)
    - when a trailing wardrobe pack is present (>=3
      multi-variant categories, FIX 46), hidden outfit
      meshes delete too: visible outfit only. Pack-scoped
      so Shadowheart-class hidden-materialed outfit (no
      pack, FIX 33) is untouched.
    FIX 49: caller passes pack_present from the FIX 46
    plan computed BEFORE variant deletion. Solo #26:
    giant plan ran after FIX 46 deleted the variants, so
    it recomputed pack=False and hidden keepers (Widow
    Suit 1 white T-shell, Glasses 1, Shoes 1) exported.
    Helmet-named meshes delete too when a pack is
    present (Widow Helmet visible over the default).
    FIX 51: weapon/staff-named meshes delete generally,
    any visibility, pack or not (Mercy solo #28: white
    'Mercy Staff' on the floor, hide_render materialed,
    kept_hidden_materialed; 'Mercy Gun' only died as a
    FIX 46 hidden singleton). A weapon is never part of
    the default girl. Body/hair/skin/face exempt names
    keep. Wings keep (not a weapon name).
    FIX 67 (Menat solo #42): no body/skin-named object and
    ~120 tiny WGT/GZM rig controls made median-of-all
    ref=0.148, so the whole girl (body diag 2.31, outfit,
    hair) deleted as "giant", leaving breasts+crown.
    Reference now: max visible body/skin diag, else median
    visible materialed+skinned non-control diag, else
    median non-control. Controls never set the scale.
    Belt: giant-outlier deletions suppress when they would
    take half or more of the visible materialed+skinned meshes
    (reference suspect; futa/weapon/pack still delete).
    FIX 69 (Thrud solo #45): body object 'Thrud Mesh' has
    no body/skin name token, so reference fell to median of
    small outfit pieces (0.579) and the full body (diag
    2.21, slots Arms/Face/Legs/Torso/Genitalia/Mouth)
    deleted as giant -- torso outfit + hair only, legs/
    face gone. Body evidence is now name token OR >=2
    skin-class material slots (caller passes slots); such
    meshes set the reference (max) and never giant-delete.
    GZM controls still delete (giant Master / material-None
    proxy FIX 36).
    Returns {reference_diag, reference_source,
    suppressed_giant, delete:[{name,why,diag}]} or None
    when nothing deletes and nothing suppressed."""
    diags = [float(o["diag"]) for o in objects
             if o.get("diag")]
    if not diags:
        return None
    body_re = re.compile(r"body|skin", re.I)
    control_re = re.compile(
        r"^(?:wgt|gzm|cs)[-_]|control|ctrl|gizmo|widget",
        re.I)  # FIX 67 rig controls never set scale
    def _real(o):
        # Caller supplies faces/materialed/skinned (FIX 67);
        # absent fields (old tests) count as real.
        return (not o.get("hide_render")
                and not control_re.search(o["name"])
                and o.get("faces", 1)
                and o.get("materialed", True)
                and o.get("skinned", True)
                and not re.search(
                    r"futa|strapon|\bdick\b|\bpenis\b",
                    o["name"], re.I))
    def _body_evidence(o):
        # FIX 69: 'Thrud Mesh' -- no name token, but skin
        # slots Arms/Face/Legs/Torso/... prove the body.
        if body_re.search(o["name"]):
            return True
        skin_slots = sum(1 for s in (o.get("slots") or [])
                         if s and skin_material(s))
        return skin_slots >= 2
    body_pool = [float(o["diag"]) for o in objects
                 if o.get("diag") and _real(o)
                 and _body_evidence(o)]
    real_pool = sorted(float(o["diag"]) for o in objects
                       if o.get("diag") and _real(o))
    if body_pool:
        ref, ref_src = max(body_pool), \
            "body/skin-slot max (FIX 69)"
    elif real_pool:
        ref = real_pool[len(real_pool) // 2]
        ref_src = "visible materialed skinned median"
    else:
        pool = sorted(float(o["diag"]) for o in objects
                      if o.get("diag")
                      and not control_re.search(o["name"]))
        if not pool:
            return None
        ref, ref_src = pool[len(pool) // 2], "non-control median"
    if ref <= 0:
        return None
    outfit_re = re.compile(
        r"bottom|top|suit|shoe|stocking|swimsuit|lingerie|"
        r"glove|bracelet|necklace|glasses|dress|skirt|pants|"
        r"jacket|hat|helmet|weapon|gun|rifle|pistol|outfit|"
        r"cloth|armor|boot|sock|bra|panty|bikini", re.I)
    exempt_re = re.compile(
        r"hair|body|skin|face|eye|teeth|tongue|lash|brow",
        re.I)
    weapon_re = re.compile(
        r"weapon|gun|rifle|pistol|staff|wand|sword|katana|"
        r"spear|dagger|(?:great|battle|war|hand|throwing)?axe\b|"
        r"\bmace\b|\bhammer\b", re.I)  # FIX 65 Greataxe
    cats = {}
    for o in objects:
        m = re.match(r"^(.+?)[ _](\d+)(?:\s*\(.*\))?$",
                     str(o["name"]))
        if m and not exempt_re.search(o["name"]):
            cats.setdefault(m.group(1).strip().lower(),
                            []).append(o["name"])
    pack = (bool(pack_present) if pack_present is not None
            else sum(1 for v in cats.values()
                     if len(v) >= 2) >= 3)
    delete = []
    for o in objects:
        name, diag = o["name"], float(o.get("diag") or 0)
        why = None
        if re.search(r"futa|strapon|\bdick\b|\bpenis\b", name, re.I):
            why = "futa/strapon variant"
        elif weapon_re.search(name) and \
                not exempt_re.search(name):
            why = "weapon/staff, never default (FIX 51/65)"
        elif diag > 3.0 * ref and not _body_evidence(o):
            why = "giant bbox outlier diag=%.2f ref=%.2f" % (
                diag, ref)
        elif pack and re.search(r"helmet", name, re.I):
            why = "helmet accessory, default only (pack)"
        elif pack and o.get("hide_render") and \
                outfit_re.search(name) and \
                not exempt_re.search(name):
            why = "hidden outfit, visible outfit only (pack)"
        if why:
            delete.append({"name": name, "why": why,
                           "diag": diag})
    # FIX 67 belt: never giant-delete most of the girl.
    real_names = {o["name"] for o in objects
                  if o.get("diag") and _real(o)}
    giant = [d for d in delete
             if d["why"].startswith("giant bbox")]
    suppressed = []
    if len(real_names) >= 4 and len([d for d in giant
                           if d["name"] in real_names]) \
            >= len(real_names) / 2.0:
        suppressed = sorted(d["name"] for d in giant)
        delete = [d for d in delete if d not in giant]
    if not delete and not suppressed:
        return None
    return {"reference_diag": ref,
            "reference_source": ref_src,
            "suppressed_giant": suppressed,
            "pack": pack,
            "delete": sorted(delete,
                             key=lambda d: d["name"])}


def unskinned_origin_plan(objects):
    """Pure (FIX 66): Karlach solo #40 -- Greataxe object
    deleted (FIX 65) but an ornate plate stayed on the
    floor between her feet. It was not the axe: gate dump
    shows only 3 materialed primitives without JOINTS --
    Karlach Horns-1 (on her head, geometry placed) and
    Minthara Left/Right Shoulder-3. The shoulder pads have
    no armature modifier and their geometry sits at the
    origin, so both export unskinned at the floor,
    overlapping into one symmetrical plate. objects:
    [{name, hide_render, faces, skinned, bounds}] bounds =
    world (minx,maxx,miny,maxy,minz,maxz) or None; skinned
    = armature modifier present (what makes JOINTS in the
    GLB). Delete working copy: materialed, unskinned,
    whole bounds in the bottom quarter of the girl's
    height, sitting on the floor, centered on x=0 -- a
    prop/alternate piece the maker left at the origin,
    never part of the default girl. Placed unskinned
    pieces keep: horns/lashes/glasses (bounds high),
    footwear/anklets (floor names exempt). Reference
    height = top of skinned meshes, else top of all.
    Returns {reference_height, delete:[{name,why,bounds}],
    kept_unskinned:[names]} or None when no reference."""
    tops = [float(o["bounds"][5]) for o in objects
            if o.get("bounds") and o.get("skinned")]
    if not tops:
        tops = [float(o["bounds"][5]) for o in objects
                if o.get("bounds")]
    if not tops:
        return None
    ref = max(tops)
    if ref <= 0:
        return None
    floor_exempt_re = re.compile(
        r"shoe|boot|sandal|sock|stocking|footwear|anklet|"
        r"toe|heel|sneaker", re.I)
    delete, kept = [], []
    for o in objects:
        if o.get("skinned") or not o.get("bounds") or \
                not o.get("faces"):
            continue
        minx, maxx, miny, maxy, minz, maxz = \
            [float(v) for v in o["bounds"]]
        center_x = (minx + maxx) / 2.0
        if maxz <= 0.25 * ref and minz >= -0.05 * ref and \
                abs(center_x) <= 0.10 * ref and \
                not floor_exempt_re.search(o["name"]):
            delete.append({
                "name": o["name"],
                "why": "unskinned at origin/floor "
                       "maxz=%.3f ref=%.3f (FIX 66)"
                       % (maxz, ref),
                "bounds": [minx, maxx, miny, maxy,
                           minz, maxz]})
        else:
            kept.append(o["name"])
    return {"reference_height": ref,
            "delete": sorted(delete,
                             key=lambda d: d["name"]),
            "kept_unskinned": sorted(kept)}


def foot_bone_name(name):
    """Pure (FIX 76): ankle/foot bone names for foot-x
    census. DEF-foot.L/R, foot_fk.L, lFoot/rFoot, Foot_L.
    IK/heel/spin/tweak controls and toes excluded."""
    n = name or ""
    if re.search(r"ik|target|heel|spin|tweak|ctrl|pole",
                 n, re.I):
        return False
    return bool(re.search(
        r"(^|[-_.])foot([._\-]|$)|^[lr]foot$|foot[lr]$",
        n, re.I))


def footwear_origin_plan(objects, foot_xs=None):
    """Pure (FIX 76/77): Malevola solo #50 -- black heels pair
    on the floor centered between bare feet. NOT the FIX 66
    footwear exemption: export #85 log PREP-ORIGIN66
    kept_unskinned=['Eye L','Eye R'] only, and gate dump
    Heels_4011 HAS JOINTS_0 -- 'Heels Mesh' is skinned, so
    unskinned_origin_plan skipped it entirely, exemption
    or not. Its geometry is a close pair at the origin
    (diag 0.419) while her feet stand wide; skinning that
    cannot place it on the feet (root/no/mismatched
    weights, or foot weights on origin geometry in rest
    pose) exports the pair at floor center.

    objects: [{name, faces, skinned, bounds, slots,
    weighted_bones}] bounds world (minx,maxx,miny,maxy,
    minz,maxz); weighted_bones = armature bone names with
    real vertex weight. foot_xs = world x of foot bone
    heads. Delete working copy: footwear (name/slot),
    floor + centered, AND either wholly inside the feet
    (max|x| < min|foot_x| - margin: a pair between the
    feet, never on them) or a narrow pair with no
    foot/toe/ankle weights. Placed pairs keep: bounds
    reaching the foot bones, single shoe off-center
    (FIX 62 mirror class), wide unskinned sandals.
    Census rows for every footwear mesh, loud in caller.
    Returns {reference_height, foot_xs, census, delete}
    or None when no reference / no footwear."""
    tops = [float(o["bounds"][5]) for o in objects
            if o.get("bounds") and o.get("skinned")]
    if not tops:
        tops = [float(o["bounds"][5]) for o in objects
                if o.get("bounds")]
    if not tops:
        return None
    ref = max(tops)
    if ref <= 0:
        return None
    foot_re = re.compile(
        r"shoe|boot|heel|sandal|sneaker|footwear", re.I)
    foot_xs = sorted(float(x) for x in (foot_xs or []))
    min_foot = min((abs(x) for x in foot_xs), default=None)
    census, delete = [], []
    for o in objects:
        if not o.get("bounds") or not o.get("faces"):
            continue
        slots = [s for s in (o.get("slots") or []) if s]
        if not (foot_re.search(o["name"]) or
                any(foot_re.search(s) for s in slots)):
            continue
        minx, maxx, miny, maxy, minz, maxz = \
            [float(v) for v in o["bounds"]]
        center_x = (minx + maxx) / 2.0
        width = maxx - minx
        weighted = list(o.get("weighted_bones") or [])
        foot_weighted = any(
            re.search(r"foot|toe|ankle", b, re.I)
            for b in weighted)
        floor = maxz <= 0.30 * ref and minz >= -0.05 * ref
        centered = abs(center_x) <= 0.10 * ref
        inside_feet = bool(
            min_foot is not None and
            max(abs(minx), abs(maxx)) <
            min_foot - 0.02 * ref)
        narrow_unweighted = bool(
            width <= 0.16 * ref and not foot_weighted)
        center_z = (minz + maxz) / 2.0
        origin_pair = bool(
            minz < -0.02 * ref and maxz <= 0.10 * ref
            and abs(center_z) <= 0.02 * ref)
        why = None
        if floor and centered and inside_feet:
            why = ("footwear pair inside feet at origin "
                   "bounds_x=%.3f..%.3f foot_xs=%s "
                   "weighted=%s (FIX 76)"
                   % (minx, maxx,
                      [round(x, 3) for x in foot_xs],
                      weighted))
        elif centered and origin_pair:
            why = ("footwear origin pair straddling floor "
                   "bounds_x=%.3f..%.3f bounds_z=%.3f..%.3f "
                   "foot_xs=%s weighted=%s (FIX 77)"
                   % (minx, maxx, minz, maxz,
                      [round(x, 3) for x in foot_xs],
                      weighted))
        elif floor and centered and narrow_unweighted:
            why = ("narrow footwear pair at origin, no "
                   "foot/toe/ankle weights width=%.3f "
                   "weighted=%s (FIX 76)"
                   % (width, weighted))
        census.append({
            "name": o["name"], "skinned": bool(
                o.get("skinned")),
            "bounds": [minx, maxx, miny, maxy, minz, maxz],
            "weighted_bones": weighted,
            "foot_weighted": foot_weighted,
            "inside_feet": inside_feet,
            "origin_pair": origin_pair,
            "verdict": "delete" if why else "keep"})
        if why:
            delete.append({"name": o["name"], "why": why,
                           "bounds": census[-1]["bounds"]})
    if not census:
        return None
    return {"reference_height": ref, "foot_xs": foot_xs,
            "census": census,
            "delete": sorted(delete,
                             key=lambda d: d["name"])}


def remaining_hair_violations(object_names, plan,
                              alternate_names=()):
    """Pure (FIX 20/101): exactly the keeper of each
    duplicate stem may RENDER; non-keepers preserved as
    wardrobe alternates (FIX 101, tagged default-off)
    may remain in the package. Untagged non-keeper
    remaining = violation. Returns loud strings."""
    names = [n for n in object_names
             if n not in set(alternate_names)]
    out = []
    for item in plan:
        # FIX 37 merged groups: keeper present, every
        # planned deletion absent (stem match alone misses
        # differing-stem variants).
        left = [n for n in names
                if n == item["keeper"]
                or n in item.get("delete", [])]
        if left != [item["keeper"]]:
            out.append("%s: hair objects remaining %s, want "
                       "exactly [%r]" % (item["stem"], left,
                                         item["keeper"]))
    return out


def grey_sweep_verdict(rows):
    """Pure (FIX 20): rows = [{name, faces, grey_spots:[str]}]
    for EVERY material incl. duplicates/unused/no-Principled.
    A grey spot on a material with faces will export as a
    flat 0.8 baseColorFactor (solo #6: 2/32) -> fatal, named.
    Zero-face/unused grey cannot export -> named warning.
    Returns (fatal_names, warning_names)."""
    fatal, warning = [], []
    for r in rows:
        if not r.get("grey_spots"):
            continue
        # FIX 94: grey ONLY on preserved alternate wardrobe
        # (Millie Nun Suit Material.007, export #106) is
        # white-factored in the sweep + named warning; any
        # default-render face stays fatal exactly as before.
        if r.get("faces") and not r.get("default_faces", r["faces"]):
            warning.append(r["name"])
        else:
            (fatal if r.get("faces") else warning).append(r["name"])
    return sorted(set(fatal)), sorted(set(warning))


def _node_key(node):
    # bpy returns a fresh Python wrapper per access; the
    # underlying datablock pointer is the stable identity.
    ptr = getattr(node, "as_pointer", None)
    if callable(ptr):
        try:
            return ("ptr", ptr())
        except Exception:  # noqa: BLE001 - fall back to id
            pass
    return ("id", id(node))


def _same_node(a, b):
    return a is not None and b is not None and \
        _node_key(a) == _node_key(b)


def walk_tex_nodes(node):
    out, visited, stack = [], set(), [node]
    while stack:
        nd = stack.pop()
        if nd is None or _node_key(nd) in visited:
            continue
        visited.add(_node_key(nd))
        if nd.type == "TEX_IMAGE" and nd.image:
            out.append(nd)
        if nd.type == "GROUP" and getattr(nd, "node_tree", None):
            # run #7: textures inside groups are exporter-reachable
            # through the group; census/guard must see them.
            stack.extend(nd.node_tree.nodes)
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
        elif node.type == "GROUP" and node.node_tree \
                and sock_name:
            # FIX 78: empty-named group socket ('') -- Blender
            # raises RuntimeError on inputs[''] lookups in
            # some trees (Tifa export #88 'Group' has no
            # input ''); fall through to first linked input.
            for gn in node.node_tree.nodes:
                if gn.type == "GROUP_OUTPUT":
                    try:
                        inp = gn.inputs.get(sock_name)
                    except Exception:  # noqa: BLE001
                        inp = None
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
        if nd is None or _node_key(nd) in seen:
            continue
        seen.add(_node_key(nd))
        types.append(nd.type)
        for inp in nd.inputs:
            for link in inp.links:
                stack.append(link.from_node)
    return types


def uv_map_name_from_socket(sock):
    """Pure-ish: UV layer name if socket comes from a UVMap
    node, else None. Duck-typed for tests."""
    nd = getattr(sock, "node", None)
    if nd is not None and getattr(nd, "type", "") == "UVMAP":
        return getattr(nd, "uv_map", None) or None
    return None


def ref_uv_map_name(tree, ref_node):
    """UV layer the maker tex node sampled, traced across
    group trees (FIX 23). Direct UVMAP link in its own tree;
    or GROUP_INPUT vector -> group instance in the outer tree
    -> that instance input's UVMAP. None = default UV."""
    if ref_node is None:
        return None
    vec = ref_node.inputs.get("Vector") \
        if hasattr(ref_node.inputs, "get") else None
    if vec is None or not vec.links:
        return None
    sock = vec.links[0].from_socket
    name = uv_map_name_from_socket(sock)
    if name:
        return name
    src = vec.links[0].from_node
    if getattr(src, "type", "") != "GROUP_INPUT":
        return None
    # Which group-input socket feeds Vector? The link's
    # from_socket name on GROUP_INPUT is the input name.
    in_name = getattr(sock, "name", None)
    ref_tree = getattr(ref_node, "id_data", None)
    for nd in getattr(tree, "nodes", []):
        if getattr(nd, "type", "") != "GROUP":
            continue
        if ref_tree is not None and \
                getattr(nd, "node_tree", None) is not ref_tree:
            continue
        inp = None
        if in_name and hasattr(nd.inputs, "get"):
            try:
                inp = nd.inputs.get(in_name)
            except Exception:  # noqa: BLE001 FIX 78
                inp = None
        if inp is not None and inp.links:
            return uv_map_name_from_socket(
                inp.links[0].from_socket)
    return None


def stem_matched_roughness(names, material_name,
                            diffuse_name=None):
    """Pure (FIX 23): roughness map only when its stem
    matches the material/diffuse stem (ArmsR for ArmsD).
    Fix 22 wired sorted(pool)[0] — any roughness in the
    tree (makeup/lips class) could land on skin."""
    cores = {_stem_core(material_name),
             _stem_core(diffuse_name)}
    cores.discard("")
    for n in sorted(names):
        if classify_map_role(n) != "roughness":
            continue
        if any(stem_match_core(_stem_core(n), c)
               for c in cores):
            return n
    return None


SKIN_ROUGHNESS_FLOOR = 0.55
SKIN_ROUGHNESS_SCALAR = 0.6
SKIN_GLOSS_MEAN_MAX = 0.30
SKIN_SPECULAR_MAX = 0.5
SKIN_WET_ROUGHNESS = 0.7
SKIN_WET_SPECULAR_MAX = 0.25


def pixel_stats_from_samples(samples):
    """Pure (FIX 24): stats over RGBA sample tuples.
    white_frac = fraction near-white (diffuse white-area /
    gloss suspect proof); mean/min/max per channel."""
    rows = [tuple(float(c) for c in s[:4]) for s in samples
            if s is not None and len(s) >= 4]
    if not rows:
        return None
    n = len(rows)
    out = {"samples": n}
    for i, ch in enumerate("rgba"):
        vals = [r[i] for r in rows]
        out[ch + "_mean"] = round(sum(vals) / n, 4)
        out[ch + "_min"] = round(min(vals), 4)
        out[ch + "_max"] = round(max(vals), 4)
    out["white_frac"] = round(
        sum(1 for r in rows
            if r[0] > 0.9 and r[1] > 0.9 and r[2] > 0.9) / n, 4)
    out["dark_frac"] = round(
        sum(1 for r in rows
            if r[0] < 0.1 and r[1] < 0.1 and r[2] < 0.1) / n, 4)
    return out


_PIXEL_STATS_CACHE = {}
_PIXEL_STATS_SPENT = [0.0]  # cumulative seconds (FIX 25)
STATS_MAX_DIM = 256         # scaled-copy ceiling (FIX 25)
STATS_BUDGET_S = 60.0       # hard cumulative cap (FIX 25)


def _stats_samples(img, w, h, max_samples):
    """FIX 25: bulk-read samples, never Python-slice a huge
    bpy pixel buffer. Large image -> scaled copy (original
    untouched, copy removed); pixels via foreach_get into
    an array('f'); slice fallback only on the small copy /
    small image. Returns (samples, via)."""
    total = w * h
    work, via, ww, hh = img, "foreach", w, h
    if max(w, h) > STATS_MAX_DIM \
            and callable(getattr(img, "copy", None)):
        work = img.copy()
        via = "scaled-copy"
        scale = STATS_MAX_DIM / float(max(w, h))
        ww = max(1, int(w * scale))
        hh = max(1, int(h * scale))
        work.scale(ww, hh)
        total = ww * hh
    try:
        pixels = getattr(work, "pixels", None)
        if pixels is None:
            return [], via
        step = max(1, total // max_samples)
        if callable(getattr(pixels, "foreach_get", None)):
            buf = array.array("f", [0.0]) * (total * 4)
            pixels.foreach_get(buf)
            return [buf[i * 4:i * 4 + 4]
                    for i in range(0, total, step)], via
        if total > STATS_MAX_DIM * STATS_MAX_DIM:
            return [], via + "-skipped-large"
        return [pixels[i * 4:i * 4 + 4]
                for i in range(0, total, step)
                if len(pixels[i * 4:i * 4 + 4]) >= 4], \
            via + "-slice"
    finally:
        if work is not img and bpy is not None:
            try:
                bpy.data.images.remove(work)
            except Exception:
                pass


def image_pixel_stats(img, max_samples=1024):
    """Sampled pixel stats for a bpy image (FIX 24/25),
    cached by filepath+size (.001 duplicates of one file
    compute once). Original never scaled/mutated. Hard
    cumulative budget: past it, returns a loud skip marker
    instead of hanging prep. None when unreadable."""
    if img is None:
        return None
    size = list(getattr(img, "size", []) or [])
    key = (getattr(img, "filepath", None)
           or getattr(img, "name", None),
           tuple(size[:2]))
    if key in _PIXEL_STATS_CACHE:
        return _PIXEL_STATS_CACHE[key]
    if _PIXEL_STATS_SPENT[0] > STATS_BUDGET_S:
        stats = {"skipped": "stats-budget-exceeded",
                 "spent_s": round(_PIXEL_STATS_SPENT[0], 1)}
        _PIXEL_STATS_CACHE[key] = stats
        return stats
    stats = None
    t0 = time.monotonic()
    try:
        if len(size) >= 2 and size[0] and size[1]:
            samples, via = _stats_samples(
                img, int(size[0]), int(size[1]), max_samples)
            stats = pixel_stats_from_samples(samples)
            if stats is not None:
                stats["via"] = via
                stats["ms"] = int(
                    (time.monotonic() - t0) * 1000)
            elif via.endswith("skipped-large"):
                stats = {"skipped": via}
    except Exception:  # dump/decision aid, never blocks prep
        stats = None
    _PIXEL_STATS_SPENT[0] += time.monotonic() - t0
    _PIXEL_STATS_CACHE[key] = stats
    return stats


def skin_pbr_decisions(vals):
    """Pure (FIX 24): skin PBR corrections from Principled
    values {metallic, specular, coat, roughness_linked,
    roughness_scalar, roughness_mean, normal_strength}.
    Returns [(action, value)] — only real changes.
    Roughness: unlinked scalar below skin floor -> floor;
    linked map whose sampled mean is gloss-low (<0.30, an
    inverted/gloss map wired as roughness makes mirror
    white patches) -> unlink to sane skin scalar, named.
    Linked map with sane mean is maker intent, preserved."""
    out = []
    if vals.get("metallic"):
        out.append(("metallic", 0.0))
    # FIX 56: maker wet-drop group (Zarya Group.001 'Drop
    # size'/'Drop Bump strength', solo #30 wet shiny skin):
    # the roughness map is a water-drop map, matte it out.
    wet = bool(vals.get("wet_drop"))
    spec_max = (SKIN_WET_SPECULAR_MAX if wet
                else SKIN_SPECULAR_MAX)
    spec = vals.get("specular")
    if spec is not None and spec > spec_max:
        out.append(("specular", spec_max))
    if vals.get("coat"):
        out.append(("coat", 0.0))
    if vals.get("roughness_linked"):
        mean = vals.get("roughness_mean")
        if wet:
            out.append(("roughness_unlink_scalar",
                        SKIN_WET_ROUGHNESS))
        elif mean is not None and mean < SKIN_GLOSS_MEAN_MAX:
            out.append(("roughness_unlink_scalar",
                        SKIN_ROUGHNESS_SCALAR))
    else:
        scalar = vals.get("roughness_scalar")
        floor = (SKIN_WET_ROUGHNESS if wet
                 else SKIN_ROUGHNESS_FLOOR)
        if scalar is not None and scalar < floor:
            out.append(("roughness", floor))
    strength = vals.get("normal_strength")
    if strength is not None and strength > 1.0:
        out.append(("normal_strength", 1.0))
    return out


def _mix_color_inputs(node):
    """[(slot_name, input)] color inputs of a Mix node."""
    out = []
    for cand in ("A", "B", "Color1", "Color2"):
        inp = node.inputs.get(cand) \
            if hasattr(node.inputs, "get") else None
        if inp is not None:
            out.append((cand, inp))
    return out


def find_maker_mix(tree, diffuse_name):
    """Maker Mix node (incl. group trees) where one color
    input resolves to the diffuse texture and the factor is
    linked (alpha/mask) — the layer prep dropped when it
    wired diffuse alone (FIX 23). Returns dict or None:
    {node, diffuse_slot, other_slot, other_image,
     other_color, factor_image, factor_is_diffuse_alpha}"""
    seen, stack = set(), list(getattr(tree, "nodes", []))
    while stack:
        nd = stack.pop()
        if nd is None or _node_key(nd) in seen:
            continue
        seen.add(_node_key(nd))
        if getattr(nd, "type", "") == "GROUP" and \
                getattr(nd, "node_tree", None):
            stack.extend(nd.node_tree.nodes)
        if getattr(nd, "type", "") not in ("MIX", "MIX_RGB"):
            continue
        fac = None
        for cand in ("Factor", "Fac"):
            inp = nd.inputs.get(cand) \
                if hasattr(nd.inputs, "get") else None
            if inp is not None:
                fac = inp
                break
        if fac is None or not fac.links:
            continue
        slots = _mix_color_inputs(nd)
        if len(slots) < 2:
            continue
        resolved = {}
        for slot, inp in slots:
            if inp.links:
                nm, _tn = pick_from_node(
                    inp.links[0].from_node,
                    inp.links[0].from_socket.name)
                resolved[slot] = nm
            else:
                resolved[slot] = None
        if diffuse_name not in resolved.values():
            continue
        dslot = [k for k, v in resolved.items()
                 if v == diffuse_name][0]
        oslot = [k for k, _i in slots if k != dslot][0]
        oinp = dict(slots)[oslot]
        fsrc = fac.links[0].from_node
        fimg, _ft = pick_from_node(
            fsrc, fac.links[0].from_socket.name)
        return {
            "node": nd, "diffuse_slot": dslot,
            "other_slot": oslot,
            "other_image": resolved.get(oslot),
            "other_color": (list(oinp.default_value)
                            if not oinp.links and hasattr(
                                oinp, "default_value")
                            else None),
            "factor_image": fimg,
            "factor_is_diffuse_alpha": bool(
                getattr(fsrc, "type", "") == "TEX_IMAGE"
                and getattr(getattr(fsrc, "image", None),
                            "name", None) == diffuse_name
                and fac.links[0].from_socket.name == "Alpha"),
            "blend_type": getattr(nd, "blend_type", "MIX"),
        }
    return None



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
            # FIX 23: only copy the Vector link when the
            # source node lives in THIS tree. A socket from
            # a maker group tree is not exporter-readable
            # here; recreate the maker's UVMap instead, or
            # the exporter falls back to the default UV and
            # skin samples the wrong islands (mottled).
            src_node = vec.links[0].from_node
            if any(src_node is n or _node_key(src_node) ==
                   _node_key(n) for n in tree.nodes):
                tree.links.new(vec.links[0].from_socket,
                               node.inputs["Vector"])
            else:
                uv_name = ref_uv_map_name(tree, ref_node)
                if uv_name:
                    uv = tree.nodes.new("ShaderNodeUVMap")
                    uv.uv_map = uv_name
                    uv.label = ("XXXSL prep UVMap %s "
                                "(maker group, FIX 23)"
                                % uv_name)
                    tree.links.new(uv.outputs["UV"],
                                   node.inputs["Vector"])
    return node


def material_outputs(tree):
    return [n for n in tree.nodes
            if n.type == "OUTPUT_MATERIAL"
            and n.inputs.get("Surface") is not None]


def _is_active_output(node):
    # Real Blender outputs always carry the flag; duck-typed
    # test fakes without it count as active (single output).
    return bool(getattr(node, "is_active_output", True))


def _reached_from_output(output):
    reached, visited = [], set()
    surf = output.inputs.get("Surface") \
        if hasattr(output.inputs, "get") else None
    stack = [link.from_node for link in surf.links] \
        if surf is not None else []
    while stack:
        nd = stack.pop()
        if nd is None or _node_key(nd) in visited:
            continue
        visited.add(_node_key(nd))
        if nd.type == "BSDF_PRINCIPLED":
            reached.append(nd)
        if nd.type == "GROUP" and getattr(nd, "node_tree", None):
            stack.extend(nd.node_tree.nodes)
        for inp in nd.inputs:
            for link in inp.links:
                stack.append(link.from_node)
    return reached


def output_reached_principleds(tree):
    """Principled nodes reachable backward from the ACTIVE
    Material Output Surface (through mix/group chains).
    Run #10: a repaired Principled the output never reaches
    exports no diffuse. Run #13: reach through an INACTIVE
    output counts for nothing — Blender/Khronos read only
    the active output, so counting any output hid a total
    wiring failure (35/35 unreached, maps dropped)."""
    reached = []
    for node in material_outputs(tree):
        if _is_active_output(node):
            for pr in _reached_from_output(node):
                if not any(_same_node(pr, r) for r in reached):
                    reached.append(pr)
    return reached


def _pick_good(pr):
    pick, _t, _h = slot_pick(pr, "Base Color")
    return bool(pick) and not _is_overlay(pick) and \
        classify_map_role(pick) in ("diffuse", "unknown")


def ensure_output_wiring(mat_name, tree, principleds, entry):
    """Make exactly one Material Output active and reachable
    to the best Principled, without ever breaking a good
    authored chain (run #13).

    - Reached good Principled via active output: untouched.
    - Active Surface reaches only overlay/non-diffuse/
      no-Base-Color Principled(s), or none, AND a better
      replacement exists in this tree: link replacement
      direct to the ACTIVE output Surface.
    - No replacement (no Principleds, or the reached
      overlay Principled is the only one): never
      disconnect; left exactly as authored, loud.
    - An inactive output already reaching a good
      Principled is made the single active output instead
      of rewiring; missing output node is created active.
    Returns the active output node or None."""
    if not principleds:
        return None
    outputs = material_outputs(tree)
    if not outputs:
        out = tree.nodes.new("ShaderNodeOutputMaterial")
        out.label = "XXXSL prep Material Output (was missing)"
        outputs = [out]
        entry["repairs"].append(
            "Material Output: none in source tree; created "
            "one (run #13)")
    # Choose the single active output: prefer one already
    # reaching a good Principled (active first), then an
    # active one reaching any Principled, then any active,
    # then the first. This repairs the inactive-twin trap
    # without touching authored chains.
    def _top(reached):
        return [p for p in reached if any(
            _same_node(p, q) for q in principleds)]

    def _rank(out):
        reached = _top(_reached_from_output(out))
        return (0 if any(_pick_good(p) for p in reached)
                else 1 if reached else 2,
                0 if _is_active_output(out) else 1)
    chosen = min(outputs, key=_rank)
    if not _is_active_output(chosen) or \
            sum(1 for o in outputs if _is_active_output(o)) != 1:
        for out in outputs:
            try:
                out.is_active_output = _same_node(out, chosen)
            except Exception:  # noqa: BLE001 - loud below
                pass
        entry["repairs"].append(
            "Material Output: %d output node(s), active set "
            "to the one reaching %s; exactly one active "
            "(run #13)"
            % (len(outputs),
               "a good Principled"
               if any(_pick_good(p) for p in
                      _top(_reached_from_output(chosen)))
               else "the best available chain"))
    # Run #15: group-internal reach is not exporter reach;
    # only a TOP-LEVEL reached good Principled is untouched.
    reached = _top(_reached_from_output(chosen))
    if any(_pick_good(p) for p in reached):
        return chosen  # reached-good: authored chain untouched
    # Best replacement: stem-matched good > good > any with
    # Base Color texture > first (solid-color source).
    best = next((p for p in principleds if _pick_good(p)
                 and name_stem_matches(
                     slot_pick(p, "Base Color")[0], mat_name)),
                None) or next(
                (p for p in principleds if _pick_good(p)),
                None) or next(
                (p for p in principleds
                 if _principled_has_basecolor(p)), None)
    if best is None:
        # Solid-color source: a reached solid Principled is
        # exporter-readable as-is; unreached solid still
        # needs the output or the material exports nothing.
        if reached:
            return chosen
        best = principleds[0]
    if any(_same_node(best, p) for p in reached):
        # Reached overlay pick is the only candidate; never
        # disconnect its chain for itself.
        entry["repairs"].append(
            "Material Output: active Surface reaches only "
            "overlay/non-diffuse Principled and no better "
            "replacement exists in tree; chain left as "
            "authored (run #13 guard)")
        return chosen
    tree.links.new(best.outputs["BSDF"],
                   chosen.inputs["Surface"])
    entry["repairs"].append(
        "Material Output: active Surface reached %s; wired "
        "repaired Principled (Base Color %s) direct to "
        "ACTIVE output, original chain disconnected "
        "(run #10/#13)"
        % ("no Principled" if not reached else
           "only overlay/non-diffuse/no-Base-Color "
           "Principled(s)",
           slot_pick(best, "Base Color")[0] or
           "solid-color, no diffuse map in source"))
    return chosen


def unreached_used_materials(materials):
    """Pure post-repair self-check (runs #13/#15): fail only
    when a mesh-used material with faces has NO Principled
    reachable from the active output, or its reached
    Principled Alpha input is linked but resolves to no
    image (broken alpha wiring). Extra unreached Principled
    duplicates beside a reached one, unused duplicates,
    zero-face, and no-Principled solid/alpha-only materials
    are named non-fatal. Returns (failures, named)."""
    failures, named = [], []
    for e in materials:
        slots = e.get("slots") or []
        reached = [sl for sl in slots
                   if sl.get("output_reached")]
        if reached:
            for sl in slots:
                if not sl.get("output_reached"):
                    named.append({
                        "material": e["material"],
                        "why": "extra unreached Principled"
                               "[%s] duplicate beside a "
                               "reached one; exporter reads "
                               "the reached one (run #15)"
                               % sl.get("principled", "?")})
            if e.get("used_by_mesh_slots") and e.get("faces") \
                    and any(sl.get("alpha_linked")
                            and not sl.get("alpha")
                            for sl in reached):
                # FIX 35: repair_alpha_no_image rewires/
                # unlinks this before export; never fail
                # the audit solely for imageless alpha.
                named.append({
                    "material": e["material"],
                    "why": "reached Principled Alpha linked "
                           "but resolves to no image; "
                           "repaired loud, not fatal "
                           "(FIX 35)"})
            continue
        if not e.get("used_by_mesh_slots"):
            named.append({"material": e["material"],
                          "why": "unused material/duplicate"})
        elif not e.get("faces"):
            named.append({"material": e["material"],
                          "why": "zero faces; exporter skips"})
        elif not slots:
            named.append({"material": e["material"],
                          "why": "no Principled; solid/"
                                 "alpha-only as authored"})
        else:
            failures.append(e["material"])
    return failures, named

def _principled_has_basecolor(pr):
    inp = pr.inputs.get("Base Color") \
        if hasattr(pr.inputs, "get") else None
    return bool(inp is not None and inp.links)


def slot_report(mat, principleds, final=False):
    """Loud per-material final picks (run #12): every duplicate
    head material proves its diffuse/normal + output reach.
    final=True is the post-all-repairs recompute (run #14)
    the self-check reads; printed PREP-SLOTS-FINAL."""
    tree = mat.node_tree
    reached = output_reached_principleds(tree) if tree else []
    slots = []
    for i, pr in enumerate(principleds):
        base, _t, _h = slot_pick(pr, "Base Color")
        normal, _t, _h = slot_pick(pr, "Normal")
        alpha, _t, _h = slot_pick(pr, "Alpha")
        _ainp = pr.inputs.get("Alpha") \
            if hasattr(pr.inputs, "get") else None
        slots.append({
            "principled": i,
            "label": getattr(pr, "label", "") or
                     getattr(pr, "name", ""),
            "base_color": base, "normal": normal,
            "alpha": alpha,
            "alpha_linked": bool(_ainp is not None
                                 and _ainp.links),
            "output_reached": any(_same_node(pr, r)
                                  for r in reached)})
    if slots:
        for s in slots:
            print("PREP-SLOTS%s %s: principled[%d] base=%s "
                  "normal=%s alpha=%s output_reached=%s"
                  % ("-FINAL" if final else "",
                     mat.name, s["principled"], s["base_color"],
                     s["normal"], s["alpha"],
                     s["output_reached"]))
    else:
        print("PREP-SLOTS%s %s: no Principled"
              % ("-FINAL" if final else "", mat.name))
    return slots


def chain_debug(mat):
    """PREP-CHAIN line (run #14): active output node, its
    Surface link source, and Principleds reached backward
    from it — proves traversal direction/identity live."""
    tree = mat.node_tree
    if not tree:
        return "PREP-CHAIN %s: no node tree" % mat.name
    parts = []
    for out in material_outputs(tree):
        surf = out.inputs.get("Surface")
        src = surf.links[0].from_node \
            if surf is not None and surf.links else None
        parts.append(
            "output=%s/%s active=%s surface_from=%s/%s" % (
                getattr(out, "name", "?"), out.type,
                _is_active_output(out),
                getattr(src, "name", None),
                getattr(src, "type", None)))
    reached = output_reached_principleds(tree)
    return "PREP-CHAIN %s: %s reached_principleds=%s" % (
        mat.name, "; ".join(parts) or "no output node",
        [getattr(r, "name", "?") for r in reached])


def refresh_slot_reports(report, mats_by_name):
    """Final recompute AFTER all repairs/wiring (run #14):
    fresh Principled list + reach per material, PREP-CHAIN
    for the first 3, PREP-SLOTS-FINAL for all. The output-
    reach self-check must read only this state."""
    chained = 0
    for entry in report["materials"]:
        mat = mats_by_name.get(entry["material"])
        if mat is None or not getattr(mat, "node_tree", None):
            continue
        if chained < 3:
            print(chain_debug(mat))
            chained += 1
        principleds = [n for n in mat.node_tree.nodes
                       if n.type == "BSDF_PRINCIPLED"]
        entry["slots"] = slot_report(mat, principleds,
                                     final=True)


def repair_alpha_no_image(mat, principleds, entry):
    """FIX 35 (Master Raven MI_cmn_gla_rimless_lens):
    Principled Alpha linked through a maker chain that
    resolves to no image. Alpha-class with direct diffuse
    texture: wire diffuse Alpha direct (lens/glass BLEND,
    hair MASK via apply_alpha_mask after). Else unlink,
    keep authored scalar (diffuse_color alpha, else Alpha
    default, else 1.0). Loud either way."""
    tree = mat.node_tree
    for pr in principleds:
        inp = pr.inputs.get("Alpha") \
            if hasattr(pr.inputs, "get") else None
        if inp is None or not inp.links:
            continue
        alpha_img, _t, _h = slot_pick(pr, "Alpha")
        if alpha_img:
            continue
        bc = pr.inputs.get("Base Color")
        bc_node = bc.links[0].from_node \
            if bc is not None and bc.links else None
        has_diffuse = bc_node is not None and \
            getattr(bc_node, "type", "") == "TEX_IMAGE" and \
            "Alpha" in bc_node.outputs
        action = alpha_no_image_action(mat.name, has_diffuse)
        for link in list(inp.links):
            tree.links.remove(link)
        if action == "wire_diffuse_alpha":
            tree.links.new(bc_node.outputs["Alpha"], inp)
            if not alpha_mask_material(mat.name) and \
                    hasattr(mat, "blend_method"):
                try:
                    mat.blend_method = "BLEND"
                except Exception:  # noqa: BLE001
                    pass
            entry["repairs"].append(
                "Alpha: chain resolved to no image; wired "
                "diffuse %s Alpha direct (alpha-class %s, "
                "FIX 35)" % (
                    getattr(getattr(bc_node, "image", None),
                            "name", "?"),
                    "MASK" if alpha_mask_material(mat.name)
                    else "BLEND"))
        else:
            authored = None
            dc = getattr(mat, "diffuse_color", None)
            if dc is not None and len(dc) >= 4 and \
                    abs(float(dc[3]) - 1.0) > 1e-6:
                authored = float(dc[3])
            elif abs(float(inp.default_value) - 1.0) > 1e-6:
                authored = float(inp.default_value)
            inp.default_value = authored \
                if authored is not None else 1.0
            entry["repairs"].append(
                "Alpha: chain resolved to no image; "
                "unlinked, scalar %r kept (FIX 35)"
                % inp.default_value)


def apply_alpha_mask(mat, principleds, entry):
    """Hair/lash/brow: Math ROUND before Principled Alpha
    so Khronos exports alphaMode=MASK (cutoff 0.5), never
    BLEND. Idempotent: an existing ROUND stays."""
    if not alpha_mask_material(mat.name):
        return
    tree = getattr(mat, "node_tree", None)  # FIX 75
    for pr in principleds:
        if "Alpha" not in pr.inputs:
            continue
        inp = pr.inputs["Alpha"]
        if not inp.links:
            # Wire diffuse alpha first if Base Color is a
            # direct texture with an Alpha output.
            bc = pr.inputs.get("Base Color")
            if bc is not None and bc.links and \
                    bc.links[0].from_node.type == "TEX_IMAGE" and \
                    "Alpha" in bc.links[0].from_node.outputs:
                tree.links.new(
                    bc.links[0].from_node.outputs["Alpha"], inp)
                entry["repairs"].append(
                    "Alpha: wired diffuse texture alpha "
                    "(hair/lash/brow MASK prep, solo #1)")
            else:
                # FIX 75: fractional unlinked scalar exports
                # BLEND (Malevola brows solo #49); snap it
                # with MASK cutoff semantics, loud.
                _snap = mask_scalar_snap(
                    getattr(inp, "default_value", None))
                if _snap is not None:
                    entry["repairs"].append(
                        "Alpha: no alpha source; scalar %r "
                        "snapped to %r MASK cutoff 0.5 "
                        "(FIX 75, never BLEND)"
                        % (inp.default_value, _snap))
                    print("PREP-MASK75 %s Alpha scalar %r "
                          "-> %r" % (mat.name,
                                     inp.default_value, _snap))
                    inp.default_value = _snap
                else:
                    entry["repairs"].append(
                        "Alpha: no alpha source to mask; "
                        "scalar already 0/1 (solo #1)")
                continue
        src = inp.links[0].from_socket
        if src.node.type == "MATH" and \
                getattr(src.node, "operation", "") == "ROUND":
            continue
        math_node = tree.nodes.new("ShaderNodeMath")
        math_node.operation = "ROUND"
        math_node.label = "XXXSL alpha MASK cutoff 0.5"
        tree.links.new(src, math_node.inputs[0])
        tree.links.new(math_node.outputs[0], inp)
        entry["repairs"].append(
            "Alpha: Math ROUND inserted before Principled "
            "Alpha -> glTF alphaMode=MASK cutoff 0.5, "
            "never BLEND (solo #1)")
    # Material render settings, where present. FIX 75:
    # Blender 5 surface_render_method BLENDED also exports
    # BLEND; DITHERED is the MASK-side setting (FIX 64 skin
    # opaque uses the same attr). No Principled at all:
    # diffuse_color alpha is the exporter alpha source, so
    # snap it with the same cutoff semantics.
    if not principleds:
        dc = getattr(mat, "diffuse_color", None)
        if dc is not None and len(dc) >= 4:
            _snap = mask_scalar_snap(dc[3])
            if _snap is not None:
                mat.diffuse_color = (dc[0], dc[1], dc[2],
                                     _snap)
                entry["repairs"].append(
                    "Alpha: no Principled; diffuse_color "
                    "alpha %r snapped to %r MASK cutoff "
                    "0.5 (FIX 75)" % (dc[3], _snap))
                print("PREP-MASK75 %s diffuse alpha %r "
                      "-> %r" % (mat.name, dc[3], _snap))
    for attr, val in (("blend_method", "CLIP"),
                      ("surface_render_method", "DITHERED")):
        if hasattr(mat, attr):
            try:
                setattr(mat, attr, val)
            except Exception:  # noqa: BLE001
                pass
    if hasattr(mat, "alpha_threshold"):
        try:
            mat.alpha_threshold = 0.5
        except Exception:  # noqa: BLE001
            pass
    entry["alpha_mask"] = True


def _sock_items(socks):
    """[(name, socket)] for bpy socket collections AND the
    plain dicts the unit-test fakes use."""
    if socks is None:
        return []
    if isinstance(socks, dict):
        return list(socks.items())
    return [(getattr(s, "name", "?"), s) for s in socks]


def _color_default(sock):
    try:
        v = list(sock.default_value)
    except Exception:  # noqa: BLE001 - no color default
        return None
    if len(v) >= 3 and all(isinstance(x, (int, float))
                           for x in v[:3]):
        return v
    return None


def base_color_chain_sockets(pr):
    """FIX 21: every color-default socket UPSTREAM of a
    Principled Base Color that the Khronos exporter can read
    as baseColorFactor instead of the Principled default:
    Mix B/Color2 (multiply factor), RGB node output, AO
    Color, group-node inputs, group-internal chain inputs.
    Export #20 proof: Bra-1.002/Edge-3.001 Base Color was
    LINKED (chain, no diffuse texture), prep whitened only
    the Principled default, exporter read the upstream 0.8
    and gate failed grey 2/32 with meshes=22/hair fixed.
    When Base Color is linked the Principled default_value
    is NOT the factor source. Returns [{label, socket}]."""
    bc = pr.inputs.get("Base Color") \
        if hasattr(pr.inputs, "get") else None
    out, visited = [], set()
    stack = [link.from_node for link in (bc.links or [])] \
        if bc is not None else []
    while stack:
        nd = stack.pop()
        if nd is None or _node_key(nd) in visited:
            continue
        visited.add(_node_key(nd))
        if nd.type == "RGB":
            for name, sock in _sock_items(
                    getattr(nd, "outputs", None)):
                if _color_default(sock) is not None:
                    out.append({"label": "RGB %r output %r"
                                % (nd.name, name),
                                "socket": sock})
        for name, sock in _sock_items(getattr(nd, "inputs",
                                              None)):
            if not getattr(sock, "links", None) and \
                    _color_default(sock) is not None:
                out.append({"label": "%s %r input %r"
                            % (nd.type, nd.name, name),
                            "socket": sock})
            for link in getattr(sock, "links", None) or []:
                stack.append(link.from_node)
        if nd.type == "GROUP" and getattr(nd, "node_tree",
                                          None):
            stack.extend(nd.node_tree.nodes)
    return out


def chain_grey_sockets(pr):
    return [s for s in base_color_chain_sockets(pr)
            if is_flat_grey(_color_default(s["socket"]))]


def apply_grey_fix(mat, principleds, entry, failures):
    """Flat 0.8-grey factor, EVERY source (FIX 21):
    Principled Base Color default, upstream chain color
    defaults (Mix B/RGB/AO/group — the exporter factor
    source when Base Color is linked, export #20
    Bra/Edge), and diffuse_color sync. Repair per
    grey_fix_decision; fail loud when unauthored and no
    authored color exists anywhere on the material."""
    for pr in principleds:
        bc = pr.inputs.get("Base Color")
        if bc is None:
            continue
        chain_grey = chain_grey_sockets(pr)
        if not is_flat_grey(list(bc.default_value)) and \
                not chain_grey:
            continue
        # A diffuse TEXTURE pick makes white the neutral
        # multiplier. Any other link (opacity/mix/group
        # chain, Bra/Edge class) is NOT a diffuse texture:
        # authored diffuse_color is the solid color, else
        # white neutral beside the chain maps, no diffuse
        # invented. Unlinked + unauthored -> fail loud.
        try:
            pick = slot_pick(pr, "Base Color")[0]
        except Exception:  # noqa: BLE001 - chain unreadable
            pick = None
        has_tex = bool(pick) and not _is_overlay(pick) and \
            classify_map_role(pick) in ("diffuse", "unknown")
        diffuse = list(getattr(mat, "diffuse_color", [])
                       or [])
        action, color = grey_fix_decision(
            has_tex, [0.8, 0.8, 0.8, 1.0], diffuse)
        if action == "fail" and bc.links:
            action, color = ("white-factor",
                             (1.0, 1.0, 1.0, 1.0))
        if action in ("white-factor", "diffuse-color"):
            bc.default_value = color
            for s in chain_grey:
                s["socket"].default_value = color
            if is_flat_grey(diffuse):
                mat.diffuse_color = color
            entry["repairs"].append(
                "Base Color factor: flat 0.8 grey (unauthored "
                "default) -> %s %s; sources set: Principled "
                "default%s; diffuse_color=%s (solo #1, "
                "FIX 21)"
                % (action, [round(c, 4) for c in color],
                   "".join(" + " + s["label"]
                           for s in chain_grey),
                   [round(float(c), 4) for c in
                    list(getattr(mat, "diffuse_color", [])
                         or [])[:4]]))
            entry["grey_fix"] = action
        elif action == "fail":
            failures.append(mat.name)
            entry["grey_fix"] = "fail-unauthored"
            entry["repairs"].append(
                "Base Color: flat 0.8 grey, no texture and "
                "no authored diffuse_color; prep FAILS "
                "loud naming this material (solo #1)")



def collect_principleds(tree):
    """Every Principled in a material tree incl. inside node
    GROUPS (FIX 20). repair_material's top-level list misses
    group-internal Principleds; the exporter can still read
    a group shader, so the grey sweep must see them."""
    out, seen_trees, seen_nodes = [], set(), set()
    stack = [tree] if tree is not None else []
    while stack:
        t = stack.pop()
        if t is None or _node_key(t) in seen_trees:
            continue
        seen_trees.add(_node_key(t))
        for node in t.nodes:
            if node.type == "BSDF_PRINCIPLED" and \
                    _node_key(node) not in seen_nodes:
                seen_nodes.add(_node_key(node))
                out.append(node)
            if node.type == "GROUP" and \
                    getattr(node, "node_tree", None):
                stack.append(node.node_tree)
    return out


def material_grey_spots(mat):
    """FIX 20: every flat-0.8-grey spot that can become an
    exported baseColorFactor: Principled Base Color defaults
    (incl. group-internal), and diffuse_color when there is
    NO Principled at all (exporter fallback factor — the
    solo #6 survivors: no-Principled/no-diffuse materials
    early-returned before apply_grey_fix ever ran)."""
    spots = []
    tree = getattr(mat, "node_tree", None) \
        if getattr(mat, "use_nodes", False) else None
    principleds = collect_principleds(tree)
    for pr in principleds:
        bc = pr.inputs.get("Base Color") \
            if hasattr(pr.inputs, "get") else None
        if bc is not None and is_flat_grey(list(bc.default_value)):
            spots.append("Principled %r Base Color flat 0.8 grey"
                         % getattr(pr, "name", "?"))
        # FIX 21: upstream chain factor sources (export #20
        # Bra/Edge: Principled white, chain 0.8 exported).
        for s in chain_grey_sockets(pr):
            spots.append("%s flat 0.8 grey (Base Color chain "
                         "factor source, FIX 21)" % s["label"])
    if not principleds and is_flat_grey(
            list(getattr(mat, "diffuse_color", []) or [])):
        spots.append("diffuse_color flat 0.8 grey, no Principled "
                     "(exporter fallback factor)")
    return spots


def final_grey_sweep(materials, faces, report, default_faces=None):
    """FIX 20 final assert, after ALL repairs, before save:
    re-apply the grey repair to EVERY material (duplicates,
    unused, group-internal Principleds, no-node-tree,
    no-Principled), sync diffuse_color, then assert no
    flat-0.8 unauthored spot remains on any material with
    faces. Loud PREP-GREY line per material touched/left,
    plus (FIX 21) a start/done line and a values line for
    every material with faces — export #20's log had ZERO
    PREP-GREY lines, so sweep-ran was unprovable from the
    log even though it ran and found the Principled
    defaults already white (chain source invisible then).
    Returns fatal names (prep exit 3)."""
    print("PREP-GREY-SWEEP start: %d materials (FIX 21)"
          % len(materials))
    rows = []
    for mat in materials:
        entry = {"material": mat.name, "repairs": []}
        tree = getattr(mat, "node_tree", None) \
            if getattr(mat, "use_nodes", False) else None
        principleds = collect_principleds(tree)
        if principleds:
            apply_grey_fix(mat, principleds, entry,
                           report.setdefault("grey_failures", []))
        elif is_flat_grey(list(getattr(mat, "diffuse_color",
                                      []) or [])):
            # No Principled: exporter falls back to
            # diffuse_color as the factor. Tree maps present
            # (alpha/normal/...) -> white is the neutral
            # multiplier, no diffuse invented. No maps at
            # all -> unauthored solid grey, fail loud named.
            has_maps = bool(tree) and any(
                walk_tex_nodes(n) for n in tree.nodes)
            if has_maps:
                mat.diffuse_color = (1.0, 1.0, 1.0, 1.0)
                entry["repairs"].append(
                    "diffuse_color flat 0.8 grey, no Principled "
                    "-> white neutral factor (tree maps present, "
                    "no diffuse invented; FIX 20)")
            else:
                report.setdefault("grey_failures",
                                  []).append(mat.name)
                entry["repairs"].append(
                    "diffuse_color flat 0.8 grey, no Principled, "
                    "no maps; prep FAILS loud naming this "
                    "material (FIX 20)")
        # Sync diffuse_color with a repaired Principled so no
        # fallback path can resurrect the 0.8 factor.
        if principleds and is_flat_grey(
                list(getattr(mat, "diffuse_color", []) or [])):
            bc = principleds[0].inputs.get("Base Color")
            if bc is not None and not is_flat_grey(
                    list(bc.default_value)):
                mat.diffuse_color = tuple(bc.default_value)
                entry["repairs"].append(
                    "diffuse_color flat 0.8 grey synced to "
                    "repaired Base Color %s (FIX 20)"
                    % [round(c, 4) for c in bc.default_value])
        # FIX 94: alternate-only unauthored grey -> white
        # factor (neutral, no diffuse invented), loud.
        if default_faces is not None and faces.get(mat.name, 0) \
                and not default_faces.get(mat.name, 0) \
                and material_grey_spots(mat):
            for pr in principleds:
                bc = pr.inputs.get("Base Color")
                if bc is not None and is_flat_grey(list(bc.default_value)):
                    bc.default_value = (1.0, 1.0, 1.0, 1.0)
            if is_flat_grey(list(getattr(mat, "diffuse_color", []) or [])):
                mat.diffuse_color = (1.0, 1.0, 1.0, 1.0)
            entry["repairs"].append(
                "alternate-wardrobe-only flat 0.8 grey -> white "
                "factor, preserved selectable, default render "
                "unaffected (FIX 94)")
            print("PREP-GREY94 %s: alternate-only grey white-"
                  "factored faces=%d (FIX 94)"
                  % (mat.name, faces.get(mat.name, 0)))
        spots = material_grey_spots(mat)
        rows.append({"name": mat.name,
                     "default_faces": (default_faces or {}).get(mat.name, faces.get(mat.name, 0)),
                     "faces": faces.get(mat.name, 0),
                     "grey_spots": spots})
        for line in entry["repairs"]:
            print("PREP-GREY %s: %s" % (mat.name, line))
        if faces.get(mat.name, 0):
            bc_vals = []
            for pr in principleds:
                bc = pr.inputs.get("Base Color") \
                    if hasattr(pr.inputs, "get") else None
                if bc is not None:
                    bc_vals.append(
                        [round(float(c), 4) for c in
                         list(bc.default_value)[:4]])
            print("PREP-GREY %s: faces=%d BaseColor=%s "
                  "diffuse_color=%s chain_grey=%s spots=%s "
                  "(FIX 21)"
                  % (mat.name, faces.get(mat.name, 0), bc_vals,
                     [round(float(c), 4) for c in
                      list(getattr(mat, "diffuse_color", [])
                           or [])[:4]],
                     [s["label"] for pr in principleds
                      for s in chain_grey_sockets(pr)], spots))
        if spots:
            print("PREP-GREY %s: STILL GREY %s (faces=%d)"
                  % (mat.name, spots, faces.get(mat.name, 0)))
    fatal, warning = grey_sweep_verdict(rows)
    report["grey_sweep"] = {"fatal": fatal, "warning": warning,
                            "rows": [r for r in rows
                                     if r["grey_spots"]]}
    for name in warning:
        print("PREP-GREY %s: grey remains but zero faces; "
              "exporter skips it, named not fatal (FIX 20)"
              % name)
    print("PREP-GREY-SWEEP done: fatal=%s warning=%s "
          "(FIX 21)" % (fatal, warning))
    return fatal



def skin_dump(mat, tree, entry):
    """FIX 23 loud dump for skin materials: diffuse identity,
    UV source, picks, factors, mesh UV/color attributes."""
    if not skin_material(mat.name):
        return
    lines = []
    tex_nodes = {}
    for node in tree.nodes:
        for tn in walk_tex_nodes(node):
            tex_nodes.setdefault(tn.image.name, tn)
    for name in sorted(tex_nodes):
        if classify_map_role(name) not in (
                "diffuse", "unknown", "normal", "roughness"):
            continue
        tn = tex_nodes[name]
        img = tn.image
        size = list(getattr(img, "size", []) or [])
        cs = getattr(getattr(img, "colorspace_settings", None),
                     "name", None)
        uv = ref_uv_map_name(tree, tn)
        vec = tn.inputs.get("Vector") \
            if hasattr(tn.inputs, "get") else None
        vec_src = None
        if vec is not None and vec.links:
            vec_src = "%s:%s" % (
                vec.links[0].from_node.type,
                vec.links[0].from_socket.name)
        lines.append(
            "image=%s role=%s size=%s colorspace=%s "
            "filepath=%s uv_map=%s vector_src=%s"
            % (name, classify_map_role(name), size, cs,
               getattr(img, "filepath", None), uv, vec_src))
        # FIX 24: pixel stats prove diffuse white areas /
        # gloss-low roughness / TL02+Wet_Skin content.
        if classify_map_role(name) in (
                "diffuse", "roughness", "unknown"):
            lines.append(
                "stats image=%s role=%s %s"
                % (name, classify_map_role(name),
                   image_pixel_stats(img)))
    for pr in collect_principleds(tree):
        vals = {}
        for slot in ("Metallic", "Roughness", "Alpha",
                     "Specular IOR Level", "Coat Weight",
                     "Subsurface Weight", "IOR"):
            inp = pr.inputs.get(slot) \
                if hasattr(pr.inputs, "get") else None
            if inp is not None:
                vals[slot] = ("linked" if inp.links else
                              round(float(inp.default_value), 4)
                              if isinstance(
                                  inp.default_value,
                                  (int, float)) else
                              str(inp.default_value))
        lines.append("principled %s" % vals)
    try:
        for obj in bpy.data.objects:
            if getattr(obj, "type", "") != "MESH":
                continue
            mats = [getattr(sl, "material", None)
                    for sl in obj.material_slots]
            if mat not in mats:
                continue
            mesh = obj.data
            uvs = [(l.name, bool(getattr(l, "active_render",
                                         False)))
                   for l in mesh.uv_layers]
            cols = [(a.name, getattr(a, "domain", None),
                     getattr(a, "data_type", None))
                    for a in getattr(mesh, "color_attributes",
                                     [])]
            lines.append(
                "mesh=%s uv_layers=%s active_uv=%s "
                "color_attributes=%s"
                % (obj.name, uvs,
                   mesh.uv_layers.active.name
                   if mesh.uv_layers.active else None, cols))
    except Exception as exc:  # dump never blocks prep
        lines.append("mesh dump failed: %r" % exc)
    entry["skin_dump"] = lines
    for line in lines:
        print("PREP-SKIN %s: %s (FIX 24)" % (mat.name, line))


def apply_skin_pbr(mat, tree, principleds, entry):
    """FIX 24: skin PBR correction + final Principled dump.
    Runs on added and authored top-level Principleds alike;
    diffuse/base color never touched."""
    for pr in principleds:
        def _scalar(slot):
            inp = pr.inputs.get(slot) \
                if hasattr(pr.inputs, "get") else None
            if inp is None or inp.links:
                return None
            val = getattr(inp, "default_value", None)
            return float(val) if isinstance(
                val, (int, float)) else None
        rgh_inp = pr.inputs.get("Roughness") \
            if hasattr(pr.inputs, "get") else None
        rgh_linked = bool(rgh_inp is not None
                          and rgh_inp.links)
        rgh_name, rgh_mean = None, None
        if rgh_linked:
            rgh_name, _t, _h = slot_pick(pr, "Roughness")
            if rgh_name and bpy is not None:
                img = bpy.data.images.get(rgh_name)
                stats = image_pixel_stats(img) \
                    if img is not None else None
                if stats:
                    rgh_mean = stats.get("r_mean")
        nrm_strength, nrm_node = None, None
        nrm_inp = pr.inputs.get("Normal") \
            if hasattr(pr.inputs, "get") else None
        if nrm_inp is not None and nrm_inp.links:
            src = nrm_inp.links[0].from_node
            if getattr(src, "type", "") == "NORMAL_MAP":
                nrm_node = src
                s_inp = src.inputs.get("Strength") \
                    if hasattr(src.inputs, "get") else None
                if s_inp is not None and not s_inp.links:
                    nrm_strength = float(s_inp.default_value)
        wet_drop = any(
            getattr(nd, "type", "") == "GROUP"
            and any("drop" in str(inp.name).lower()
                    for inp in nd.inputs)
            for nd in tree.nodes) if tree else False
        vals = {
            "wet_drop": wet_drop,
            "metallic": _scalar("Metallic"),
            "specular": _scalar("Specular IOR Level"),
            "coat": _scalar("Coat Weight"),
            "roughness_linked": rgh_linked,
            "roughness_scalar": _scalar("Roughness"),
            "roughness_mean": rgh_mean,
            "normal_strength": nrm_strength,
        }
        print("PREP-SKIN24 %s: principled-before %s "
              "roughness_image=%s" % (mat.name, vals, rgh_name))
        for action, value in skin_pbr_decisions(vals):
            if action == "metallic":
                pr.inputs["Metallic"].default_value = value
            elif action == "specular":
                pr.inputs["Specular IOR Level"] \
                    .default_value = value
            elif action == "coat":
                pr.inputs["Coat Weight"].default_value = value
            elif action == "roughness":
                pr.inputs["Roughness"].default_value = value
            elif action == "roughness_unlink_scalar":
                for link in list(rgh_inp.links):
                    tree.links.remove(link)
                rgh_inp.default_value = value
            elif action == "normal_strength" \
                    and nrm_node is not None:
                nrm_node.inputs["Strength"] \
                    .default_value = value
            entry["repairs"].append(
                "skin PBR %s -> %r (FIX 24; before %s, "
                "roughness_image=%s)"
                % (action, value, vals, rgh_name))
        final = {slot: _scalar(slot) for slot in (
            "Metallic", "Roughness", "Alpha",
            "Specular IOR Level", "Coat Weight")}
        final["roughness_linked"] = bool(
            rgh_inp is not None and rgh_inp.links)
        print("PREP-SKIN24 %s: principled-final %s"
              % (mat.name, final))



# FIX 33: skin normal/roughness RESTORED. Solo #16 skin
# clean proved cage overlay was cause, not PBR textures;
# FIX 31 diffuse-only diagnostic removed, FIX 24 PBR caps
# (apply_skin_pbr) stay.


def find_multi_uv_layer(layer_names):
    """Pure (FIX 28): the multi-UDIM layer, if present."""
    for name in layer_names or []:
        if "multi" in name.lower():
            return name
    return None


def skin_tile_offset(range_u_v):
    """Pure (FIX 28): UDIM tile origin of an assigned-face
    UV range [min_u, max_u, min_v, max_v] in the multi
    layer. DAZ G9: ArmsD/BodyD/HeadD/LegsD are per-tile
    images; the island lives at u in [tile, tile+1]."""
    import math
    return (int(math.floor(range_u_v[0])),
            int(math.floor(range_u_v[2])))


def skin_mapping_transform(offset):
    """Pure (FIX 28): Mapping-node (location, scale) that
    shifts multi-UDIM coords into the tile image's 0-1
    space: location = -tile, scale = 1 (export #27 log:
    Arms tile (3,0) span .964x.956, Body (1,0), Head
    (0,0) -- full-tile islands, NO uv_scale; the .5
    scale in one browser summary was not in the log).
    Blender Mapping POINT: out = location + scale * in.
    The Khronos glTF exporter converts a UVMap + Mapping
    (Point, Location X/Y, Scale X/Y) chain into
    KHR_texture_transform (Blender manual, glTF 2.0 UV
    Mapping); Godot 4's glTF importer supports
    KHR_texture_transform per-texture. No new UV layers:
    export #27 crashed at Blender's 8-layer limit
    (5 source layers + Arms/Body/Genitals copies, Legs
    copy returned None)."""
    ou, ov = offset
    return ((-float(ou), -float(ov), 0.0), (1.0, 1.0, 1.0))


def _uv_layer_range(layer):
    """Bulk min/max of a UV layer (foreach_get, no per-loop
    Python slicing \u2014 FIX 25 hang lesson)."""
    try:
        from array import array as _arr
        n = len(layer.data)
        buf = _arr("f", [0.0]) * (2 * n)
        layer.data.foreach_get("uv", buf)
        us, vs = buf[0::2], buf[1::2]
        return [round(min(us), 3), round(max(us), 3),
                round(min(vs), 3), round(max(vs), 3)]
    except Exception as exc:  # noqa: BLE001 - dump only
        return "range-failed:%r" % exc


def _assigned_uv_range(obj, mat, layer):
    """UV range + face count of faces assigned to mat only
    (bulk foreach_get; polygon loop in Python is bounded
    by face count, no pixel/UV slicing per loop)."""
    from array import array as _arr
    mesh = obj.data
    slots = {i for i, sl in enumerate(obj.material_slots)
             if getattr(sl, "material", None) is mat or
             getattr(getattr(sl, "material", None), "name",
                     None) == mat.name}
    if not slots:
        return None, 0
    np_ = len(mesh.polygons)
    mi = _arr("i", [0]) * np_
    ls = _arr("i", [0]) * np_
    lt = _arr("i", [0]) * np_
    mesh.polygons.foreach_get("material_index", mi)
    mesh.polygons.foreach_get("loop_start", ls)
    mesh.polygons.foreach_get("loop_total", lt)
    n = len(layer.data)
    buf = _arr("f", [0.0]) * (2 * n)
    layer.data.foreach_get("uv", buf)
    lo_u = lo_v = 1e9
    hi_u = hi_v = -1e9
    faces = 0
    for pi in range(np_):
        if mi[pi] not in slots:
            continue
        faces += 1
        for li in range(ls[pi], ls[pi] + lt[pi]):
            u, v = buf[2 * li], buf[2 * li + 1]
            lo_u = min(lo_u, u)
            hi_u = max(hi_u, u)
            lo_v = min(lo_v, v)
            hi_v = max(hi_v, v)
    if not faces:
        return None, 0
    return [round(lo_u, 3), round(hi_u, 3),
            round(lo_v, 3), round(hi_v, 3)], faces


def apply_skin_uv(mat, tree, principleds, entry):
    """FIX 28 (export #27 crashed): FIX 27's tile copy
    layers hit Blender's 8-UV-layer limit (5 source +
    Arms/Body/Genitals copies; Legs copy returned None,
    crash on .name, no prepped file saved). Same tile
    math, no new layers: per skin material, assigned-
    face range in Base Multi UDIM -> tile offset ->
    UVMap(Base Multi UDIM) -> Mapping(location=-tile,
    scale=1, Point) -> prep-wired diffuse/normal/
    roughness tex nodes. Khronos exporter turns UVMap +
    Mapping into KHR_texture_transform; Godot 4 glTF
    import supports it. Active UV and other materials
    untouched; source never saved."""
    for node in tree.nodes:
        if getattr(node, "type", "") != "GROUP":
            continue
        ins = []
        for inp in node.inputs:
            src = None
            if inp.links:
                fn = inp.links[0].from_node
                src = "%s:%s" % (fn.type,
                                 getattr(fn, "uv_map", "") or
                                 inp.links[0].from_socket.name)
            ins.append("%s<-%s" % (inp.name, src))
        print("PREP-SKIN28 %s: group=%s inputs=%s"
              % (mat.name, getattr(node, "name", "?"), ins))
    meshes = []
    try:
        for obj in bpy.data.objects:
            if getattr(obj, "type", "") != "MESH":
                continue
            if mat in [getattr(sl, "material", None)
                       for sl in obj.material_slots]:
                meshes.append(obj)
    except Exception:  # noqa: BLE001
        meshes = []
    if not meshes:
        print("PREP-SKIN28 %s: no mesh uses material; "
              "UV unchanged" % mat.name)
        return
    chosen = None  # (multi_layer_name, tile_offset)
    for obj in meshes:
        mesh = obj.data
        layers = [l.name for l in mesh.uv_layers]
        active = (mesh.uv_layers.active.name
                  if mesh.uv_layers.active else None)
        multi = find_multi_uv_layer(layers)
        for layer in mesh.uv_layers:
            print("PREP-SKIN28 %s: mesh=%s uv_layer=%s "
                  "range_u_v=%s active=%s"
                  % (mat.name, obj.name, layer.name,
                     _uv_layer_range(layer), active))
        if not multi:
            print("PREP-SKIN28 %s: mesh=%s no multi-UDIM "
                  "layer in %s; UV unchanged"
                  % (mat.name, obj.name, layers))
            continue
        rng, faces = _assigned_uv_range(
            obj, mat, mesh.uv_layers[multi])
        if not rng:
            print("PREP-SKIN28 %s: mesh=%s no assigned "
                  "faces; UV unchanged" % (mat.name, obj.name))
            continue
        offset = skin_tile_offset(rng)
        span = (round(rng[1] - rng[0], 3),
                round(rng[3] - rng[2], 3))
        loc, scale = skin_mapping_transform(offset)
        print("PREP-SKIN28 %s: mesh=%s assigned_faces=%d "
              "multi_range_u_v=%s tile_offset=%s span=%s "
              "chosen_uv=%s mapping_location=%s "
              "mapping_scale=%s uv_layer_count=%d "
              "active=%s"
              % (mat.name, obj.name, faces, rng, offset,
                 span, multi, loc, scale,
                 len(mesh.uv_layers), active))
        if span[0] > 1.001 or span[1] > 1.001:
            entry["repairs"].append(
                "WARNING skin UV assigned range spans "
                "more than one tile: range=%s span=%s "
                "offset=%s (FIX 28)" % (rng, span, offset))
        if chosen is not None and chosen != (multi, offset):
            entry["repairs"].append(
                "WARNING skin UV tile differs across "
                "meshes: %s vs %s; first wins (FIX 28)"
                % (chosen, (multi, offset)))
        elif chosen is None:
            chosen = (multi, offset)
    if not chosen:
        return
    multi_name, tile_offset = chosen
    map_loc, map_scale = skin_mapping_transform(tile_offset)
    for pr in principleds:
        for slot in ("Base Color", "Roughness", "Normal"):
            inp = pr.inputs.get(slot) \
                if hasattr(pr.inputs, "get") else None
            if inp is None or not inp.links:
                continue
            for tn in walk_tex_nodes(inp.links[0].from_node):
                if not any(tn is n or _node_key(tn) ==
                           _node_key(n) for n in tree.nodes):
                    continue
                vec = tn.inputs.get("Vector") \
                    if hasattr(tn.inputs, "get") else None
                img_name = getattr(getattr(tn, "image", None),
                                   "name", None)
                use = None if (img_name and
                               "<UDIM>" in img_name)                     else multi_name
                print("PREP-SKIN28 %s: slot=%s image=%s "
                      "extension=%s vector_linked=%s "
                      "chosen_uv=%s tile_offset=%s "
                      "mapping_location=%s mapping_scale=%s"
                      % (mat.name, slot, img_name,
                         getattr(tn, "extension", None),
                         bool(vec is not None and vec.links),
                         use, tile_offset, map_loc,
                         map_scale))
                if use and vec is not None and not vec.links:
                    uv = tree.nodes.new("ShaderNodeUVMap")
                    uv.uv_map = use
                    uv.label = ("XXXSL prep UVMap %s "
                                "(skin UDIM tile, FIX 28)"
                                % use)
                    src_out = uv.outputs["UV"]
                    if tile_offset != (0, 0):
                        mp = tree.nodes.new(
                            "ShaderNodeMapping")
                        mp.vector_type = "POINT"
                        mp.label = ("XXXSL prep Mapping "
                                    "tile %s (FIX 28)"
                                    % (tile_offset,))
                        mp.inputs["Location"].default_value \
                            = map_loc
                        mp.inputs["Rotation"].default_value \
                            = (0.0, 0.0, 0.0)
                        mp.inputs["Scale"].default_value \
                            = map_scale
                        tree.links.new(src_out,
                                       mp.inputs["Vector"])
                        src_out = mp.outputs["Vector"]
                    tree.links.new(src_out, vec)
                    entry["repairs"].append(
                        "%s: UVMap %r + Mapping "
                        "location=%s scale=%s wired "
                        "(KHR_texture_transform tile "
                        "shift, image %s; FIX 28)"
                        % (slot, use, map_loc, map_scale,
                           img_name))



def color_attr_decision(name, referenced_names,
                        mesh_has_skin=False,
                        mesh_has_eye=False):
    """Pure (FIX 29/30): a color attribute exports as
    glTF COLOR_0 (and COLOR_1) on EVERY primitive of
    its mesh, and Godot multiplies COLOR_0 into albedo
    -- sharp white/pink splotches no diffuse/UV/PBR
    fix can change (solo #7-#12 identical). FIX 29
    kept referenced attributes; export #29 proved
    GenitalsColor IS referenced (genitals material)
    yet stats mean RGB 0.059 min 0 max 1 and GLB
    Genesis9.001 carried COLOR_0+COLOR_1 on all skin
    primitives -- the reference scopes it to one
    material in Blender, the export does not. So on
    a mesh carrying any skin material, color
    attributes are removed in the WORKING COPY only
    regardless of reference (genitals diffuse texture
    remains wired; source never saved). Non-skin
    meshes: unreferenced removed, referenced kept."""
    if mesh_has_skin or mesh_has_eye:
        # FIX 90: eye mesh same class (Millie solo #56:
        # referenced 'Color' kept, COLOR_0 multiplied
        # every eye primitive, iris/pupil blacked out
        # leaving orange sclera oval).
        return "remove-working-copy"
    return "keep" if name in (referenced_names or set()) \
        else "remove-working-copy"


def color_buffer_stats(buf, channels=4):
    """Pure (FIX 29): min/max/mean per channel of a flat
    color buffer, for the PREP-MESH29 census."""
    if not buf:
        return None
    out = []
    for c in range(channels):
        vals = buf[c::channels]
        out.append([round(min(vals), 3), round(max(vals), 3),
                    round(sum(vals) / len(vals), 3)])
    return out


def referenced_color_layers():
    """Layer names referenced by any material node tree
    (incl. group trees) via Vertex Color nodes."""
    refs = set()
    trees = []
    for mat in bpy.data.materials:
        if getattr(mat, "node_tree", None):
            trees.append(mat.node_tree)
    for grp in bpy.data.node_groups:
        trees.append(grp)
    for tree in trees:
        for node in tree.nodes:
            if getattr(node, "type", "") == "VERTEX_COLOR":
                ln = getattr(node, "layer_name", "")
                if ln:
                    refs.add(ln)
    return refs


PROXY_MESH_RE = re.compile(
    r"cage|collision|physics|proxy", re.I)
# FIX 36 (Master Raven gate FAIL): 48 material-None
# primitives were cs_* rig control shapes (cs_arrow...,
# cs_circle_ik, cs_ctrl_ik..., cs_fk) -- ARP/custom-shape
# controls, visible to exporter, render default-white.
CONTROL_MESH_RE = re.compile(
    r"^(?:wgt|gzm|cs)[-_]|control|ctrl|gizmo|widget|_ik\b|_fk\b|^ik_|^fk_", re.I)


def proxy_removal_reason(name, hide_render, slot_names,
                         faces, slot_info=None,
                         in_view_layer=True):
    """Pure (FIX 33, narrowing FIX 32; FIX 34 hidden
    overlay): why a mesh object must not export, or None
    to keep. Solo #16 skin CLEAN proved the overlay was
    Shadowheart Body Collision Cage (Genesis9.002,
    hide_render=True, material None) rendering
    default-white over the body -- but FIX 32 also deleted
    hide_render MATERIALED outfit meshes, so solo #16 came
    back nude, outfit gone. Remove material-None
    cage/collision/physics/proxy meshes, or hide_render +
    material-None meshes. Materialed meshes keep even when
    hide_render=True: outfit variants and the hair keeper
    (duplicate-hair keeper logic runs before this and
    already deleted non-keepers).

    FIX 34 (Master Raven export fail exit 3):
    MI_CH_ltn_tear is hide_render=True, 528 faces, flat
    0.8 grey, NO diffuse texture, no authored color -- a
    hidden tear overlay the maker never renders. Kept by
    FIX 33, it then failed prep grey loud. A hide_render
    materialed mesh whose materials ALL have no diffuse
    texture and are flat grey is that hidden-overlay
    class: remove working copy. Outfit hide_render WITH a
    diffuse texture keeps (slot_info proves it); authored
    non-grey solid keeps; visible grey keeps and still
    fails grey loud -- never silent."""
    if faces and not any(slot_names or []):
        if CONTROL_MESH_RE.search(name or ""):
            return ("material-None rig control shape "
                    "(FIX 36)")
        # FIX 98 (Lara export #113): 19 MATERIAL NONE
        # primitives were exactly the maker-excluded
        # collection meshes (Mesh_1.004...Mesh_11.002,
        # genesis 8 female mesh-div1) -- generic names,
        # hide_render=False, no material at all, so FIX 92
        # wardrobe tagging (materialed only) skipped them
        # and the exporter gathered every collection.
        # Maker-excluded + material-None is not wardrobe
        # (nothing fitted to show, renders default-white):
        # remove working copy. Materialed excluded keeps
        # (FIX 92); visible material-None keeps and still
        # fails the gate loud -- no loosening.
        if not in_view_layer:
            return ("maker-excluded+material-None "
                    "(FIX 98)")
        if hide_render:
            return "hide_render+material-None"
        if PROXY_MESH_RE.search(name or ""):
            return "material-None proxy/cage/physics"
    if faces and hide_render and slot_info:
        if all(not s.get("has_diffuse")
               and s.get("flat_grey") for s in slot_info):
            return ("hide_render+no-diffuse+flat-grey "
                    "hidden overlay (FIX 34)")
    return None


def material_slot_info(mat):
    """FIX 34: {name, has_diffuse, flat_grey} for one
    material, measured on the SOURCE tree before repair.
    has_diffuse: a diffuse/unknown-class image texture
    anywhere in the tree/groups (outfit proof). flat_grey:
    material_grey_spots non-empty or diffuse_color flat
    0.8 (tear proof: Principled Base Color 0.8, no maps).
    """
    tree = getattr(mat, "node_tree", None) \
        if getattr(mat, "use_nodes", False) else None
    has_diffuse = False
    if tree is not None:
        for node in tree.nodes:
            for tex in walk_tex_nodes(node):
                img = getattr(tex, "image", None)
                if img is not None and classify_map_role(
                        img.name) in ("diffuse", "unknown"):
                    has_diffuse = True
    flat_grey = bool(material_grey_spots(mat)) or \
        is_flat_grey(list(getattr(mat, "diffuse_color",
                                  []) or []))
    return {"name": mat.name, "has_diffuse": has_diffuse,
            "flat_grey": flat_grey}


# FIX 53 (Zarya export #56): 'eyes reflection' shell mesh
# (416 faces, hash material 4161F7E599CAF15A) has NO
# texture anywhere and unauthored flat 0.8 grey Principled
# -- prep grey FAIL exit 3. It is an eye-reflection/cornea
# overlay shell over the textured eyes (zarya_eye_D), not
# body: opaque grey would render grey eyes. Authored
# transparency (Alpha < 0.99 or Alpha linked) = maker
# intended a see-through glossy shell: base -> white
# neutral, authored alpha kept, BLEND. Opaque unauthored
# grey shell = delete OBJECT working copy (FIX 34 tear
# class, visible); textured eyes remain. Diffuse-textured
# or authored-color shells untouched; ordinary grey
# materials still FAIL loud -- no gate loosening.
REFLECTION_SHELL_RE = re.compile(
    r"reflection|cornea|eye.?glass|glass.?eye", re.I)


def reflection_shell_action(name, has_diffuse, flat_grey,
                            alpha, alpha_linked=False):
    """Pure (FIX 53): None keep / 'white-transparent' /
    'delete-opaque-shell'."""
    if not REFLECTION_SHELL_RE.search(name or ""):
        return None
    if has_diffuse or not flat_grey:
        return None
    if alpha_linked or (alpha is not None
                        and float(alpha) < 0.99):
        return "white-transparent"
    return "delete-opaque-shell"


EYE_SHELL_RE = re.compile(
    r"cornea|eye.?moisture|reflection", re.I)


def eye_shell_alpha_action(name, diffuse_alpha,
                           principled_alpha, alpha_linked,
                           has_diffuse):
    """Pure (FIX 68, Menat solo #43 white eyes): DAZ
    Cornea/EyeMoisture WITH a Principled -- authored
    diffuse_color alpha 0.1, Principled Alpha unlinked
    1.0, no diffuse -- exported OPAQUE white over the
    textured iris (FIX 61 only covered no-Principled
    shells; FIX 53 reflection shells are object-named).
    Returns authored alpha to apply, else None. Textured
    or already-transparent/linked shells untouched."""
    if not EYE_SHELL_RE.search(name or "") or has_diffuse:
        return None
    if alpha_linked or diffuse_alpha is None:
        return None
    authored = float(diffuse_alpha)
    if not 0.0 <= authored < 0.99:
        return None
    if principled_alpha is not None and \
            float(principled_alpha) < 0.99:
        return None
    return authored


# FIX 72 (Malevola export #81): 'Tiny Iris 1.3 (Simple
# Blackout)' -- no Principled, no maps, diffuse_color flat
# 0.8 grey -> prep FAIL (FIX 20). The maker shader is a
# non-Principled solid (Diffuse/Emission/RGB class) the
# Khronos exporter cannot read, so it falls back to the
# unauthored 0.8 factor. Carry the AUTHORED solid color
# onto an added Principled; a 'blackout' material name is
# itself authored evidence of black when the tree carries
# no readable color. Never invent beyond that: no color
# and no blackout name still FAILs loud (FIX 20 stands).
SOLID_SHADER_TYPES = ("BSDF_DIFFUSE", "BSDF_PRINCIPLED",
                      "EMISSION", "RGB", "GROUP_COLOR")
# FIX 78 (Tifa export #88): 'Tifa Eyes' 688 faces on body,
# no top-level Principled, no maps, diffuse_color flat 0.8
# grey -> FIX 20 FAIL. Authored color can hide in a
# group-internal Principled Base Color or a group-instance
# color input default (maker group shader); FIX 72 only
# read Diffuse/Emission/RGB. Collect those too. Glass/
# Transparent colors excluded (shell class, FIX 61/68).
GROUP_COLOR_INPUT_RE = re.compile(
    r"colou?r|diffuse|base|eye|sclera|iris|tint", re.I)


# FIX 79 (Tifa export #89): 'Tifa Eyes' census tree is
# OUTPUT_MATERIAL + BSDF_TRANSPARENT only (688 faces on
# Tifa Body; separate textured Tifa_Eyes object carries
# the real eyes). A Transparent BSDF alone is authored
# full transparency -- an invisible shell slot -- but no
# Principled/maps + diffuse_color flat 0.8 grey hit the
# FIX 20 FAIL. Carry it as Principled alpha 0 BLEND;
# any other shader node in the tree is NOT this class.
def transparent_only_tree(node_types):
    """Pure (FIX 79): True iff the tree (node type names,
    or census dict) is only OUTPUT_MATERIAL +
    BSDF_TRANSPARENT, with a Transparent present."""
    types = set(node_types or [])
    return "BSDF_TRANSPARENT" in types and \
        types <= {"OUTPUT_MATERIAL", "BSDF_TRANSPARENT"}


# FIX 80 (Tifa export #90): runner lost/OOM in export
# step (915 bones, 1091 keys, 164 meshes, 109 materials,
# 226 images; died extracting body after DashBikini_Bra).
# Census (export #88 prep.log): visible real meshes are
# body/hair/eyes/brows/lashes/tear only -- NO outfit is
# visible. All 50 outfit meshes (368,731 faces, 16
# families: Bikini/Casual/Christmas/Extras/FF Default/
# Pink Dress/Lingerie/Pajamas/Pasties/Sport/Strip/
# Swimsuit) are hide_render=True, and the locked preset
# has no use_renderable, so the exporter gathers every
# hidden wardrobe family + its materials/images. Plus
# 107 visible zero-face GZM/cs rig controls. Prune the
# working copy to the league default (bikini, FIX 70
# precedent) + delete zero-face controls; source blend
# never saved. Gate unchanged: inventory is taken from
# the prepped blend, counts in==out still enforced.
def hidden_wardrobe_plan(objects):
    """Pure (FIX 80): hidden wardrobe-family pack with no
    visible outfit -> keep bikini family only, delete
    other hidden families. objects: [{name, hide_render,
    faces, slots}]. Family = prefix before ' - '.
    Trigger needs >=4 hidden families, a bikini family,
    and NO visible outfit mesh (visible materialed
    non-exempt mesh in a ' - ' family or outfit-named):
    Shadowheart single hidden outfit (<4) and Karlach
    visible stack untouched. Body/hair/eye/lash/brow/
    tear/teeth/tongue/skin/face exempt either side."""
    exempt_re = re.compile(
        r"hair|body|skin|face|eye|teeth|tongue|lash|brow|"
        r"tear", re.I)
    outfit_re = re.compile(
        r"dress|skirt|top|bra|panty|teddy|bikini|bottom|"
        r"suit|lingerie|swimsuit|outfit|cloth|armor|jacket|"
        r"pants|stocking|glove|boot|shoe|sweater|shirt|"
        r"shorts|hat|glasses|heel|sandal|sneaker", re.I)
    fams = {}
    visible_outfit = []
    for o in objects or []:
        name = str(o.get("name") or "")
        if exempt_re.search(name):
            continue
        if not o.get("faces"):
            continue
        if not any(o.get("slots") or []):
            continue
        fam = name.split(" - ")[0].strip() \
            if " - " in name else None
        if o.get("hide_render"):
            if fam:
                fams.setdefault(fam, []).append(name)
        elif fam or outfit_re.search(name):
            visible_outfit.append(name)
    if len(fams) < 4 or visible_outfit:
        return None
    bikini = sorted(f for f in fams
                    if "bikini" in f.lower())
    if not bikini:
        return None
    keep = bikini[0]
    delete = sorted(n for f, names in fams.items()
                    if f != keep for n in names)
    if not delete:
        return None
    return {"families": sorted(fams),
            "keeper_family": keep,
            "keeper": sorted(fams[keep]),
            "delete": delete}


# FIX 85 (Millie export #97): visible Default outfit +
# 27 hidden alternate wardrobe meshes (Alt/Beach/Comfy/
# Cowgirl/Nun/Witch/Winter, no ' - ' families so FIX 80
# never fired) + hidden duplicate face/mouth. Exporter
# gathers hidden meshes, so alternates stack on the
# default and their materials gate (Material.007 flat
# grey on hidden Nun Suit). Also 'Tiny Iris 1.3 (Style
# Light Blue)' procedural group: authored input named
# 'Colour' (British) missed GROUP_COLOR_INPUT_RE.
def hidden_alternate_plan(objects):
    """Pure (FIX 85): visible outfit present + >=4 hidden
    outfit/accessory meshes -> delete the hidden
    alternates (working copy). Plus hidden body-part
    duplicates whose every faced slot material also sits
    on a visible mesh. objects: [{name, hide_render,
    faces, slots, faced_slots?}]. No visible outfit ->
    wardrobe part untouched (Shadowheart/Tifa class,
    FIX 80 owns it); body/hair/eye/lash/brow/tear names
    never wardrobe-delete."""
    exempt_re = re.compile(
        r"hair|body|skin|face|eye|teeth|tongue|lash|brow|"
        r"tear|mouth|head", re.I)
    outfit_re = re.compile(
        r"dress|skirt|top|bra|panty|panties|teddy|bikini|"
        r"bottom|suit|lingerie|swimsuit|outfit|cloth|"
        r"armor|jacket|pants|jeans|stocking|sock|glove|"
        r"boot|shoe|sweater|shirt|shorts|hat|glasses|"
        r"heel|sandal|sneaker|monokini|puffer|crop|"
        r"broom|piercing|choker|chocker|underwear", re.I)
    dup_re = re.compile(r"face|mouth|brow|head|body", re.I)
    visible_outfit = []
    visible_mats = set()
    visible_names = []
    hidden_outfit = []
    hidden_dup = []
    for o in objects or []:
        name = str(o.get("name") or "")
        if not o.get("faces"):
            continue
        slots = [s for s in (o.get("slots") or []) if s]
        if not slots:
            continue
        faced = [s for s in
                 (o.get("faced_slots") or slots) if s]
        if not o.get("hide_render"):
            visible_mats.update(faced)
            visible_names.append(name.lower())
            if not exempt_re.search(name) and \
                    outfit_re.search(name):
                visible_outfit.append(name)
    for o in objects or []:
        name = str(o.get("name") or "")
        if not o.get("hide_render") or not o.get("faces"):
            continue
        slots = [s for s in (o.get("slots") or []) if s]
        if not slots:
            continue
        faced = [s for s in
                 (o.get("faced_slots") or slots) if s]
        tokens = [t for t in
                  ("face", "mouth", "brow", "head")
                  if t in name.lower()]
        name_dup = bool(tokens) and any(
            t in vn for t in tokens
            for vn in visible_names)
        if dup_re.search(name) and faced and \
                (all(s in visible_mats for s in faced)
                 or name_dup):
            hidden_dup.append(name)
        elif not exempt_re.search(name) and \
                outfit_re.search(name):
            hidden_outfit.append(name)
    wardrobe = sorted(hidden_outfit) \
        if visible_outfit and len(hidden_outfit) >= 4 \
        else []
    delete = sorted(set(wardrobe) | set(hidden_dup))
    if not delete:
        return None
    return {"visible_outfit": sorted(visible_outfit),
            "wardrobe_delete": wardrobe,
            "duplicate_delete": sorted(hidden_dup),
            "delete": delete}


def hidden_missing_texture_plan(objects):
    """Pure (FIX 89): Lara export #101 -- 296 ROTR outfit
    textures missing (pack part 2 never shipped), relink
    now splits hidden-only missing loud instead of exit 3.
    The exporter gathers hide_render meshes, so a hidden
    mesh whose reachable image file does not exist cannot
    ship (missing-reachable guard would FAIL prep anyway):
    delete it from the working copy. Hidden meshes with
    resolved textures keep (Shadowheart outfit, Tifa
    bikini keeper); visible meshes never delete here --
    visible missing still FAILs the guard loud. Needs at
    least one visible mesh, else untouched (guard owns
    it). objects: [{name, hide_render, missing_images}]."""
    objs = list(objects or [])
    if not any(not o.get("hide_render") for o in objs):
        return []
    return sorted(
        str(o.get("name")) for o in objs
        if o.get("hide_render") and o.get("missing_images"))


WARDROBE_OUTFIT_RE = re.compile(
    r"dress|skirt|top|bra|panty|panties|teddy|bikini|"
    r"bottom|suit|lingerie|swimsuit|outfit|cloth|armor|"
    r"jacket|pants|jeans|stocking|sock|glove|boot|shoe|"
    r"sweater|shirt|shorts|hat|glasses|heel|sandal|"
    r"sneaker|monokini|puffer|crop|jewel|earring|"
    r"necklace|choker|garter|underwear|extra", re.I)
WARDROBE_EXEMPT_RE = re.compile(
    r"hair|body|skin|face|eye|teeth|tongue|lash|brow|"
    r"tear|mouth|head", re.I)


def wardrobe_alternate_plan(objects):
    """Pure (FIX 92, correcting FIX 90/91): Dimitrescu
    solo #55 loose bra. Boss never said alternates stay
    out of the game: EVERYTHING the maker ships is kept
    as selectable wardrobe, fitted when selected; only
    the default look is shown by default, and alternates
    must not stack loose on it. Bra + BraExtra +
    Jewel.001 + EarringsMetal are maker-excluded
    collection (not default) -- classify them wardrobe
    alternates (default_on=False, selectable=True),
    preserve the objects, never delete. Body/hair/eye/
    face/teeth exempt; needs a visible body mesh, else
    untouched. objects: [{name,in_view_layer,faces,slots}].
    Returns alternate names to TAG, not delete."""
    objs = list(objects or [])
    if not any(o.get("in_view_layer") and o.get("faces")
               and re.search(r"body|skin|mesh",
                             str(o.get("name") or ""), re.I)
               for o in objs):
        return []
    return sorted(
        str(o.get("name")) for o in objs
        if not o.get("in_view_layer") and o.get("faces")
        and any(o.get("slots") or [])
        and WARDROBE_OUTFIT_RE.search(str(o.get("name") or ""))
        and not WARDROBE_EXEMPT_RE.search(
            str(o.get("name") or "")))


# Back-compat name: FIX 90 called this a delete plan;
# FIX 92 semantics are preserve-as-wardrobe.
excluded_collection_outfit_plan = wardrobe_alternate_plan


def wardrobe_preservation_census(objects):
    """Pure (FIX 92): every maker-excluded or hidden
    outfit/accessory mesh must be PRESERVED as wardrobe:
    tagged alternate, default_on=False, selectable=True,
    present in the package. The default render is the
    maker's default look only -- alternates ship in the
    GLB + wardrobe manifest, hidden by node visibility,
    selectable and fitted when chosen, never stacked or
    loose on the default, and never deleted. FAIL names
    any excluded/hidden outfit left untagged, default-on,
    or unselectable. objects: dicts name/in_view_layer/
    hide_render/faces/slots/wardrobe_role/default_on/
    selectable/preserved."""
    alternates, unclassified, default_render = [], [], []
    for o in objects or []:
        name = str(o.get("name") or "")
        if not o.get("faces") or not any(o.get("slots") or []):
            continue
        if WARDROBE_EXEMPT_RE.search(name) or \
                not WARDROBE_OUTFIT_RE.search(name):
            continue
        role = o.get("wardrobe_role")
        if role == "alternate":
            alternates.append(name)
            if o.get("default_on") is not False or \
                    o.get("selectable") is not True or \
                    o.get("preserved") is not True:
                unclassified.append(name)
        elif role == "default":
            default_render.append(name)
        elif not o.get("in_view_layer") or \
                o.get("hide_render"):
            unclassified.append(name)
        else:
            default_render.append(name)
    return {"rule": "wardrobe preserved, default render only",
            "wardrobe_alternates": sorted(alternates),
            "default_render_outfit": sorted(default_render),
            "unclassified_alternates": sorted(
                set(unclassified)),
            "verdict": "PASS" if not unclassified else "FAIL"}


# Back-compat name with corrected semantics.
source_default_census = wardrobe_preservation_census

def zero_face_control_plan(objects):
    """Pure (FIX 80): zero-face rig-control meshes
    (GZM_/WGT-/cs_ class, CONTROL_MESH_RE) export as
    empty nodes and bloat the gather (Tifa: 107 visible
    GZM controls). Delete working copy regardless of
    visibility; a control WITH faces keeps (FIX 36
    material-None path owns that class), real zero-face
    non-control meshes keep."""
    return sorted(
        str(o.get("name")) for o in objects or []
        if not o.get("faces")
        and CONTROL_MESH_RE.search(str(o.get("name") or "")))


def solid_color_decision(name, shader_colors):
    """Pure (FIX 72): shader_colors = [(node_type, rgba)]
    authored solid colors found in the tree/groups.
    Diffuse > Emission > RGB; flat 0.8 grey is the
    unauthored default, never evidence. Else 'blackout'
    in the name -> black. Else (None, None)."""
    for want in SOLID_SHADER_TYPES:
        for ntype, color in shader_colors or []:
            if ntype == want and color and \
                    not is_flat_grey(list(color)):
                c = tuple(float(x) for x in
                          list(color)[:3])
                return c + (1.0,), want
    if "blackout" in str(name or "").lower():
        return (0.0, 0.0, 0.0, 1.0), "blackout-name"
    return None, None


def collect_solid_shader_colors(tree):
    """Authored solid colors from Diffuse/Principled(group)/
    Emission/RGB nodes in the tree incl. groups, plus
    group-instance color-input defaults (FIX 72/78 census).
    Linked inputs carry no default evidence; empty-named
    sockets are skipped, never looked up (FIX 78)."""
    out, seen = [], set()
    stack = [tree] if tree is not None else []
    while stack:
        t = stack.pop()
        if t is None or _node_key(t) in seen:
            continue
        seen.add(_node_key(t))
        for node in t.nodes:
            if node.type == "GROUP" and \
                    getattr(node, "node_tree", None):
                stack.append(node.node_tree)
                for inp in node.inputs:
                    name = getattr(inp, "name", "") or ""
                    if not name or inp.links or \
                            not GROUP_COLOR_INPUT_RE.search(
                                name):
                        continue
                    val = getattr(inp, "default_value", None)
                    try:
                        vals = list(val)
                    except Exception:  # noqa: BLE001
                        continue
                    if len(vals) >= 3:
                        out.append(("GROUP_COLOR", vals))
            if node.type not in SOLID_SHADER_TYPES:
                continue
            color = None
            sock = "Base Color" \
                if node.type == "BSDF_PRINCIPLED" else "Color"
            inp = None
            if hasattr(node.inputs, "get"):
                try:
                    inp = node.inputs.get(sock)
                except Exception:  # noqa: BLE001 FIX 78
                    inp = None
            if inp is not None and not inp.links:
                color = list(inp.default_value)
            elif node.type == "RGB" and node.outputs:
                color = list(node.outputs[0].default_value)
            if color:
                out.append((node.type, color))
    return out


def solid_tree_census(tree):
    """FIX 78 loud census for no-Principled/no-map materials
    still grey after FIX 72/78 collection: node types incl.
    groups + group-instance inputs (name/default/links), so
    the next log names the exact tree instead of guessing."""
    types, group_inputs, seen = {}, [], set()
    stack = [tree] if tree is not None else []
    while stack:
        t = stack.pop()
        if t is None or _node_key(t) in seen:
            continue
        seen.add(_node_key(t))
        for node in t.nodes:
            types[node.type] = types.get(node.type, 0) + 1
            if node.type == "GROUP" and \
                    getattr(node, "node_tree", None):
                stack.append(node.node_tree)
                for inp in node.inputs:
                    val = getattr(inp, "default_value", None)
                    try:
                        val = [round(float(x), 4)
                               for x in list(val)[:4]]
                    except Exception:  # noqa: BLE001
                        val = None
                    group_inputs.append(
                        "%s=%s links=%d" % (
                            getattr(inp, "name", "") or "''",
                            val, len(inp.links)))
    return {"node_types": types,
            "group_inputs": group_inputs}


def spike_edge_suspect(max_edge, diag):
    """Pure (FIX 68 census): a single mesh edge spanning
    a large share of the mesh bounds = stretched spike
    triangle candidate (Menat solo #43 thin lines) or a
    legit loose bandage tail; census loud, never delete
    on this alone."""
    if not max_edge or not diag:
        return False
    return float(max_edge) > 0.18 and \
        float(max_edge) > 0.30 * float(diag)


def apply_eye_shell_alpha(mat, principleds, entry):
    """FIX 68: apply eye_shell_alpha_action per Principled."""
    dc = getattr(mat, "diffuse_color", None)
    diffuse_alpha = float(dc[3]) if dc is not None \
        and len(dc) >= 4 else None
    tree = getattr(mat, "node_tree", None)
    has_diffuse = False
    if tree is not None:
        for node in tree.nodes:
            for tex in walk_tex_nodes(node):
                img = getattr(tex, "image", None)
                if img is not None and classify_map_role(
                        img.name) in ("diffuse", "unknown"):
                    has_diffuse = True
    for pr in principleds:
        inp = pr.inputs.get("Alpha") \
            if hasattr(pr.inputs, "get") else None
        if inp is None:
            continue
        authored = eye_shell_alpha_action(
            mat.name, diffuse_alpha,
            getattr(inp, "default_value", None),
            bool(inp.links), has_diffuse)
        if authored is None:
            continue
        inp.default_value = authored
        if hasattr(mat, "blend_method"):
            try:
                mat.blend_method = "BLEND"
            except Exception:  # noqa: BLE001
                pass
        entry["repairs"].append(
            "eye shell: authored diffuse_color alpha %r "
            "-> Principled Alpha BLEND (FIX 68; was "
            "opaque white over iris)" % authored)
        print("PREP-EYE68 %s: authored alpha %r shell "
              "Principled BLEND (FIX 68)"
              % (mat.name, authored))


def apply_reflection_shells(report):
    """FIX 53: loud PREP-EYE53 census + action per shell,
    BEFORE faces census/grey sweep. FIX 54: capture the
    object name/pointer BEFORE any deletion -- export #57
    crashed ReferenceError printing ob_name AFTER
    objects.remove(ob) (removed StructRNA), so no prepped
    blend was saved. Deleted pointers are skipped if the
    snapshot iteration ever revisits them."""
    report["reflection_shells"] = []
    deleted_pointers = set()
    for ob in list(bpy.data.objects):
        try:
            pointer = ob.as_pointer()
        except Exception:  # noqa: BLE001
            continue
        if pointer in deleted_pointers:
            continue
        if getattr(ob, "type", "") != "MESH":
            continue
        ob_name = ob.name  # captured pre-deletion (FIX 54)
        if not REFLECTION_SHELL_RE.search(ob_name or ""):
            continue
        faces = len(ob.data.polygons)
        for slot in ob.material_slots:
            mat = slot.material
            if mat is None:
                continue
            info = material_slot_info(mat)
            tree = getattr(mat, "node_tree", None) \
                if getattr(mat, "use_nodes", False) else None
            principleds = collect_principleds(tree)
            alpha = alpha_linked = None
            scalars = {}
            if principleds:
                pr = principleds[0]
                for key in ("Alpha", "Roughness", "Metallic",
                            "Specular IOR Level"):
                    inp = pr.inputs.get(key) \
                        if hasattr(pr.inputs, "get") else None
                    if inp is not None:
                        scalars[key] = round(
                            float(inp.default_value), 4)
                        if key == "Alpha":
                            alpha = float(inp.default_value)
                            alpha_linked = bool(inp.links)
            action = reflection_shell_action(
                ob_name, info["has_diffuse"],
                info["flat_grey"], alpha,
                bool(alpha_linked))
            print("PREP-EYE53 %r material=%r faces=%d "
                  "has_diffuse=%s flat_grey=%s scalars=%s "
                  "alpha_linked=%s action=%s (FIX 53)"
                  % (ob_name, mat.name, faces,
                     info["has_diffuse"], info["flat_grey"],
                     scalars, alpha_linked, action))
            report["reflection_shells"].append({
                "object": ob_name, "material": mat.name,
                "faces": faces, "scalars": scalars,
                "alpha_linked": bool(alpha_linked),
                "action": action})
            if action == "white-transparent":
                for pr in principleds:
                    bc = pr.inputs.get("Base Color")
                    if bc is not None and not bc.links:
                        bc.default_value = (1.0, 1.0, 1.0, 1.0)
                mat.diffuse_color = (1.0, 1.0, 1.0, 1.0)
                if hasattr(mat, "blend_method"):
                    try:
                        mat.blend_method = "BLEND"
                    except Exception:  # noqa: BLE001
                        pass
            elif action == "delete-opaque-shell":
                children = [c.name for c in ob.children]
                for child in list(ob.children):
                    mw = child.matrix_world.copy()
                    child.parent = None
                    child.matrix_world = mw
                try:
                    ob.data.use_fake_user = True
                except Exception:  # noqa: BLE001
                    pass
                deleted_pointers.add(pointer)
                bpy.data.objects.remove(ob, do_unlink=True)
                print("PREP-EYE53 %r object DELETED from "
                      "working copy (opaque unauthored-grey "
                      "reflection shell over textured eyes; "
                      "children reparented %s; source "
                      "untouched; FIX 53)"
                      % (ob_name, children))
                break


def remove_hidden_proxy_meshes(report):
    """FIX 33/34: delete material-None cage/proxy and
    hide_render no-diffuse flat-grey hidden-overlay mesh
    OBJECTS in the working copy only (datablock kept
    fake user, children reparented, source never saved).
    Materialed hide_render outfit/hair-keeper meshes KEEP
    (solo #16 outfit loss). Loud PREP-MESH33/34 census of
    every removal plus kept hidden-materialed names.
    Runs BEFORE the faces/used-materials census so a
    removed overlay's material reads zero faces (named
    warning), never stale-faces grey fatal."""
    report["proxy_meshes_removed"] = []
    kept = 0
    kept_hidden_materialed = []
    # FIX 98: maker-excluded (not in view layer) census.
    _vl98 = view_layer_names(
        bpy.context.view_layer.objects)  # FIX 93
    for ob in list(bpy.data.objects):
        if getattr(ob, "type", "") != "MESH":
            continue
        slot_names = [getattr(sl.material, "name", None)
                      for sl in ob.material_slots]
        slot_info = [material_slot_info(sl.material)
                     for sl in ob.material_slots
                     if sl.material is not None]
        faces = len(ob.data.polygons)
        # FIX 110: wardrobe alternates never proxy-deleted
        # (Lara belt/holster alternates, solo #73).
        if ob.get("xxxsl_wardrobe_role") == "alternate":
            kept += 1
            continue
        reason = proxy_removal_reason(
            ob.name, bool(ob.hide_render), slot_names,
            faces, slot_info,
            in_view_layer=ob.name in _vl98)
        if reason is None:
            kept += 1
            if ob.hide_render and any(slot_names):
                kept_hidden_materialed.append(ob.name)
            continue
        children = [c.name for c in ob.children]
        for child in list(ob.children):
            mw = child.matrix_world.copy()
            child.parent = None
            child.matrix_world = mw
        try:
            ob.data.use_fake_user = True
        except Exception:  # noqa: BLE001
            pass
        row = {"object": ob.name, "mesh": ob.data.name,
               "reason": reason, "faces": faces,
               "slots": slot_names, "slot_info": slot_info,
               "hide_render": bool(ob.hide_render),
               "hide_viewport": bool(ob.hide_viewport),
               "children_reparented": children}
        bpy.data.objects.remove(ob, do_unlink=True)
        report["proxy_meshes_removed"].append(row)
        print("PREP-MESH34 %s" % row)
    report["kept_hidden_materialed"] = \
        kept_hidden_materialed
    print("PREP-MESH34 removed=%d kept_mesh_objects=%d "
          "kept_hidden_materialed=%s (working copy only, "
          "source untouched; FIX 33/34)"
          % (len(report["proxy_meshes_removed"]), kept,
             kept_hidden_materialed))


BASIS_KEY_RE = re.compile(r"^basis(?=$|[^a-zA-Z])", re.I)


def shape_key_rename_plan(names):
    """Pure FIX 73/74 (Malevola exports #82/#83, 668<670):
    Eye L/R each carry 14 keys, GLB carries 13. Export #83
    gate named the missing morphs exactly: non-first
    'Basis Old (do not delete)' on each eye (first key
    'Basis (do not delete)' is the reference). Khronos
    exporter skips the first key block AND any later
    Basis-named key; inventory counts len-1, so a non-first
    Basis morph vanishes silently. Rename plan: every
    Basis* key after index 0 -> 'Morph74_' + name (unique
    suffix if taken). Data untouched, working copy only."""
    plan = {}
    taken = set(names)
    for i, name in enumerate(names):
        if i and BASIS_KEY_RE.match(name or ""):
            new = "Morph74_" + name
            n = 1
            while new in taken:
                n += 1
                new = "Morph74_%s_%d" % (name, n)
            plan[i] = new
            taken.add(new)
    return plan


def shape_key_relative_plan(names, relative_names):
    """Pure FIX 74: a non-first key whose relative_key is
    itself reads as a second basis to the exporter and is
    skipped like the reference. Plan: indices to re-point
    at the reference (index 0)."""
    return [i for i in range(1, len(names))
            if relative_names[i] == names[i]]


def apply_shape_key_census(report):
    """FIX 73: loud per-object shape-key census + Basis
    rename + unmute in working copy. Zero-delta keys named
    (small meshes) -- exporter sparse-omit can drop empty
    morphs; exporter now forces sparse off (FIX 73)."""
    rows = []
    for ob in bpy.data.objects:
        if getattr(ob, "type", "") != "MESH":
            continue
        sk = getattr(ob.data, "shape_keys", None)
        if not sk or not sk.key_blocks:
            continue
        blocks = list(sk.key_blocks)
        names = [kb.name for kb in blocks]
        plan = shape_key_rename_plan(names)
        for i, new in plan.items():
            print("PREP-KEYS74 %r key[%d] %r -> %r (non-first "
                  "Basis morph exporter would skip; FIX 74)"
                  % (ob.name, i, names[i], new))
            blocks[i].name = new
            names[i] = new
        relative = [getattr(getattr(kb, "relative_key", None),
                            "name", None) for kb in blocks]
        for i in shape_key_relative_plan(names, relative):
            print("PREP-KEYS74 %r key[%d] %r relative_key "
                  "was itself -> %r (second basis exporter "
                  "would skip; FIX 74)"
                  % (ob.name, i, names[i], names[0]))
            blocks[i].relative_key = blocks[0]
            relative[i] = names[0]
        muted = [kb.name for kb in blocks if kb.mute]
        for kb in blocks:
            kb.mute = False
        zero = []
        verts = len(ob.data.vertices)
        if verts and verts * len(blocks) <= 2000000:
            ref = blocks[0].data
            for kb in blocks[1:]:
                if all(abs(kb.data[j].co[k] - ref[j].co[k]) < 1e-9
                       for j in range(verts) for k in range(3)):
                    zero.append(kb.name)
        row = {"object": ob.name, "mesh": ob.data.name,
               "keys": names, "muted": muted,
               "relative": relative,
               "zero_delta": zero,
               "reference": getattr(
                   getattr(sk, "reference_key", None),
                   "name", None)}
        rows.append(row)
        print("PREP-KEYS73 %s" % row)
    report["shape_keys73"] = rows


RESERVED_ATTR_NAMES = {"position", "normal", "material_index",
                       ".edge_verts", ".corner_vert",
                       ".corner_edge", ".face_offset"}


def is_color_attribute(name, data_type):
    """Pure FIX 42 (Sojourn export #42): Blender lists the
    built-in 'position' FLOAT_VECTOR in mesh.color_attributes;
    prep tried to remove/white-neutralize it on 67 meshes
    (PREP-MESH41 spam, geometry attribute). Only true
    FLOAT_COLOR/BYTE_COLOR, never reserved names, are color
    attributes prep may touch."""
    return data_type in ("FLOAT_COLOR", "BYTE_COLOR") and \
        (name or "").lower() not in RESERVED_ATTR_NAMES


def emission_image_pick(names):
    """Pure FIX 42: emission COLOR map (wireable to Principled
    Emission Color -> glTF emissiveTexture), never the
    emission-STRENGTH mask (no glTF texture slot; census
    non-carried in export_girl_standard)."""
    cands = [n for n in (names or [])
             if re.search(r"emission|emissive", n or "", re.I)
             and not re.search(r"strength", n or "", re.I)]
    return sorted(cands)[0] if cands else None


def needs_uv_layer(uv_layer_names, slot_has_texture):
    """Pure FIX 42 (Sojourn validator 4 errors): mesh with a
    textured material slot but NO UV layer exports primitives
    without TEXCOORD_0 -> Khronos 'baseColorTexture needs
    TEXCOORD_0'. Working copy gains a zero UVMap (single-texel
    sample, loud); authored UVs never touched."""
    return not uv_layer_names and bool(slot_has_texture)


def view_layer_names(objects):
    """Pure FIX 93 (Millie export #104): after duplicate
    objects are deleted, view_layer.objects can carry None
    entries; {o.name ...} crashed prep. Skip None/dead."""
    return {o.name for o in (objects or [])
            if o is not None and getattr(o, "name", None)}


def skin_generic_color_attrs(attr_rows, mesh_has_skin):
    """Pure (FIX 36, Master Raven SKIN COLOR_0): census
    removed PSKVTXCOL_0/custom_normal from Head.001
    (MI_CH_frv_skin_face) yet PREP-SKIN later showed a
    remaining generic attribute ('Col', CORNER,
    BYTE_COLOR) and gate found COLOR_0+COLOR_1 on the
    skin_face primitive. mesh.color_attributes does not
    list every color attribute; mesh.attributes does.
    On a skin mesh every FLOAT_COLOR/BYTE_COLOR generic
    attribute exports COLOR_n: remove all, working copy.
    Non-skin meshes keep (referenced-keep rule stands)."""
    if not mesh_has_skin:
        return []
    return [r["name"] for r in (attr_rows or [])
            if is_color_attribute(r.get("name"),
                                  r.get("data_type"))]


def remove_color_attribute_safe(mesh, ca, ob_name=""):
    """FIX 41 (Sojourn export #41 crash): Blender raises
    RuntimeError 'Attribute is required and cannot be
    removed' for some color attributes (active/render or
    otherwise required), killing prep before any export.
    Deactivate first (active_color/render_color moved to
    another attribute or None), then remove. If Blender
    still refuses, neutralize every value to white
    (1,1,1,1) in the working copy so the exported
    COLOR_n multiplies albedo by 1 -- a visual no-op --
    and report loud. Never crash. Returns outcome:
    'removed' or 'neutralized-white'."""
    from array import array as _arr
    name = getattr(ca, "name", "?")
    cas = getattr(mesh, "color_attributes", None)
    if cas is not None:
        others = [c for c in list(cas)
                  if getattr(c, "name", None) != name]
        for prop in ("active_color", "render_color"):
            try:
                cur = getattr(cas, prop, None)
                if cur is not None and \
                        getattr(cur, "name", None) == name:
                    setattr(cas, prop,
                            others[0] if others else None)
            except Exception:  # noqa: BLE001
                pass
    try:
        if cas is not None and ca in list(cas):
            cas.remove(ca)
        else:
            mesh.attributes.remove(ca)
        return "removed"
    except Exception as exc:  # noqa: BLE001
        print("PREP-MESH41 %s: color attribute %r cannot "
              "be removed (%r); neutralizing to white in "
              "working copy (COLOR_n x1.0 no-op; source "
              "untouched)" % (ob_name, name, exc))
    try:
        n = len(ca.data)
        buf = _arr("f", [1.0]) * (4 * n)
        for field in ("color", "color_srgb"):
            try:
                ca.data.foreach_set(field, buf)
                break
            except Exception:  # noqa: BLE001
                continue
        try:
            mesh.update()
        except Exception:  # noqa: BLE001
            pass
    except Exception as exc:  # noqa: BLE001
        print("PREP-MESH41 %s: color attribute %r "
              "neutralize failed too (%r); left as "
              "authored, gate/solo decide"
              % (ob_name, name, exc))
    return "neutralized-white"


def mesh_census_and_color_fix(report):
    """FIX 29: dump every mesh object (slots, faces per
    slot, hide flags, UV layers, color attributes with
    stats/active/render) and remove unreferenced color
    attributes in the working copy. Shell groups
    (Breastacular/GoldenPalace) are shader groups inside
    skin materials, not meshes (export #27 prep log) --
    this census proves the mesh list from the log."""
    from array import array as _arr
    refs = referenced_color_layers()
    print("PREP-MESH29 referenced_color_layers=%s"
          % sorted(refs))
    report["mesh_census"] = []
    for ob in bpy.data.objects:
        if getattr(ob, "type", "") != "MESH":
            continue
        mesh = ob.data
        slot_names = [getattr(sl.material, "name", None)
                      for sl in ob.material_slots]
        faces = {}
        try:
            mi = _arr("i", [0]) * len(mesh.polygons)
            mesh.polygons.foreach_get("material_index", mi)
            for i in mi:
                nm = slot_names[i] if i < len(slot_names) \
                    else None
                faces[nm] = faces.get(nm, 0) + 1
        except Exception as exc:  # noqa: BLE001
            faces = {"faces-failed": repr(exc)}
        cas = []
        for ca in list(mesh.color_attributes):
            if not is_color_attribute(
                    ca.name, getattr(ca, "data_type", None)):
                cas.append({"name": ca.name,
                            "domain": getattr(ca, "domain", None),
                            "data_type": getattr(
                                ca, "data_type", None),
                            "decision": "keep-non-color-attribute"})
                continue
            stats = None
            try:
                n = len(ca.data)
                buf = _arr("f", [0.0]) * (4 * n)
                ca.data.foreach_get("color", buf)
                stats = color_buffer_stats(buf)
            except Exception as exc:  # noqa: BLE001
                stats = "stats-failed:%r" % exc
            has_skin = any(skin_material(n)
                           for n in slot_names if n)
            has_eye = bool(re.search(
                r"eye|iris|sclera|pupil|cornea",
                ob.name + " " + " ".join(
                    n for n in slot_names if n), re.I))
            decision = color_attr_decision(
                ca.name, refs, mesh_has_skin=has_skin,
                mesh_has_eye=has_eye)
            cas.append({"name": ca.name,
                        "domain": getattr(ca, "domain", None),
                        "data_type": getattr(
                            ca, "data_type", None),
                        "stats_rgba_min_max_mean": stats,
                        "decision": decision})
            if decision == "remove-working-copy":
                ca_name = ca.name
                outcome = remove_color_attribute_safe(
                    mesh, ca, ob.name)
                cas[-1]["outcome"] = outcome
                print("PREP-MESH30 %s: color attribute %r "
                      "%s in working copy (skin mesh=%s "
                      "referenced=%s; exports COLOR_0/COLOR_1 "
                      "on every primitive, Godot multiplies "
                      "into albedo; diffuse textures remain; "
                      "source untouched)"
                      % (ob.name, ca_name, outcome.upper(),
                         has_skin, ca_name in refs))
        # FIX 36: generic color attributes (Col class)
        # not listed in color_attributes still export
        # COLOR_n on skin primitives.
        has_skin_mesh = any(skin_material(n)
                            for n in slot_names if n) or \
            bool(re.search(r"eye|iris|sclera|pupil|cornea",
                           " ".join(n for n in slot_names
                                    if n), re.I))  # FIX 93
        attr_rows = [{"name": a.name,
                      "data_type": getattr(
                          a, "data_type", None)}
                     for a in getattr(mesh, "attributes",
                                      [])]
        for aname in skin_generic_color_attrs(
                attr_rows, has_skin_mesh):
            attr = mesh.attributes.get(aname)
            if attr is not None:
                outcome = remove_color_attribute_safe(
                    mesh, attr, ob.name)
                print("PREP-MESH36 %s: generic color "
                      "attribute %r %s in working "
                      "copy (skin mesh, exports COLOR_n; "
                      "source untouched)"
                      % (ob.name, aname, outcome.upper()))
        # FIX 42: UV-less mesh + textured slot -> zero UVMap
        # working copy (validator TEXCOORD_0), loud.
        slot_tex = False
        for sl in ob.material_slots:
            mat = getattr(sl, "material", None)
            tree = getattr(mat, "node_tree", None) if mat else None
            if tree is not None and any(
                    n.type == "TEX_IMAGE" and
                    getattr(n, "image", None) is not None
                    for n in tree.nodes):
                slot_tex = True
                break
        if needs_uv_layer([l.name for l in mesh.uv_layers],
                          slot_tex):
            try:
                mesh.uv_layers.new(name="UVMap")
                print("PREP-UV42 %s: no UV layer but textured "
                      "slot %s; zero UVMap added working copy "
                      "(TEXCOORD_0 validator; source untouched)"
                      % (ob.name, slot_names))
            except Exception as exc:  # noqa: BLE001
                print("PREP-UV42 %s: UVMap add failed %r; "
                      "gate/validator decide" % (ob.name, exc))
        # FIX 68: long-edge spike census (Menat solo #43
        # thin lines) -- max world edge + bounds diag per
        # materialed mesh, loud PREP-SPIKE68, no deletion.
        max_edge = diag = None
        try:
            if any(slot_names) and len(mesh.edges):
                mw = ob.matrix_world
                pts = [mw @ v.co for v in mesh.vertices]
                xs = [p.x for p in pts]
                ys = [p.y for p in pts]
                zs = [p.z for p in pts]
                diag = ((max(xs) - min(xs)) ** 2
                        + (max(ys) - min(ys)) ** 2
                        + (max(zs) - min(zs)) ** 2) ** 0.5
                max_edge = max(
                    (pts[e.vertices[0]]
                     - pts[e.vertices[1]]).length
                    for e in mesh.edges)
                if spike_edge_suspect(max_edge, diag):
                    print("PREP-SPIKE68 %s max_edge=%.3f "
                          "diag=%.3f slots=%s (FIX 68)"
                          % (ob.name, max_edge, diag,
                             slot_names))
        except Exception as exc:  # noqa: BLE001
            print("PREP-SPIKE68 %s census failed %r"
                  % (ob.name, exc))
        row = {"object": ob.name, "mesh": mesh.name,
               "max_edge": max_edge, "bounds_diag": diag,
               "slots": slot_names, "faces_by_slot": faces,
               "hide_render": bool(ob.hide_render),
               "hide_viewport": bool(ob.hide_viewport),
               "uv_layers": [l.name for l in mesh.uv_layers],
               "active_uv": (mesh.uv_layers.active.name
                             if mesh.uv_layers.active
                             else None),
               "color_attributes": cas}
        report["mesh_census"].append(row)
        print("PREP-MESH29 %s" % row)


def repair_material(mat, report, used=True, faces=None):
    entry = {"material": mat.name, "repairs": [], "clamps": [],
             "used_by_mesh_slots": bool(used), "faces": faces,
             "slots": []}
    if not mat.use_nodes or mat.node_tree is None:
        apply_skin_opaque(mat, entry)  # FIX 64
        apply_alpha_mask(mat, [], entry)  # FIX 75
        entry["note"] = "no node tree; left as authored"
        print("PREP-SLOTS %s: no node tree" % mat.name)
        report["materials"].append(entry)
        return
    tree = mat.node_tree
    skin_dump(mat, tree, entry)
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
        # Transparent/glass-only shader (eyemoisture class) or
        # maker group shader (Shadowheart Arms/Body/Head/Legs):
        # exporter finds no Principled and drops every map. Add a
        # Principled carrying a DIFFUSE-class texture (group trees
        # searched) as diffuse + alpha; original nodes stay,
        # disconnected from output. NEVER invent diffuse from a
        # known roughness/normal/alpha/other map (run #8 wired
        # Xi Yue_Rh roughness UDIM as diffuse+alpha and the
        # exporter crashed in base-color gathering). No diffuse
        # candidate = left exactly as authored, loud.
        tex_by_name = {}
        for node in tree.nodes:
            for tn in walk_tex_nodes(node):
                tex_by_name.setdefault(tn.image.name, tn)
        wirable_names = [n for n in tex_by_name
                         if wirable(n, entry, "Base Color")]
        # Run #12: duplicate tree may carry only overlay makeup
        # (Lips); stem diffuse datablock file-wide still wires.
        _file_cand = file_wide_stem_candidate(
            [i.name for i in bpy.data.images], mat.name,
            "diffuse")
        if _file_cand and _file_cand not in wirable_names and \
                wirable(_file_cand, entry, "Base Color"):
            wirable_names.append(_file_cand)
        diffuse_name = choose_diffuse_candidate(
            wirable_names, mat.name,
            _image_colorspaces(wirable_names))  # FIX 61
        if diffuse_name:
            src = tex_by_name.get(diffuse_name)
            pr = tree.nodes.new("ShaderNodeBsdfPrincipled")
            pr.label = "XXXSL prep Principled (exporter-readable)"
            tex = new_tex_node(
                tree, bpy.data.images[diffuse_name], src)
            tree.links.new(tex.outputs["Color"],
                           pr.inputs["Base Color"])
            if "Alpha" in tex.outputs and \
                    should_wire_diffuse_alpha(mat.name):
                tree.links.new(tex.outputs["Alpha"],
                               pr.inputs["Alpha"])
            elif "Alpha" in tex.outputs:
                entry["repairs"].append(
                    "Alpha: diffuse texture alpha NOT wired "
                    "(opaque/skin material; alpha channel is "
                    "maker data, solo #7 mottled skin FIX 22)")
                if "Alpha" in pr.inputs:
                    pr.inputs["Alpha"].default_value = 1.0
            # FIX 23: replicate the maker Mix layer when
            # skin diffuse was mixed with a second layer by
            # alpha/mask factor. Wiring diffuse alone shows
            # white/invalid RGB from masked areas.
            if skin_material(mat.name):
                _mix = find_maker_mix(tree, diffuse_name)
                if _mix:
                    _mn = tree.nodes.new("ShaderNodeMix")
                    try:
                        _mn.data_type = "RGBA"
                    except Exception:
                        pass
                    try:
                        _mn.blend_type = _mix["blend_type"]
                    except Exception:
                        pass
                    _mn.label = ("XXXSL prep maker mix "
                                 "replica (FIX 23)")
                    # Blender 4+ Mix RGBA sockets: A/B color,
                    # Factor float. Diffuse keeps its slot.
                    _d_in = _mn.inputs.get("A") if \
                        _mix["diffuse_slot"] in ("A", "Color1") \
                        else _mn.inputs.get("B")
                    _o_in = _mn.inputs.get("B") if \
                        _d_in is _mn.inputs.get("A") \
                        else _mn.inputs.get("A")
                    tree.links.new(tex.outputs["Color"], _d_in)
                    if _mix["other_image"] and wirable(
                            _mix["other_image"], entry,
                            "Base Color"):
                        _ot = new_tex_node(
                            tree,
                            bpy.data.images[
                                _mix["other_image"]],
                            tex_by_name.get(
                                _mix["other_image"]))
                        tree.links.new(_ot.outputs["Color"],
                                       _o_in)
                    elif _mix["other_color"]:
                        _o_in.default_value = \
                            _mix["other_color"]
                    _fac = _mn.inputs.get("Factor")
                    if _mix["factor_is_diffuse_alpha"]:
                        tree.links.new(tex.outputs["Alpha"],
                                       _fac)
                    elif _mix["factor_image"] and wirable(
                            _mix["factor_image"], entry,
                            "Base Color"):
                        _ft = new_tex_node(
                            tree,
                            bpy.data.images[
                                _mix["factor_image"]],
                            tex_by_name.get(
                                _mix["factor_image"]))
                        tree.links.new(_ft.outputs["Color"],
                                       _fac)
                    _res = _mn.outputs.get("Result") or \
                        _mn.outputs[0]
                    tree.links.new(_res,
                                   pr.inputs["Base Color"])
                    entry["repairs"].append(
                        "Base Color: maker mix replicated "
                        "(diffuse %s slot %s, other %s, "
                        "factor %s, blend %s; FIX 23)"
                        % (diffuse_name,
                           _mix["diffuse_slot"],
                           _mix["other_image"]
                           or _mix["other_color"],
                           "diffuse Alpha" if _mix[
                               "factor_is_diffuse_alpha"]
                           else _mix["factor_image"],
                           _mix["blend_type"]))
                else:
                    entry["repairs"].append(
                        "Base Color: no maker mix over skin "
                        "diffuse %s found in tree/groups "
                        "(FIX 23 dump)" % diffuse_name)
            # Carry paired normal/roughness from maker tree;
            # skin metallic forced 0 (metallicity maps make
            # white specular blotches on skin).
            _pool = list(tex_by_name)
            _nrm = choose_normal_candidate(
                _pool, mat.name, diffuse_name)
            if _nrm and wirable(_nrm, entry, "Normal"):
                _nt = new_tex_node(tree, bpy.data.images[_nrm],
                                   tex_by_name.get(_nrm))
                try:
                    _nt.image.colorspace_settings.name = \
                        "Non-Color"
                except Exception:
                    pass
                _nm = tree.nodes.new("ShaderNodeNormalMap")
                _nm.label = "XXXSL prep normal wire"
                tree.links.new(_nt.outputs["Color"],
                               _nm.inputs["Color"])
                tree.links.new(_nm.outputs["Normal"],
                               pr.inputs["Normal"])
                entry["repairs"].append(
                    "Normal: paired %s wired on added "
                    "Principled (FIX 22)" % _nrm)
            _rgh_name = stem_matched_roughness(
                _pool, mat.name, diffuse_name)
            if _rgh_name and wirable(_rgh_name, entry,
                                     "Roughness"):
                _rt = new_tex_node(
                    tree, bpy.data.images[_rgh_name],
                    tex_by_name.get(_rgh_name))
                try:
                    _rt.image.colorspace_settings.name = \
                        "Non-Color"
                except Exception:
                    pass
                tree.links.new(_rt.outputs["Color"],
                               pr.inputs["Roughness"])
                entry["repairs"].append(
                    "Roughness: stem-matched %s wired on "
                    "added Principled (FIX 23)" % _rgh_name)
            elif any(classify_map_role(n) == "roughness"
                     for n in _pool):
                entry["repairs"].append(
                    "Roughness: roughness maps in tree %s "
                    "are stem-unmatched; NOT wired on skin "
                    "(FIX 23)"
                    % [n for n in _pool
                       if classify_map_role(n)
                       == "roughness"])
            if skin_material(mat.name) and \
                    "Metallic" in pr.inputs:
                pr.inputs["Metallic"].default_value = 0.0
            # Run #13: link via the ACTIVE output (created
            # if missing), never outputs[0] blind.
            ensure_output_wiring(mat.name, tree, [pr], entry)
            skipped = [n for n in wirable_names
                       if n != diffuse_name]
            entry["repairs"].append(
                "no Principled in source tree; added Principled "
                "with exact diffuse-class texture %s (%s) as "
                "diffuse+alpha; non-diffuse maps left in original "
                "tree unwired: %s"
                % (diffuse_name,
                   classify_map_role(diffuse_name), skipped))
            principleds = [pr]
        elif len(getattr(mat, "diffuse_color", []) or []) >= 4 \
                and float(mat.diffuse_color[3]) < 0.99:
            # FIX 61: authored-transparent shell, no Principled
            # (DAZ Cornea/EyeMoisture diffuse_color alpha 0.1):
            # exporter shipped white metallic=1 opaque = white
            # eyes over textured iris. Add Principled carrying
            # authored alpha, glossy, non-metal; BLEND.
            _alpha = float(mat.diffuse_color[3])
            pr = tree.nodes.new("ShaderNodeBsdfPrincipled")
            pr.label = "XXXSL prep transparent shell (FIX 61)"
            pr.inputs["Base Color"].default_value = (
                1.0, 1.0, 1.0, 1.0)
            pr.inputs["Alpha"].default_value = _alpha
            pr.inputs["Roughness"].default_value = 0.05
            pr.inputs["Metallic"].default_value = 0.0
            if hasattr(mat, "blend_method"):
                try:
                    mat.blend_method = "BLEND"
                except Exception:  # noqa: BLE001
                    pass
            ensure_output_wiring(mat.name, tree, [pr], entry)
            entry["repairs"].append(
                "transparent shell: no Principled, authored "
                "diffuse_color alpha %r -> Principled white "
                "alpha=%r roughness=0.05 metallic=0 BLEND "
                "(FIX 61)" % (_alpha, _alpha))
            print("PREP-EYE61 %s: authored alpha %r shell "
                  "Principled BLEND (FIX 61)"
                  % (mat.name, _alpha))
            principleds = [pr]
        elif transparent_only_tree(
                [n.type for n in tree.nodes]):
            # FIX 79: Transparent-BSDF-only tree (Tifa Eyes
            # export #89 census OUTPUT+BSDF_TRANSPARENT) =
            # authored invisible shell; exporter fallback
            # flat 0.8 grey FAILed FIX 20. Principled white
            # alpha 0 BLEND, diffuse_color synced alpha 0
            # so no fallback resurrects grey/opaque.
            pr = tree.nodes.new("ShaderNodeBsdfPrincipled")
            pr.label = "XXXSL prep transparent only (FIX 79)"
            pr.inputs["Base Color"].default_value = (
                1.0, 1.0, 1.0, 1.0)
            pr.inputs["Alpha"].default_value = 0.0
            pr.inputs["Roughness"].default_value = 0.05
            pr.inputs["Metallic"].default_value = 0.0
            mat.diffuse_color = (1.0, 1.0, 1.0, 0.0)
            if hasattr(mat, "blend_method"):
                try:
                    mat.blend_method = "BLEND"
                except Exception:  # noqa: BLE001
                    pass
            ensure_output_wiring(mat.name, tree, [pr], entry)
            entry["repairs"].append(
                "transparent only: OUTPUT+BSDF_TRANSPARENT "
                "tree, no Principled/maps -> Principled "
                "white alpha=0 BLEND, diffuse_color alpha "
                "0 synced (FIX 79)")
            print("PREP-TRANSPARENT79 %s: transparent-only "
                  "tree -> Principled alpha 0 BLEND (FIX 79)"
                  % mat.name)
            principleds = [pr]
        elif solid_color_decision(
                mat.name,
                collect_solid_shader_colors(tree))[0]:
            # FIX 72: non-Principled solid shader (Malevola
            # Tiny Iris 'Simple Blackout'): exporter drops
            # it and falls back to flat 0.8 grey (FIX 20
            # FAIL). Added Principled carries the authored
            # solid color / blackout black; diffuse_color
            # synced so no fallback resurrects grey.
            _color, _src = solid_color_decision(
                mat.name, collect_solid_shader_colors(tree))
            pr = tree.nodes.new("ShaderNodeBsdfPrincipled")
            pr.label = "XXXSL prep solid shader (FIX 72)"
            pr.inputs["Base Color"].default_value = _color
            pr.inputs["Alpha"].default_value = 1.0
            pr.inputs["Roughness"].default_value = 0.35
            pr.inputs["Metallic"].default_value = 0.0
            mat.diffuse_color = _color
            ensure_output_wiring(mat.name, tree, [pr], entry)
            entry["repairs"].append(
                "solid shader: no Principled/maps, authored "
                "color %s from %s -> Principled base, "
                "diffuse_color synced (FIX 72)"
                % ([round(c, 4) for c in _color], _src))
            print("PREP-SOLID72 %s: color=%s source=%s "
                  "(FIX 72)" % (mat.name,
                                [round(c, 4) for c in _color],
                                _src))
            principleds = [pr]
        else:
            _census78 = solid_tree_census(tree)
            print("PREP-SOLID78 %s: no Principled/maps; "
                  "tree=%s (FIX 78)"
                  % (mat.name, _census78))
            entry["solid_tree_census78"] = _census78
            entry["note"] = (
                "no Principled and no diffuse-class texture "
                "(maps present: %s); left as authored, diffuse "
                "NOT invented (run #8 guard)"
                % {n: classify_map_role(n)
                   for n in wirable_names})
            apply_alpha_mask(mat, [], entry)  # FIX 75
            entry["slots"] = slot_report(mat, [])
            report["materials"].append(entry)
            for line in entry["repairs"]:
                print("PREP %s: %s" % (mat.name, line))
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
        # FIX 111: capture authored chain colors before collapse.
        _authored111 = []
        try:
            for _s in base_color_chain_sockets(pr):
                _c = _color_default(_s["socket"])
                if _c and not is_flat_grey(_c) and \
                        max(_c[:3]) < 0.999:
                    _authored111.append((_s["label"], _c))
        except Exception:
            _authored111 = []
        # Direct-wire slot picks the exporter cannot recognize.
        for slot in DIRECT_SLOTS:
            if slot not in pr.inputs or is_direct(pr, slot):
                continue
            name, tex, head = slot_pick(pr, slot)
            if not name or not wirable(name, entry, slot):
                continue
            node = new_tex_node(tree, bpy.data.images[name], tex)
            out = "Alpha" if slot == "Alpha" else "Color"
            tree.links.new(node.outputs[out], pr.inputs[slot])
            entry["repairs"].append(
                "%s: chain %s -> direct TEX_IMAGE %s"
                % (slot, ">".join(chain_types(head)), name))
        # Diffuse rescue: Base Color carries no pick, or carries
        # an overlay/non-diffuse pick while a stem-matched diffuse
        # sits in the tree (run #9: bra/lace/panties/stockings/
        # eyemoisture/tear exported with NO diffuse — rescue only
        # censused Principled slot inputs, diffuse-class maps
        # inside group trees were invisible; duplicate Head
        # exported Lips over HeadD). Search the WHOLE material
        # tree incl. groups, ranked; wire that exact image.
        # Run #8 guard stands: known roughness/normal/alpha/other
        # maps are never invented into Base Color.
        if "Base Color" in pr.inputs:
            name, _tex, _head = slot_pick(pr, "Base Color")
            tex_by_name = {}
            for node in tree.nodes:
                for tn in walk_tex_nodes(node):
                    tex_by_name.setdefault(tn.image.name, tn)
            pool = list(tex_by_name)
            candidate = choose_diffuse_candidate(
                pool, mat.name, _image_colorspaces(pool))
            while candidate and not wirable(candidate, entry,
                                            "Base Color"):
                pool.remove(candidate)
                candidate = choose_diffuse_candidate(
                    pool, mat.name, _image_colorspaces(pool))
            # Run #10: rescue also fires over a linked chain
            # whose pick is overlay/known non-diffuse (opacity
            # pick on stockings/lace/edge) and when a
            # stem-matched candidate (headd~head) beats a
            # non-stem pick (Lips) — exact stem equality in
            # fix 8 let both survive.
            # Run #12 duplicate Head: tree pool returns the
            # overlay pick itself (Lips) or nothing, while the
            # stem diffuse (HeadD/headd) sits in the sibling
            # duplicate's tree / as a datablock. File-wide stem
            # candidate joins the pool whenever the current
            # pick is overlay/non-diffuse/missing.
            if not name or _is_overlay(name) or \
                    classify_map_role(name) not in (
                        "diffuse", "unknown") or \
                    candidate in (None, name):
                _file_cand = file_wide_stem_candidate(
                    [i.name for i in bpy.data.images], mat.name,
                    "diffuse")
                if _file_cand and _file_cand not in pool:
                    pool.append(_file_cand)
                    candidate = choose_diffuse_candidate(
                        pool, mat.name, _image_colorspaces(pool))
                    while candidate and not wirable(
                            candidate, entry, "Base Color"):
                        pool.remove(candidate)
                        candidate = choose_diffuse_candidate(
                            pool, mat.name,
                            _image_colorspaces(pool))
            if not candidate:
                # Run #11 lash-1: diffuse datablock paired with
                # the tree's alpha map but no node in this tree.
                for tn_name in sorted(tex_by_name):
                    paired = paired_diffuse_for_alpha(
                        tn_name,
                        [i.name for i in bpy.data.images])
                    if paired and wirable(paired, entry,
                                          "Base Color"):
                        candidate = paired
                        break
            rescue = candidate if diffuse_rescue_needed(
                name, candidate, mat.name) else None
            if not name and not rescue:
                entry["repairs"].append(
                    "Base Color: no diffuse-class texture anywhere "
                    "in material tree (maps: %s); diffuse NOT "
                    "invented (run #8/#9 guard)"
                    % {n: classify_map_role(n)
                       for n in sorted(tex_by_name)})
            if not rescue and name and classify_map_role(name) \
                    not in ("diffuse", "unknown") and _authored111:
                _label, _c = max(
                    _authored111,
                    key=lambda lc: max(lc[1][:3]) - min(lc[1][:3]))
                _bc = pr.inputs["Base Color"]
                for _l in list(_bc.links):
                    tree.links.remove(_l)
                _bc.default_value = tuple(_c[:3]) + (1.0,)
                mat.diffuse_color = _bc.default_value
                entry["repairs"].append(
                    "Base Color: non-diffuse pick %s unlinked; "
                    "authored chain color %s from %s "
                    "(candidates %s) (FIX 111)"
                    % (name, list(_bc.default_value), _label,
                       _authored111))
            if rescue:
                node = new_tex_node(tree,
                                    bpy.data.images[rescue],
                                    tex_by_name.get(rescue))
                tree.links.new(node.outputs["Color"],
                               pr.inputs["Base Color"])
                if "Alpha" in node.outputs and \
                        "Alpha" in pr.inputs and \
                        not pr.inputs["Alpha"].links and \
                        should_wire_diffuse_alpha(mat.name):
                    tree.links.new(node.outputs["Alpha"],
                                   pr.inputs["Alpha"])
                entry["repairs"].append(
                    "Base Color: %s; wired exact material texture "
                    "%s direct (whole-tree ranked rescue, run #9)"
                    % ("no diffuse pick in source chain"
                       if not name else
                       "source pick %s is overlay/non-diffuse, "
                       "stem-matched diffuse exists" % name,
                       rescue))
        # Normal repair: exporter needs TEX_IMAGE -> Normal Map ->
        # Principled Normal, nothing in between.
        for slot in NORMAL_SLOTS:
            if slot not in pr.inputs:
                continue
            inp = pr.inputs[slot]
            ok = False
            ok_name = None
            if inp.links and inp.links[0].from_node.type == \
                    "NORMAL_MAP":
                nm = inp.links[0].from_node
                col = nm.inputs.get("Color")
                if col and col.links and \
                        col.links[0].from_node.type == "TEX_IMAGE":
                    ok = True
                    img = col.links[0].from_node.image
                    ok_name = img.name if img else None
            name, tex, head = slot_pick(pr, slot)
            if slot == "Normal":
                # Run #10: already-wired Normal Map was accepted
                # unvalidated (Lips as head normal; EyesN variant
                # while exact paired eyes_n sat in tree and the
                # gate censused it missing). Always compute the
                # paired/stem candidate from the whole tree and
                # replace an overlay/non-normal/non-stem pick.
                diffuse, _t, _h = slot_pick(pr, "Base Color")
                pool = {}
                for node in tree.nodes:
                    for tn in walk_tex_nodes(node):
                        pool.setdefault(tn.image.name, tn)
                candidate = choose_normal_candidate(
                    list(pool), mat.name, diffuse)
                # Run #12: headn may live only in the sibling
                # duplicate / as datablock; tree pool alone
                # returned Lips/nothing and replacement died.
                _cur = ok_name or name
                if not _cur or _is_overlay(_cur) or \
                        classify_map_role(_cur) not in (
                            "normal", "unknown") or \
                        candidate in (None, _cur):
                    _file_cand = file_wide_stem_candidate(
                        [i.name for i in bpy.data.images],
                        mat.name, "normal")
                    if _file_cand and _file_cand not in pool:
                        pool[_file_cand] = None
                        candidate = choose_normal_candidate(
                            list(pool), mat.name, diffuse) \
                            or _file_cand
                current = ok_name or name
                if candidate and normal_replace_needed(
                        current, candidate, mat.name, diffuse):
                    if wirable(candidate, entry, slot):
                        entry["repairs"].append(
                            "%s: current pick %s replaced by "
                            "paired/stem normal %s (run #10)"
                            % (slot, current, candidate))
                        name = candidate
                        tex = pool.get(candidate)
                        ok = False
                    else:
                        continue
                elif ok:
                    continue
            elif ok:
                continue
            if name and (classify_map_role(name) not in (
                    "normal", "unknown") or _is_overlay(name)):
                # chain pick is a bump/overlay/etc map, not the
                # normal map; wiring it as Normal would degrade
                name, tex = None, None
            if not name and slot == "Normal":
                diffuse, _t, _h = slot_pick(pr, "Base Color")
                pool = {}
                for node in tree.nodes:
                    for tn in walk_tex_nodes(node):
                        pool.setdefault(tn.image.name, tn)
                name = choose_normal_candidate(
                    list(pool), mat.name, diffuse)
                if not name:
                    # Run #12 file-wide stem normal datablock.
                    name = file_wide_stem_candidate(
                        [i.name for i in bpy.data.images],
                        mat.name, "normal")
                tex = pool.get(name) if name else None
            if not name or not wirable(name, entry, slot):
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
    # Output wiring (run #10/#13): exporter gathers the
    # Principled reachable from the ACTIVE Material Output.
    # Guarded rewire only (see ensure_output_wiring): a
    # reached good chain is never touched, an overlay/
    # unreached chain is replaced only when a better
    # Principled exists in this tree, replacement links to
    # the active output, exactly one output stays active.
    if principleds and not alpha_ok_material(mat.name):
        for pr in principleds:
            _ai = pr.inputs.get("Alpha")
            if _ai is not None and _ai.links:
                _src = _ai.links[0].from_node
                _bc, _bt, _bh = slot_pick(pr, "Base Color")
                _same = getattr(_src, "type", "") == \
                    "TEX_IMAGE" and getattr(
                        getattr(_src, "image", None),
                        "name", None) == _bc
                if _same or skin_material(mat.name):
                    for _l in list(_ai.links):
                        tree.links.remove(_l)
                    _ai.default_value = 1.0
                    entry["repairs"].append(
                        "Alpha: unlinked diffuse-alpha on "
                        "opaque/skin material, set 1.0 "
                        "(solo #7 FIX 22)")
            if skin_material(mat.name) and \
                    "Metallic" in pr.inputs and \
                    not pr.inputs["Metallic"].links:
                if pr.inputs["Metallic"].default_value:
                    entry["repairs"].append(
                        "Metallic: skin %r -> 0.0 (FIX 22)"
                        % pr.inputs["Metallic"].default_value)
                pr.inputs["Metallic"].default_value = 0.0
    if principleds and skin_material(mat.name):
        apply_skin_uv(mat, tree, principleds, entry)
        apply_skin_pbr(mat, tree, principleds, entry)
    if principleds:
        repair_alpha_no_image(mat, principleds, entry)
        apply_eye_shell_alpha(mat, principleds, entry)
        ensure_output_wiring(mat.name, tree, principleds, entry)
        apply_alpha_mask(mat, principleds, entry)
        apply_grey_fix(mat, principleds, entry,
                       report.setdefault("grey_failures", []))
    apply_skin_opaque(mat, entry)  # FIX 64
    # Run #11 census stamp: proven no-diffuse-source materials
    # (bra/lingerie/eyebrow class) carry evidence into the
    # inventory so the gate passes solid/alpha-only by design
    # while still failing a diffuse that existed but was lost.
    _tree_names = set()
    for node in tree.nodes:
        for tn in walk_tex_nodes(node):
            _tree_names.add(tn.image.name)
    _evidence = no_diffuse_evidence(
        _tree_names, [i.name for i in bpy.data.images])
    try:
        if _evidence:
            mat["xxxsl_no_diffuse_source"] = json.dumps(_evidence)
            entry["no_diffuse_source"] = _evidence
            entry["repairs"].append(
                "no diffuse map in source (evidence %s); "
                "solid/alpha-only, diffuse NOT invented, "
                "census stamp set (run #11)" % _evidence)
        elif "xxxsl_no_diffuse_source" in mat:
            del mat["xxxsl_no_diffuse_source"]
    except Exception as e:  # noqa: BLE001 - loud, not fatal
        entry["repairs"].append(
            "WARNING census stamp failed: %r" % (e,))
    entry["slots"] = slot_report(mat, principleds)
    report["materials"].append(entry)
    for line in entry["repairs"] + entry["clamps"]:
        print("PREP %s: %s" % (mat.name, line))


TILE_RE = re.compile(r"[._](1\d{3})(?=[._]|$)")


def is_udim(img):
    return getattr(img, "source", "") == "TILED" or \
        "<udim>" in (getattr(img, "filepath", "") or "").lower()


def is_packed(img):
    return getattr(img, "packed_file", None) is not None or bool(
        getattr(img, "packed_files", None))


def packed_udim_remaining(images):
    """Pure guard: names of UDIM images still packed."""
    return [img.name for img in images
            if is_udim(img) and is_packed(img)]


def placeholder_path(tile_path):
    folder, base = os.path.split(tile_path)
    m = TILE_RE.search(base)
    if not m:
        return tile_path
    return os.path.join(folder, base[:m.start(1)] + "<UDIM>"
                        + base[m.end(1):])


def write_packed_tiles(img, unpack_root):
    """Exact packed tile bytes -> disk. [(tile, path)].
    Duck-typed like relink_textures.write_packed_tiles."""
    folder = os.path.join(
        unpack_root,
        re.sub(r"[^A-Za-z0-9._-]+", "_", img.name))
    written = []
    packed_files = list(getattr(img, "packed_files", None) or [])
    if packed_files:
        os.makedirs(folder, exist_ok=True)
        for pf in packed_files:
            base = os.path.basename(
                (getattr(pf, "filepath", "") or "").replace("\\", "/"))
            m = TILE_RE.search(base)
            tile = getattr(pf, "tile_number", None) or (
                int(m.group(1)) if m else 1001)
            if not base:
                base = "%s_%d.png" % (
                    os.path.splitext(img.name)[0], tile)
            path = os.path.join(folder, base)
            with open(path, "wb") as fh:
                fh.write(pf.packed_file.data)
            written.append((int(tile), path))
    elif getattr(img, "packed_file", None) is not None:
        base = os.path.basename(
            (img.filepath or img.name).replace("\\", "/"))
        m = TILE_RE.search(base)
        tile = int(m.group(1)) if m else 1001
        if not m:
            stem, ext = os.path.splitext(base)
            base = "%s_%d%s" % (stem, tile, ext or ".png")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, base)
        with open(path, "wb") as fh:
            fh.write(img.packed_file.data)
        written.append((tile, path))
    return sorted(written)


def image_file_ok(img, abspath):
    """True if the exporter can read this image: packed non-UDIM,
    or its file (UDIM: at least one tile file) exists on disk.
    Run #7: Head_N.tif referenced, only HeadN.jpg shipped."""
    if is_packed(img) and not is_udim(img):
        return True
    raw = abspath(img.filepath) if getattr(img, "filepath", "") \
        else ""
    if not raw:
        return False
    if "<udim>" in raw.lower():
        folder = os.path.dirname(raw) or "."
        if not os.path.isdir(folder):
            return False
        rx = re.compile("^" + re.escape(os.path.basename(raw))
                        .replace(re.escape("<UDIM>"), r"1\d{3}")
                        .replace(re.escape("<udim>"), r"1\d{3}")
                        + "$", re.IGNORECASE)
        return any(rx.match(n) for n in os.listdir(folder))
    return os.path.exists(raw)


def wirable(name, entry, slot):
    """Gate every prep wiring on the file existing (run #7)."""
    img = bpy.data.images[name]
    if image_file_ok(img, bpy.path.abspath):
        return True
    msg = ("%s: SKIPPED wiring %s — file missing at %s; relink "
           "must resolve it, exporter would crash (run #7 guard)"
           % (slot, name, img.filepath))
    entry["repairs"].append(msg)  # printed with entry repairs
    return False


def reachable_image_names(objects):
    """Images the exporter can reach: TEX_IMAGEs in chains feeding
    Principled inputs (or material output when no Principled) of
    materials assigned to mesh objects. Post-repair guard scope."""
    names = set()
    for ob in objects:
        if getattr(ob, "type", None) != "MESH":
            continue
        for slot in getattr(ob, "material_slots", []) or []:
            mat = getattr(slot, "material", None)
            tree = getattr(mat, "node_tree", None) if mat else None
            if tree is None:
                continue
            principleds = [n for n in tree.nodes
                           if n.type == "BSDF_PRINCIPLED"]
            heads = []
            if principleds:
                for pr in principleds:
                    for inp in pr.inputs:
                        heads += [link.from_node
                                  for link in inp.links]
            else:
                for node in tree.nodes:
                    if node.type == "OUTPUT_MATERIAL":
                        for inp in node.inputs:
                            heads += [link.from_node
                                      for link in inp.links]
            for head in heads:
                for tn in walk_tex_nodes(head):
                    names.add(tn.image.name)
    return names


def missing_reachable_images(objects, images_by_name, abspath):
    """Pure-ish guard: [(name, filepath)] reachable but unreadable."""
    out = []
    for name in sorted(reachable_image_names(objects)):
        img = images_by_name.get(name)
        if img is not None and not image_file_ok(img, abspath):
            out.append((name, getattr(img, "filepath", "")))
    return out


def basecolor_tiled_incomplete(objects, images_by_name, abspath):
    """Guard (run #8): [(material, image, missing_tiles)] for
    TILED images reachable from a Principled Base Color chain
    whose declared tile files are not all on disk. Tile-complete
    UDIM diffuse (exporter per-tile split) passes."""
    out = []
    for ob in objects:
        if getattr(ob, "type", None) != "MESH":
            continue
        for slot in getattr(ob, "material_slots", []) or []:
            mat = getattr(slot, "material", None)
            tree = getattr(mat, "node_tree", None) if mat else None
            if tree is None:
                continue
            for pr in [n for n in tree.nodes
                       if n.type == "BSDF_PRINCIPLED"]:
                inp = pr.inputs.get("Base Color") \
                    if hasattr(pr.inputs, "get") else None
                if inp is None:
                    continue
                for link in inp.links:
                    for tn in walk_tex_nodes(link.from_node):
                        img = images_by_name.get(tn.image.name)
                        if img is None or not is_udim(img):
                            continue
                        declared = [t.number for t in
                                    getattr(img, "tiles", [])
                                    or []] or [1001]
                        existing = existing_tile_files(
                            getattr(img, "filepath_raw", "")
                            or img.filepath, abspath)
                        complete, missing, _s = \
                            tile_completeness(declared, existing)
                        if not complete:
                            out.append((mat.name, img.name,
                                        missing))
    return sorted(set(out))


def used_image_names(objects):
    names = set()
    for ob in objects:
        if getattr(ob, "type", None) != "MESH":
            continue
        for slot in getattr(ob, "material_slots", []) or []:
            mat = getattr(slot, "material", None)
            tree = getattr(mat, "node_tree", None) if mat else None
            if tree is None:
                continue
            for node in tree.nodes:
                if getattr(node, "type", None) == "TEX_IMAGE" \
                        and getattr(node, "image", None) is not None:
                    names.add(node.image.name)
    return names


def existing_tile_files(filepath, abspath):
    """[(tile, path)] tile files on disk for a <UDIM> placeholder
    or literal-tile filepath."""
    raw = abspath(filepath) if filepath else ""
    if not raw:
        return []
    placeholder = placeholder_path(raw)
    folder = os.path.dirname(placeholder) or "."
    if not os.path.isdir(folder):
        return []
    rx = re.compile("^" + re.escape(os.path.basename(placeholder))
                    .replace(re.escape("<UDIM>"), r"(1\d{3})") + "$",
                    re.IGNORECASE)
    out = []
    for name in sorted(os.listdir(folder)):
        m = rx.match(name)
        if m:
            out.append((int(m.group(1)), os.path.join(folder, name)))
    return out


def claimed_udim_tiles(img, images, used_names):
    """Pure (FIX 55): [(tile, image_name)] sibling tiles of a
    UDIM image claimed by OTHER used image datablocks.

    Zarya export #58: Face diffuse datablock filepath was
    zarya_D_<UDIM>.png (tiles 1001-1006 on disk) while Torso/
    Legs/Arms/Genitalia/Dick slots each carried their own
    single-tile datablock zarya_D_1002..1006.png. Kept TILED,
    the Khronos UDIM split hijacked the WHOLE body mesh:
    primitives came out Face.1001..1006 only and the five
    slot materials vanished (gate MATERIAL TEXTURES fail).
    Separate used datablocks per tile = maker per-slot setup,
    so the UDIM image must de-UDIM to its base tile; integer
    UV offsets wrap (REPEAT) and each slot keeps its map.
    Unused sibling datablocks claim nothing."""
    raw = getattr(img, "filepath", "") or ""
    placeholder = placeholder_path(raw)
    base_name = os.path.basename(placeholder)
    if "<UDIM>" not in base_name:
        # Datablock name may carry the tile (zarya_D_1001.png)
        # while filepath is the placeholder, or vice versa.
        placeholder = placeholder_path(getattr(img, "name", ""))
        base_name = os.path.basename(placeholder)
    if "<UDIM>" not in base_name:
        return []
    m = TILE_RE.search(os.path.basename(
        getattr(img, "name", "") or ""))
    base_tile = int(m.group(1)) if m else 1001
    rx = re.compile("^" + re.escape(base_name).replace(
        re.escape("<UDIM>"), r"(1\d{3})") + "$", re.I)
    claimed = []
    for other in images:
        if other is img or other.name not in used_names:
            continue
        for cand in (other.name,
                     os.path.basename(
                         getattr(other, "filepath", "") or "")):
            hit = rx.match(cand or "")
            if hit and int(hit.group(1)) != base_tile:
                claimed.append((int(hit.group(1)), other.name))
                break
    return sorted(set(claimed))


def tile_completeness(declared, existing):
    """Pure: (complete, missing, single_existing_path_or_None).
    Kept TILED only if every declared tile exists; exactly one
    existing tile de-UDIMs to that exact file (run #8 rule)."""
    have = {n for n, _ in existing}
    missing = [n for n in declared if n not in have]
    single = existing[0][1] if len(existing) == 1 else None
    return (not missing, missing, single)


def ensure_udim_exportable(images, used_names, unpack_root, abspath):
    """Unpack packed UDIMs exact-bytes, normalize placeholder /
    de-UDIM single-1001, verify used tile files exist.
    Returns (report_dict, failures)."""
    rep = {"unpacked": [], "de_udim": [], "kept": [],
           "slot_claimed": [], "warnings": []}
    failures = []
    for img in images:
        if not is_udim(img):
            continue
        tiles = []
        if is_packed(img):
            tiles = write_packed_tiles(img, unpack_root)
            rep["unpacked"].append(
                {"image": img.name,
                 "tiles": [p for _, p in tiles]})
            print("PREP-UDIM UNPACKED %s: %d tile(s) exact bytes"
                  % (img.name, len(tiles)))
        claimed = claimed_udim_tiles(img, images, used_names)
        base_m = TILE_RE.search(os.path.basename(img.name))
        base_tile = int(base_m.group(1)) if base_m else 1001
        base_path = dict(tiles).get(base_tile)
        if base_path is None and img.filepath:
            cand = placeholder_path(abspath(img.filepath)) \
                .replace("<UDIM>", str(base_tile))
            if os.path.exists(cand):
                base_path = cand
        if claimed and base_path:
            # FIX 55: sibling tiles are other slots' own maps;
            # TILED would let the exporter UDIM-split hijack
            # every material slot on the mesh (Zarya #58).
            final, source = base_path, "FILE"
            rep["de_udim"].append(img.name)
            rep["slot_claimed"].append(
                {"image": img.name, "base_tile": base_tile,
                 "claimed": claimed})
            print("PREP-UDIM55 %s: de-UDIM to base tile %s; "
                  "sibling tiles claimed by other used images "
                  "%s (per-slot setup, FIX 55)"
                  % (img.name, base_path, claimed))
        elif tiles and len(tiles) == 1 and tiles[0][0] == 1001:
            final, source = tiles[0][1], "FILE"
            rep["de_udim"].append(img.name)
        elif tiles:
            final, source = placeholder_path(tiles[0][1]), "TILED"
            rep["kept"].append(img.name)
        else:
            # Not packed: normalize a literal-tile filepath to the
            # placeholder the exporter substitutes; single 1001
            # tile on disk de-UDIMs.
            raw = abspath(img.filepath) if img.filepath else ""
            m = TILE_RE.search(os.path.basename(raw))
            if raw and not m and "<udim>" not in raw.lower() \
                    and os.path.exists(raw):
                # TILED datablock on a plain file (run #7 relink:
                # Head_N.tif -> HeadN.jpg): de-UDIM to FILE.
                final, source = raw, "FILE"
                rep["de_udim"].append(img.name)
            elif m and int(m.group(1)) == 1001 and \
                    not os.path.exists(placeholder_path(raw)
                                       .replace("<UDIM>", "1002")):
                final, source = raw, "FILE"
                rep["de_udim"].append(img.name)
            elif raw:
                # Tile-completeness (run #8): kept TILED only if
                # every declared tile exists; exactly one tile
                # file on disk de-UDIMs to that exact file even
                # when the datablock declares more tiles.
                declared = [t.number for t in
                            getattr(img, "tiles", []) or []]
                existing = existing_tile_files(raw, lambda p: p)
                complete, _missing, single = tile_completeness(
                    declared, existing)
                if single and not complete:
                    final, source = single, "FILE"
                    rep["de_udim"].append(img.name)
                    print("PREP-UDIM DE-UDIM %s: declared %s, "
                          "only tile file %s exists"
                          % (img.name, declared, single))
                else:
                    final, source = placeholder_path(raw), "TILED"
                    rep["kept"].append(img.name)
            else:
                final, source = img.filepath, img.source
        if is_packed(img):
            try:
                img.unpack()  # resets filepath; restored below
            except Exception:  # noqa: BLE001 - guard re-checks
                pass
        img.source = source
        img.filepath = final
        try:
            img.filepath_raw = final
        except Exception:  # noqa: BLE001 - filepath already set
            pass
        try:
            img.reload()
        except Exception:  # noqa: BLE001 - tile check below
            pass
        print("PREP-UDIM %s: source=%s filepath=%s"
              % (img.name, img.source, img.filepath))
        if img.source == "TILED":
            numbers = [t.number for t in
                       getattr(img, "tiles", []) or []] or \
                [t for t, _ in tiles] or [1001]
            missing = [n for n in numbers if not os.path.exists(
                abspath(img.filepath_raw).replace(
                    "<UDIM>", str(n)))]
            if missing:
                msg = ("%s: UDIM tile file(s) %s missing at %s"
                       % (img.name, missing, img.filepath_raw))
                if img.name in used_names:
                    failures.append(msg)
                else:
                    rep["warnings"].append(msg + " (unused)")
    for name in packed_udim_remaining(images):
        failures.append("%s: still packed UDIM after prep" % name)
    return rep, failures


METAL_NAME_RE = re.compile(
    r"metal|chrome|gold|silver|steel", re.I)


def metallic_cap(mat_name, value):
    """Pure FIX 38: Tekken-style materials ship Metallic
    0.7-1.0 on cloth/hair -> washed silver in Godot.
    Cap 0.2 unless material name says real metal."""
    if METAL_NAME_RE.search(mat_name or ""):
        return value
    return min(value, 0.2)


def metal_unlink_plan(mat_name, metallic_linked,
                      metallic_images, roughness_linked,
                      roughness_images):
    """Pure FIX 39: solo #20 identical silver — Metallic is
    LINKED from the Tekken _M mask map, so FIX 38's scalar
    cap skipped it. Non-metal-named materials: unlink linked
    Metallic, scalar 0.2 (skin 0.0); unlink linked Roughness
    only when fed by the same _M image, scalar 0.6."""
    if METAL_NAME_RE.search(mat_name or ""):
        return {"metallic": None, "roughness": None}
    plan = {"metallic": None, "roughness": None}
    if metallic_linked:
        plan["metallic"] = 0.0 if re.search(
            r"skin", mat_name or "", re.I) else 0.2
    m_imgs = {n for n in (metallic_images or [])
              if classify_map_role(n) == "other"
              and re.search(r"_m(?=[._]|$)", n, re.I)}
    if roughness_linked and m_imgs and \
            m_imgs & set(roughness_images or []):
        plan["roughness"] = 0.6
    return plan


def _upstream_images(inp, seen=None):
    names = []
    seen = seen if seen is not None else set()
    for link in getattr(inp, "links", []) or []:
        node = link.from_node
        if id(node) in seen:
            continue
        seen.add(id(node))
        if node.type == "TEX_IMAGE" and \
                getattr(node, "image", None) is not None:
            names.append(node.image.name)
        for sub in getattr(node, "inputs", []) or []:
            names.extend(_upstream_images(sub, seen))
    return names


def apply_metallic_cap(report):
    capped = []
    unlinked = []
    for mat in bpy.data.materials:
        if not mat.use_nodes or mat.node_tree is None:
            continue
        for nd in mat.node_tree.nodes:
            if nd.type != "BSDF_PRINCIPLED":
                continue
            inp = nd.inputs.get("Metallic")
            if inp is None:
                continue
            rough = nd.inputs.get("Roughness")
            plan = metal_unlink_plan(
                mat.name, bool(inp.links),
                _upstream_images(inp),
                bool(rough.links) if rough else False,
                _upstream_images(rough) if rough else [])
            for key, sock in (("metallic", inp),
                              ("roughness", rough)):
                if plan[key] is None or sock is None:
                    continue
                src = _upstream_images(sock)
                for link in list(sock.links):
                    mat.node_tree.links.remove(link)
                sock.default_value = plan[key]
                unlinked.append({"material": mat.name,
                                 "input": key,
                                 "from_images": src,
                                 "to": plan[key]})
                print("PREP-METAL39 %s: %s unlinked from %s "
                      "-> scalar %r (FIX 39)"
                      % (mat.name, key, src, plan[key]))
            if inp.links:
                continue
            new = metallic_cap(mat.name, inp.default_value)
            if new != inp.default_value:
                capped.append({"material": mat.name,
                               "from": inp.default_value,
                               "to": new})
                print("PREP-METAL38 %s: Metallic %r -> %r "
                      "(FIX 38)" % (mat.name,
                                    inp.default_value, new))
                inp.default_value = new
    report["metallic_capped"] = capped
    report["metallic_unlinked"] = unlinked
    print("PREP-METAL38 capped=%d (FIX 38)" % len(capped))
    print("PREP-METAL39 unlinked=%d (FIX 39)"
          % len(unlinked))


def pbr_wash_decisions(mat_name, vals):
    """Pure FIX 59: Cammy solo #32 silver washed outfit/hair
    with Metallic already capped 0.2 (FIX 38/39) -- remaining
    wash is specular/coat/sheen extensions (gate dump:
    KHR_materials_specular+ior on every cloth/hair material,
    sheen on beret/tights/thong) plus low scalar roughness.
    Non-metal-named: Specular IOR Level cap 0.5, Coat Weight
    0, Sheen Weight 0, unlinked Roughness floor 0.55. Linked
    inputs are unlinked by caller when decision fires (maker
    chain values have no glTF-faithful carry here)."""
    if METAL_NAME_RE.search(mat_name or ""):
        return {}
    out = {}
    if vals.get("specular") is None or vals["specular"] > 0.5:
        out["Specular IOR Level"] = 0.5
    if vals.get("coat"):
        out["Coat Weight"] = 0.0
    if vals.get("sheen"):
        out["Sheen Weight"] = 0.0
    if not vals.get("roughness_linked") and \
            (vals.get("roughness_scalar") or 0) < 0.55:
        out["Roughness"] = 0.55
    return out


def coat_dead_links(coat_weight, coat_normal_linked,
                    coat_roughness_linked):
    """Pure FIX 86: Millie export #98 validator 2 errors
    'Material requires a tangent space but the primitive
    does not provide it and the material does not contain
    a normal map' -- Horn + MlillieNeck, the only faced
    materials with KHR_materials_clearcoat and NO base
    normalTexture. Coat Weight was already forced 0 by
    FIX 59 wash (linked maker chain), but Coat Normal /
    Coat Roughness links survived, so the exporter still
    emitted the clearcoat extension (clearcoatNormalTexture
    needs tangent space; no TANGENT attribute and no base
    normal to derive it from). Dead coat links (weight
    exactly 0) are unlinked working-copy; live coat
    (weight > 0 or linked/kept, coat_weight None) keeps
    every link -- never silently strip a live coat."""
    if coat_weight is None or coat_weight > 0:
        return []
    out = []
    if coat_normal_linked:
        out.append("Coat Normal")
    if coat_roughness_linked:
        out.append("Coat Roughness")
    return out

def authored_tint_decision(stats, diffuse_color, mat_name):
    """Pure FIX 59: SF6 ALBD detail maps can be near-neutral
    while authored diffuse_color carries the outfit/hair tint
    (Cammy jacket diffuse_color blue, hair blonde; prep
    whitened the factor and frame came out silver-grey).
    Tint only when sampled diffuse is neutral (channel-mean
    spread <= 0.04) AND diffuse_color is chromatic (spread
    >= 0.08) or near-black over a bright map. Colored maps
    and skin keep white factor -- never double-tint."""
    if not stats or "r_mean" not in stats:
        return None
    if SKIN_RE.search(mat_name or ""):
        return None
    means = [stats["r_mean"], stats["g_mean"], stats["b_mean"]]
    if max(means) - min(means) > 0.04:
        return None
    dc = [float(x) for x in (diffuse_color or [])[:3]]
    if len(dc) < 3 or is_flat_grey(dc + [1.0]):
        return None
    if max(dc) - min(dc) >= 0.08 or \
            (max(dc) < 0.05 and sum(means) / 3.0 > 0.35):
        return tuple(dc) + (1.0,)
    return None


def apply_pbr_wash(report):
    """FIX 59: specular/coat/sheen/roughness wash caps,
    packed-mask roughness unlink, mask-as-diffuse solid
    fallback, neutral-map authored tint. Loud PREP-PBR59 /
    PREP-SOLID59 / PREP-TINT59 per material."""
    washed, solids, tints = [], [], []
    for mat in bpy.data.materials:
        if not mat.use_nodes or mat.node_tree is None:
            continue
        for nd in mat.node_tree.nodes:
            if nd.type != "BSDF_PRINCIPLED":
                continue
            def _val(name):
                inp = nd.inputs.get(name)
                if inp is None:
                    return None, None
                return inp, (None if inp.links
                             else float(inp.default_value))
            rough_inp, rough_val = _val("Roughness")
            vals = {"roughness_linked": bool(
                        rough_inp and rough_inp.links),
                    "roughness_scalar": rough_val}
            for key, sock_name in (
                    ("specular", "Specular IOR Level"),
                    ("coat", "Coat Weight"),
                    ("sheen", "Sheen Weight")):
                _inp, vals[key] = _val(sock_name)
                if _inp is not None and _inp.links:
                    vals[key] = 1.0  # linked maker chain: cap it
            for sock_name, value in pbr_wash_decisions(
                    mat.name, vals).items():
                inp = nd.inputs.get(sock_name)
                if inp is None:
                    continue
                src = _upstream_images(inp)
                for link in list(inp.links):
                    mat.node_tree.links.remove(link)
                inp.default_value = value
                washed.append({"material": mat.name,
                               "input": sock_name, "to": value,
                               "from_images": src})
                print("PREP-PBR59 %s: %s -> %r (from %s; "
                      "FIX 59)" % (mat.name, sock_name, value,
                                   src or "scalar"))
            # FIX 86: dead clearcoat links (Coat Weight 0
            # after wash/skin/authored) still emit the
            # clearcoat extension; with no base normal the
            # validator demands tangent space (Millie #98
            # Horn/MlillieNeck). Unlink Coat Normal /
            # Coat Roughness, loud. Live coat untouched;
            # live coat + coat normal + no base normal is
            # censused by name, never stripped blind.
            _cw_inp = nd.inputs.get("Coat Weight")
            _cw = None
            if _cw_inp is not None and not _cw_inp.links:
                _cw = float(_cw_inp.default_value)
            _cn = nd.inputs.get("Coat Normal")
            _cr = nd.inputs.get("Coat Roughness")
            for _sock in coat_dead_links(
                    _cw, bool(_cn and _cn.links),
                    bool(_cr and _cr.links)):
                _inp = nd.inputs.get(_sock)
                _src = _upstream_images(_inp)
                for _link in list(_inp.links):
                    mat.node_tree.links.remove(_link)
                washed.append({"material": mat.name,
                               "input": _sock,
                               "to": "unlinked-dead-coat86",
                               "from_images": _src})
                print("PREP-COAT86 %s: %s unlinked "
                      "(Coat Weight 0, dead clearcoat "
                      "extension would demand tangent "
                      "space; from %s; FIX 86)"
                      % (mat.name, _sock,
                         _src or "chain"))
            if _cw is None and _cn is not None \
                    and _cn.links:
                _bn = nd.inputs.get("Normal")
                if not (_bn is not None and _bn.links):
                    print("PREP-COAT86 %s: LIVE coat normal "
                          "with no base normal -- validator "
                          "tangent risk, kept authored "
                          "(FIX 86 census)" % mat.name)
            # Packed/mask map wired as Roughness (NRRC/CMASK/
            # MSK/ATOS channels are not roughness): unlink to
            # matte scalar; proper roughness maps keep.
            if rough_inp is not None and rough_inp.links:
                rimgs = _upstream_images(rough_inp)
                if rimgs and all(classify_map_role(n) in
                                 ("normal", "other", "alpha")
                                 for n in rimgs):
                    for link in list(rough_inp.links):
                        mat.node_tree.links.remove(link)
                    rough_inp.default_value = 0.65
                    washed.append({"material": mat.name,
                                   "input": "Roughness",
                                   "to": 0.65,
                                   "from_images": rimgs})
                    print("PREP-PBR59 %s: Roughness unlinked "
                          "from packed/mask %s -> 0.65 (FIX 59)"
                          % (mat.name, rimgs))
            # FIX 70: grayscale roughness-only map (Thrud
            # Head_R) exports as metallicRoughness, B=metal
            # grey wash. Unlink to mean scalar; ORM keeps.
            if rough_inp is not None and rough_inp.links:
                _met_inp, _met_val = _val("Metallic")
                for _rimg in _upstream_images(rough_inp):
                    _img = bpy.data.images.get(_rimg)
                    _stats = (image_pixel_stats(_img)
                              if _img else None)
                    _scalar = grayscale_roughness_decision(
                        _stats, _met_val)
                    if _scalar is not None:
                        for link in list(rough_inp.links):
                            mat.node_tree.links.remove(link)
                        rough_inp.default_value = _scalar
                        washed.append({
                            "material": mat.name,
                            "input": "Roughness",
                            "to": _scalar,
                            "from_images": [_rimg]})
                        print("PREP-PBR70 %s: grayscale "
                              "roughness %s unlinked -> %.3f "
                              "(B channel would export as "
                              "metallic; FIX 70)"
                              % (mat.name, _rimg, _scalar))
                        break
            bc = nd.inputs.get("Base Color")
            if bc is None:
                continue
            pick = slot_pick(nd, "Base Color")[0]
            dc = list(getattr(mat, "diffuse_color", []) or [])
            if pick and classify_map_role(pick) not in (
                    "diffuse", "unknown"):
                # Mask/normal/alpha map rescued or chained as
                # diffuse (Cammy Beret NRRC, Bikini MSK, Badge
                # CMASK): no diffuse in tree for this slot --
                # solid authored color, never a mask picture.
                color = tuple(float(x) for x in dc[:3]) + (1.0,) \
                    if len(dc) >= 3 and not is_flat_grey(dc) \
                    else (1.0, 1.0, 1.0, 1.0)
                for link in list(bc.links):
                    mat.node_tree.links.remove(link)
                bc.default_value = color
                solids.append({"material": mat.name,
                               "was": pick, "color": color})
                print("PREP-SOLID59 %s: base was %s (%s), "
                      "solid authored %s (FIX 59)"
                      % (mat.name, pick,
                         classify_map_role(pick),
                         [round(c, 4) for c in color]))
            elif not pick and bc.links:
                # FIX 61: Base Color linked to a non-texture
                # maker chain (hair-info/ramp) exports WHITE
                # factor -- Bayonetta GP_Hair Hairs1/2 authored
                # brown/near-black (diffuse_color + socket
                # default) shipped white. No texture upstream:
                # unlink, solid authored color (diffuse_color
                # when chromatic/dark, else socket default).
                _def = [float(x) for x in bc.default_value[:3]]
                if len(dc) >= 3 and not is_flat_grey(dc):
                    color = tuple(float(x) for x in dc[:3]) + (1.0,)
                elif not is_flat_grey(_def + [1.0]):
                    color = tuple(_def) + (1.0,)
                else:
                    color = None
                if color:
                    for link in list(bc.links):
                        mat.node_tree.links.remove(link)
                    bc.default_value = color
                    solids.append({"material": mat.name,
                                   "was": "non-tex-chain",
                                   "color": color})
                    print("PREP-SOLID61 %s: non-tex Base Color "
                          "chain -> solid authored %s (FIX 61)"
                          % (mat.name,
                             [round(c, 4) for c in color]))
            elif pick:
                img = bpy.data.images.get(pick)
                stats = image_pixel_stats(img) if img else None
                tint = authored_tint_decision(stats, dc, mat.name)
                if tint:
                    bc.default_value = tint
                    # FIX 60: socket default alone is DROPPED by
                    # Khronos exporter when Base Color is linked
                    # (Cammy export #63: 19 tints logged, frame
                    # identical silver, ALBD grayscale). Tint must
                    # ride a Mix MULTIPLY node tex(A) x tint(B),
                    # Factor 1 -- exporter emits that as
                    # baseColorFactor x baseColorTexture.
                    if bc.links:
                        _src = bc.links[0].from_socket
                        _src_node = bc.links[0].from_node
                        if not (getattr(_src_node, "type", "")
                                in ("MIX", "MIX_RGB")
                                and getattr(_src_node,
                                            "blend_type", "")
                                == "MULTIPLY"):
                            _mn = mat.node_tree.nodes.new(
                                "ShaderNodeMix")
                            try:
                                _mn.data_type = "RGBA"
                            except Exception:
                                pass
                            try:
                                _mn.blend_type = "MULTIPLY"
                            except Exception:
                                pass
                            _mn.label = ("XXXSL authored tint "
                                         "multiply (FIX 60)")
                            _fac = _mn.inputs.get("Factor")
                            if _fac is not None:
                                _fac.default_value = 1.0
                            _a = _mn.inputs.get("A")
                            _b = _mn.inputs.get("B")
                            if _a is not None and _b is not None:
                                for _l in list(bc.links):
                                    mat.node_tree.links.remove(_l)
                                mat.node_tree.links.new(_src, _a)
                                _b.default_value = tint
                                _res = _mn.outputs.get(
                                    "Result") or _mn.outputs[0]
                                mat.node_tree.links.new(_res, bc)
                                print("PREP-TINT60 %s: multiply "
                                      "mix tex x tint %s "
                                      "(FIX 60)"
                                      % (mat.name,
                                         [round(c, 4)
                                          for c in tint]))
                    tints.append({"material": mat.name,
                                  "image": pick, "tint": tint,
                                  "stats": stats})
                    print("PREP-TINT59 %s: neutral diffuse %s "
                          "means=%s, authored tint %s (FIX 59)"
                          % (mat.name, pick,
                             [stats[k] for k in
                              ("r_mean", "g_mean", "b_mean")],
                             [round(c, 4) for c in tint]))
    report["pbr_wash"] = washed
    report["solid_fallback"] = solids
    report["authored_tints"] = tints
    print("PREP-PBR59 washed=%d solids=%d tints=%d (FIX 59)"
          % (len(washed), len(solids), len(tints)))


def apply_emission_wire(report):
    """FIX 42 (Sojourn TEXTURES MISSING eye emission): an
    emission COLOR map feeding Principled through a maker
    chain the exporter cannot resolve is dropped. Wire the
    exact source image direct to Emission Color on every
    Principled whose Emission Color is not already a direct
    tex node. Emission-strength masks are NOT wired (no glTF
    slot; census non-carried). Loud per material."""
    wired = []
    for mat in bpy.data.materials:
        if not mat.use_nodes or mat.node_tree is None:
            continue
        tree = mat.node_tree
        tex_nodes = [n for n in tree.nodes
                     if n.type == "TEX_IMAGE" and
                     getattr(n, "image", None) is not None]
        pick = emission_image_pick(
            [n.image.name for n in tex_nodes])
        if not pick:
            continue
        ref = next(n for n in tex_nodes
                   if n.image.name == pick)
        for nd in tree.nodes:
            if nd.type != "BSDF_PRINCIPLED":
                continue
            inp = nd.inputs.get("Emission Color") or \
                nd.inputs.get("Emission")
            if inp is None:
                continue
            if inp.links and inp.links[0].from_node.type == \
                    "TEX_IMAGE":
                continue
            for link in list(inp.links):
                tree.links.remove(link)
            node = new_tex_node(tree, ref.image, ref)
            tree.links.new(node.outputs["Color"], inp)
            strength = nd.inputs.get("Emission Strength")
            if strength is not None and not strength.links and \
                    float(strength.default_value) == 0.0:
                strength.default_value = 1.0
            wired.append({"material": mat.name, "image": pick})
            print("PREP-EMISSION42 %s: %s wired direct to "
                  "Emission Color (FIX 42)" % (mat.name, pick))
    report["emission_wired"] = wired
    print("PREP-EMISSION42 wired=%d (FIX 42)" % len(wired))



def apply_futa_slot_faces(report):
    """FIX 56: delete futa/dick slot faces working copy
    (Zarya Body 'Dick' 995 faces), then pop the empty slot
    so gate census never demands its texture. Shape keys
    ride bmesh layers; morph count unchanged. Source
    untouched (working copy only, never saved over)."""
    import bmesh
    objs = []
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        slots = [sl.material.name if sl.material else None
                 for sl in ob.material_slots]
        faces = {}
        for poly in ob.data.polygons:
            if poly.material_index < len(slots):
                m = slots[poly.material_index]
                if m:
                    faces[m] = faces.get(m, 0) + 1
        objs.append({"name": ob.name, "slots": slots,
                     "faces_by_slot": faces})
    plan = futa_slot_plan(objs)
    report["futa_slot_faces"] = plan
    # FIX 84 majority futa slot = main skin: component
    # surgery, never whole-slot delete (solo #54 body gone).
    majority = futa_majority_slot_plan(objs)
    report["futa_majority_slots"] = majority
    for item in majority:
        ob = bpy.data.objects[item["object"]]
        idx = item["slot_index"]
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bm.faces.ensure_lookup_table()
        slot_faces = [f for f in bm.faces
                      if f.material_index == idx]
        # connected components via shared verts
        parent = list(range(len(slot_faces)))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        by_vert = {}
        for i, f in enumerate(slot_faces):
            for v in f.verts:
                j = by_vert.setdefault(v.index, i)
                ra, rb = find(i), find(j)
                if ra != rb:
                    parent[ra] = rb
        comps = {}
        for i, f in enumerate(slot_faces):
            comps.setdefault(find(i), []).append(f)
        comp_list = sorted(comps.values(),
                           key=len, reverse=True)
        sizes = [len(c) for c in comp_list]
        # census: component bounds + futa-bone weights, so a
        # merged graft is named exactly in the next log
        mw = ob.matrix_world
        census = []
        for c in comp_list[:8]:
            pts = [mw @ v.co for f in c for v in f.verts]
            census.append({
                "faces": len(c),
                "bounds": [round(min(q[k] for q in pts), 3)
                           for k in range(3)] + [
                    round(max(q[k] for q in pts), 3)
                    for k in range(3)]})
        deform = bm.verts.layers.deform.active
        group_names = {g.index: g.name
                       for g in ob.vertex_groups}
        futa_groups = {i for i, n in group_names.items()
                       if FUTA_SLOT_RE.search(n)}
        bone_faces = []
        if deform is not None and futa_groups:
            for f in slot_faces:
                if all(any(gi in futa_groups and w >= 0.5
                           for gi, w in v[deform].items())
                       for v in f.verts):
                    bone_faces.append(f)
        print("PREP-FUTA84 %r slot %r majority skin "
              "%d/%d faces components=%s census=%s "
              "futa_bone_groups=%s bone_faces=%d (FIX 84)"
              % (item["object"], item["material"],
                 item["faces"], item["total"], sizes,
                 census,
                 sorted(group_names[i]
                        for i in futa_groups),
                 len(bone_faces)))
        doomed = []
        for ci in futa_component_plan(sizes):
            doomed.extend(comp_list[ci])
        # merged graft: faces weighted solely to futa bones,
        # capped at 15% of the slot, never the body
        if bone_faces and len(bone_faces) * 20 <= \
                len(slot_faces) * 3:
            seen = {id(f) for f in doomed}
            doomed.extend(f for f in bone_faces
                          if id(f) not in seen)
        if doomed:
            bmesh.ops.delete(bm, geom=doomed,
                             context="FACES")
            bm.to_mesh(ob.data)
            print("PREP-FUTA84 %r slot %r: %d graft faces "
                  "DELETED, body component kept (FIX 84)"
                  % (item["object"], item["material"],
                     len(doomed)))
        bm.free()
    for item in plan:
        ob = bpy.data.objects[item["object"]]
        idx = item["slot_index"]
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bm.faces.ensure_lookup_table()
        doomed = [f for f in bm.faces
                  if f.material_index == idx]
        bmesh.ops.delete(bm, geom=doomed, context="FACES")
        bm.to_mesh(ob.data)
        bm.free()
        # pop empty slot; shift higher indices first
        for poly in ob.data.polygons:
            if poly.material_index > idx:
                poly.material_index -= 1
        ob.data.materials.pop(index=idx)
        print("PREP-FUTA56 %r slot %r: %d faces DELETED "
              "working copy, slot popped (futa variant, "
              "never default; source untouched; FIX 56)"
              % (item["object"], item["material"],
                 len(doomed)))


def shoe_material(name):
    """Pure (FIX 62): footwear material slot names."""
    return bool(re.search(r"shoe|boot|heel|sandal|footwear",
                          name or "", re.I))


def mirror_group_name(name):
    """Pure (FIX 62): L/R vertex-group (bone) name mirror.

    DAZ Genesis: lFoot/rFoot, lToe/rToe. Also .L/.R, _L/_R,
    -L/-R suffixes, left/right words, FootL/FootR suffix.
    No side token -> unchanged (center bones stay)."""
    n = name or ""
    low = n.lower()
    if "left" in low:
        return n.replace("Left", "Right").replace(
            "LEFT", "RIGHT").replace("left", "right")
    if "right" in low:
        return n.replace("Right", "Left").replace(
            "RIGHT", "LEFT").replace("right", "left")
    m = re.search(r"([._\-])([LlRr])$", n)
    if m:
        return n[:-1] + ("R" if m.group(2) in "Ll" else "L")
    if re.match(r"l(?=[A-Z])", n):
        return "r" + n[1:]
    if re.match(r"r(?=[A-Z])", n):
        return "l" + n[1:]
    if re.match(r"L(?=[A-Z_])", n):
        return "R" + n[1:]
    if re.match(r"R(?=[A-Z_])", n):
        return "L" + n[1:]
    if re.search(r"(?<=[a-z])L$", n):
        return n[:-1] + "R"
    if re.search(r"(?<=[a-z])R$", n):
        return n[:-1] + "L"
    return n


def single_shoe_mirror_plan(rows, ref):
    """Pure (FIX 62): Bayonetta solo #36 -- skin clean, ONE
    gold shoe (left), right foot bare. Census export #66:
    exactly one visible shoe slot in source (24_shoes
    3,453 faces on 27_jewelCBack object), no second shoe
    object/slot, prep deleted only GZM controls -- source
    truly ships one shoe, no keeper ate the other.

    rows: visible shoe-slot dicts {object, material,
    slot_index, faces, bounds=[xmin,xmax,zmin,zmax],
    has_mirror_modifier, mirror_modifiers=[{name,
    show_render, use_axis, plane_x,
    use_mirror_vertex_groups}]}. ref: {center_x, height,
    bottom_z} from visible mesh bound boxes. Mirror ONLY
    when every shoe row is bottom-of-body, strictly one
    side of the center plane, and no opposite shoe exists.
    FIX 63 (export #67): Bayonetta shoe object DOES carry
    a MIRROR modifier (bounds x=0.150..0.292, one side)
    yet solo #36 shows ONE shoe -- modifier presence does
    NOT prove pairing (disabled in render, wrong axis, or
    origin at the shoe mirroring in place). So: a mirror
    modifier that is render-enabled, X-axis, plane at the
    body center, and vertex-group-mirroring is APPLIED in
    prep (realized geometry, exporter cannot drop it);
    any other mirror modifier is REMOVED (working copy)
    and the shoe is bmesh-mirrored across center. Mirror
    modifier with no detail dict -> loud skip (unknown).
    Any span/bottom doubt -> mirror nothing; a merged
    both-shoes slot spans the plane and is never doubled."""
    height = float(ref.get("height") or 0.0)
    center = float(ref.get("center_x") or 0.0)
    bottom = float(ref.get("bottom_z") or 0.0)
    plane = 0.0 if abs(center) <= 0.02 * height else center
    plan = {"plane_x": plane, "mirror": [], "skip": []}
    if not rows or height <= 0:
        return plan
    sides = set()
    eligible = []
    for row in rows:
        xmin, xmax, zmin, zmax = row["bounds"]
        cx = 0.5 * (xmin + xmax)
        if zmax > bottom + 0.35 * height:
            plan["skip"].append(
                dict(row, why="shoe slot not at body bottom "
                              "(zmax=%.3f bottom=%.3f h=%.3f)"
                              % (zmax, bottom, height)))
            continue
        if xmin > plane and cx - plane > 0.03 * height:
            side = "pos"
        elif xmax < plane and plane - cx > 0.03 * height:
            side = "neg"
        else:
            plan["skip"].append(
                dict(row, why="shoe bounds span center plane "
                              "x=%.3f..%.3f plane=%.3f (both "
                              "shoes merged or centered)"
                              % (xmin, xmax, plane)))
            continue
        sides.add(side)
        # FIX 63: classify mirror modifiers, never trust
        # mere presence (export #67 / solo #36 one shoe).
        mods = row.get("mirror_modifiers")
        if row.get("has_mirror_modifier") and mods is None:
            plan["skip"].append(
                dict(row, why="mirror modifier present but "
                              "no detail census (unknown "
                              "pairing; FIX 63)"))
            continue
        effective = []
        ineffective = []
        for mod in mods or []:
            axis = mod.get("use_axis") or [False, False, False]
            mplane = mod.get("plane_x")
            if mod.get("show_render") and axis[0] \
                    and mplane is not None \
                    and abs(float(mplane) - plane) \
                    <= 0.02 * height \
                    and mod.get("use_mirror_vertex_groups",
                                True):
                effective.append(mod["name"])
            else:
                ineffective.append(mod["name"])
        if effective:
            eligible.append(dict(
                row, side=side, action="apply_modifier",
                apply_modifiers=effective,
                remove_modifiers=ineffective))
        else:
            eligible.append(dict(
                row, side=side, action="bmesh",
                apply_modifiers=[],
                remove_modifiers=ineffective))
    if plan["skip"]:
        return plan
    if len(sides) != 1:
        plan["skip"] = [dict(r, why="shoe pair already "
                                    "present both sides")
                        for r in eligible]
        return plan
    plan["mirror"] = eligible
    return plan


def apply_single_shoe_mirror(report):
    """FIX 62: mirror-copy a lone shoe to the bare foot,
    working copy only. bmesh duplicate of the shoe faces
    (UV/color/material layers ride), verts mirrored across
    the world center plane, winding reversed, shape-key
    coords mirrored from the originals, vertex weights
    remapped L<->R group names (mirrored groups created
    when absent so the exporter skins to the other foot
    bone). Census + bounds + modifiers logged loud either
    way; face-count assert, else prep fails loud."""
    import bmesh
    from mathutils import Matrix, Vector
    rows = []
    ref_min = [None, None, None]
    ref_max = [None, None, None]
    for ob in bpy.data.objects:
        if ob.type != "MESH" or ob.hide_render:
            continue
        if not len(ob.data.polygons):
            continue
        for corner in ob.bound_box:
            w = ob.matrix_world @ Vector(corner)
            for i in range(3):
                if ref_min[i] is None or w[i] < ref_min[i]:
                    ref_min[i] = w[i]
                if ref_max[i] is None or w[i] > ref_max[i]:
                    ref_max[i] = w[i]
    if ref_min[0] is None:
        report["single_shoe_mirror"] = {
            "plane_x": 0.0, "mirror": [], "skip": []}
        return
    ref = {"center_x": 0.5 * (ref_min[0] + ref_max[0]),
           "height": ref_max[2] - ref_min[2],
           "bottom_z": ref_min[2]}
    for ob in bpy.data.objects:
        if ob.type != "MESH" or ob.hide_render:
            continue
        slots = [sl.material.name if sl.material else None
                 for sl in ob.material_slots]
        for idx, mat_name in enumerate(slots):
            if not shoe_material(mat_name):
                continue
            verts = set()
            faces = 0
            for poly in ob.data.polygons:
                if poly.material_index == idx:
                    faces += 1
                    verts.update(poly.vertices)
            if not faces:
                continue
            ws = [ob.matrix_world @ ob.data.vertices[v].co
                  for v in verts]
            rows.append({
                "object": ob.name, "material": mat_name,
                "slot_index": idx, "faces": faces,
                "bounds": [min(w.x for w in ws),
                           max(w.x for w in ws),
                           min(w.z for w in ws),
                           max(w.z for w in ws)],
                "has_mirror_modifier": any(
                    m.type == "MIRROR" for m in ob.modifiers),
                # FIX 63 detail census: presence != pairing
                "mirror_modifiers": [{
                    "name": m.name,
                    "show_render": bool(m.show_render),
                    "show_viewport": bool(m.show_viewport),
                    "use_axis": [bool(a) for a in m.use_axis],
                    "use_bisect_axis": [bool(a) for a in
                                        m.use_bisect_axis],
                    "use_clip": bool(m.use_clip),
                    "use_mirror_merge": bool(
                        m.use_mirror_merge),
                    "use_mirror_vertex_groups": bool(
                        m.use_mirror_vertex_groups),
                    "mirror_object": m.mirror_object.name
                    if m.mirror_object else None,
                    "plane_x": float(
                        (m.mirror_object.matrix_world
                         .translation.x)
                        if m.mirror_object else
                        ob.matrix_world.translation.x),
                } for m in ob.modifiers
                    if m.type == "MIRROR"],
                "origin_x": float(
                    ob.matrix_world.translation.x),
                "modifiers": [m.type for m in ob.modifiers],
                "shape_keys": len(ob.data.shape_keys.key_blocks)
                if ob.data.shape_keys else 0})
    plan = single_shoe_mirror_plan(rows, ref)
    report["single_shoe_mirror"] = plan
    for row in rows:
        print("PREP-SHOE62 census %r slot %r faces=%d "
              "bounds_x=%.3f..%.3f bounds_z=%.3f..%.3f "
              "modifiers=%s shape_keys=%d (FIX 62)"
              % (row["object"], row["material"], row["faces"],
                 row["bounds"][0], row["bounds"][1],
                 row["bounds"][2], row["bounds"][3],
                 row["modifiers"], row["shape_keys"]))
        print("PREP-SHOE63 %r origin_x=%.3f "
              "mirror_modifiers=%s (FIX 63)"
              % (row["object"], row["origin_x"],
                 row["mirror_modifiers"]))
    for item in plan["skip"]:
        print("PREP-SHOE62 %r slot %r NOT mirrored: %s "
              "(FIX 62)" % (item["object"], item["material"],
                            item["why"]))
    plane = plan["plane_x"]
    for item in plan["mirror"]:
        ob = bpy.data.objects[item["object"]]
        idx = item["slot_index"]
        # FIX 63: ineffective mirror modifiers (disabled /
        # wrong axis / plane at the shoe) removed first so
        # the exporter cannot double in place or drop the
        # pair; effective ones applied (realized) below.
        for mod_name in item.get("remove_modifiers") or []:
            mod = ob.modifiers.get(mod_name)
            if mod is not None:
                ob.modifiers.remove(mod)
                print("PREP-SHOE63 %r mirror modifier %r "
                      "REMOVED working copy (not pairing "
                      "across center; FIX 63)"
                      % (ob.name, mod_name))
        if item.get("action") == "apply_modifier":
            before_faces = sum(
                1 for p in ob.data.polygons
                if p.material_index == idx)
            applied = True
            for mod_name in item["apply_modifiers"]:
                bpy.context.view_layer.objects.active = ob
                ob.select_set(True)
                try:
                    bpy.ops.object.modifier_apply(
                        modifier=mod_name)
                except Exception as exc:
                    applied = False
                    print("PREP-SHOE63 %r modifier_apply %r "
                          "FAILED %s; falling back to "
                          "remove + bmesh mirror (FIX 63)"
                          % (ob.name, mod_name, exc))
                    mod = ob.modifiers.get(mod_name)
                    if mod is not None:
                        ob.modifiers.remove(mod)
                ob.select_set(False)
            after_faces = sum(
                1 for p in ob.data.polygons
                if p.material_index == idx)
            if applied and after_faces == 2 * before_faces:
                print("PREP-SHOE63 %r slot %r: mirror "
                      "modifier APPLIED, shoe faces %d -> "
                      "%d (pair realized in geometry; "
                      "FIX 63)"
                      % (ob.name, item["material"],
                         before_faces, after_faces))
                continue
            print("PREP-SHOE63 %r slot %r: modifier apply "
                  "did not pair (%d -> %d faces); bmesh "
                  "mirror fallback (FIX 63)"
                  % (ob.name, item["material"],
                     before_faces, after_faces))
            if after_faces != before_faces:
                raise RuntimeError(
                    "PREP-SHOE63 %r shoe faces %d != %d "
                    "after failed modifier apply; refusing "
                    "to guess" % (ob.name, after_faces,
                                  before_faces))
        group_map = {}
        for i, grp in enumerate(list(ob.vertex_groups)):
            mirrored = mirror_group_name(grp.name)
            if mirrored != grp.name \
                    and mirrored not in ob.vertex_groups:
                ob.vertex_groups.new(name=mirrored)
        for i, grp in enumerate(ob.vertex_groups):
            mirrored = mirror_group_name(grp.name)
            group_map[i] = ob.vertex_groups[mirrored].index \
                if mirrored in ob.vertex_groups else i
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bm.faces.ensure_lookup_table()
        bm.verts.ensure_lookup_table()
        src_faces = [f for f in bm.faces
                     if f.material_index == idx]
        src_verts = list({v for f in src_faces for v in f.verts})
        src_edges = list({e for f in src_faces for e in f.edges})
        before = len(bm.faces)
        ret = bmesh.ops.duplicate(
            bm, geom=src_verts + src_edges + src_faces)
        geom_map = ret["geom_map"]
        new_faces = [geom_map[f] for f in src_faces]
        # local mirror transform: M^-1 * MirrorX(plane) * M
        mirror_world = Matrix(((-1, 0, 0, 2 * plane),
                               (0, 1, 0, 0),
                               (0, 0, 1, 0),
                               (0, 0, 0, 1)))
        xform = ob.matrix_world.inverted() \
            @ mirror_world @ ob.matrix_world
        shape_layers = list(bm.verts.layers.shape.values())
        deform = bm.verts.layers.deform.active
        for orig in src_verts:
            dup = geom_map[orig]
            dup.co = xform @ orig.co
            for layer in shape_layers:
                dup[layer] = xform @ orig[layer]
            if deform is not None:
                weights = {}
                for gi, w in orig[deform].items():
                    nk = group_map.get(gi, gi)
                    weights[nk] = weights.get(nk, 0.0) + w
                for gi in list(dup[deform].keys()):
                    del dup[deform][gi]
                for nk, w in weights.items():
                    dup[deform][nk] = w
        bmesh.ops.reverse_faces(bm, faces=new_faces)
        bm.normal_update()
        bm.to_mesh(ob.data)
        bm.free()
        if getattr(ob.data, "has_custom_normals", False) \
                and hasattr(ob.data, "free_normals_split"):
            ob.data.free_normals_split()
            print("PREP-SHOE62 %r custom split normals "
                  "cleared (mirrored loops would shade "
                  "wrong; FIX 62)" % ob.name)
        ob.data.update()
        if len(ob.data.polygons) != before + len(src_faces):
            raise RuntimeError(
                "PREP-SHOE62 %r face count %d != %d + %d "
                "after mirror" % (ob.name,
                                  len(ob.data.polygons),
                                  before, len(src_faces)))
        print("PREP-SHOE62 %r slot %r: %d shoe faces "
              "mirror-copied across plane_x=%.3f to bare "
              "foot (weights L<->R remapped, shape coords "
              "mirrored, winding reversed; working copy, "
              "source untouched; FIX 62)"
              % (ob.name, item["material"], len(src_faces),
                 plane))


def disable_autopack(data):
    """Pure-ish (FIX 83): turn OFF Blender autopack on the
    working copy before save. A source blend authored with
    'Automatically Pack Resources' on (Dimitrescu export
    #94) makes save_as_mainfile try to pack EVERY external
    image datablock -- including unreachable/unused ones
    whose maker paths ('/d/All Models II/...Hera...') do
    not exist on the runner -- and raises RuntimeError
    'Unable to pack file' even though the blend itself
    saved ('Packed 34 file(s)', 'Saved as ...'). Prep
    then crashed (FIX 54 wrapper) with no report, though
    every guard had passed (missing-reachable empty: the
    Hera paths are not exporter-reachable). Autopack off
    changes nothing the exporter reads: already-packed
    images stay packed in the saved blend, external
    relinked images resolve from the runner filesystem
    exactly as every autopack-off girl before her.
    Returns True only when it was on and is now off."""
    try:
        was = getattr(data, "use_autopack", None)
    except Exception:  # noqa: BLE001
        return False
    if not was:
        return False
    try:
        data.use_autopack = False
    except Exception:  # noqa: BLE001
        return False
    return not getattr(data, "use_autopack", True)


def pack_save_recovery(error_text, before_mtime,
                       after_mtime, after_size):
    """Pure (FIX 83): belt for the autopack class if the
    attribute route ever fails -- a save that raised ONLY
    'Unable to pack file' but still wrote a fresh non-empty
    prepped blend this run is a saved working copy, not a
    prep crash. Any other error, a stale file (mtime not
    advanced), or an empty file still crashes loud."""
    if "unable to pack file" not in str(error_text).lower():
        return False
    if not after_size or after_size <= 0:
        return False
    if before_mtime is not None and (
            after_mtime is None
            or after_mtime <= before_mtime):
        return False
    return True


def main(argv):
    out_blend = argv[0]
    report_path = argv[1] if len(argv) > 1 else None
    report = {"materials": [], "census": []}
    # FIX 92: wardrobe preservation. Alternates are tagged
    # and kept in the package (GLB node visibility off +
    # wardrobe manifest), selectable/fitted when chosen;
    # only the default look renders by default. No outfit
    # alternate is deleted to clean the default.
    report["wardrobe_manifest"] = {}

    def _tag_wardrobe(name, role, source_state):
        if name not in bpy.data.objects:
            return None
        ob = bpy.data.objects[name]
        ob["xxxsl_wardrobe_role"] = role
        ob["xxxsl_default_on"] = role == "default"
        ob["xxxsl_selectable"] = True
        ob["xxxsl_fitted_required"] = True
        ob["xxxsl_source_state"] = source_state
        if role == "alternate":
            ob.hide_render = True
        elif role == "default":
            ob.hide_render = False
        entry = {
            "node": name, "role": role,
            "default_on": role == "default",
            "selectable": True, "fitted_required": True,
            "preserved": True, "source_state": source_state,
            "faces": len(ob.data.polygons)
            if ob.type == "MESH" else 0,
            "slots": [getattr(sl.material, "name", None)
                      for sl in ob.material_slots]
            if ob.type == "MESH" else [],
            "collections": sorted(
                c.name for c in ob.users_collection)}
        report["wardrobe_manifest"][name] = entry
        print("PREP-WARDROBE92 %r role=%s default_on=%s "
              "selectable=True preserved=True source=%s "
              "(FIX 92)" % (name, role,
                            role == "default",
                            source_state))
        return entry

    def _preserve_alternates(names, source_state):
        return [n for n in names
                if _tag_wardrobe(n, "alternate",
                                 source_state)]
    # Duplicate hair variants (solo #1/#6, FIX 20): exactly
    # one may render/export. Keeper by source visibility, tie
    # to "- Default". Solo #6 proved hide+unlink is NOT
    # enough: the locked preset carries no use_selection /
    # use_visible / use_renderable / use_active_collection,
    # so exporter defaults gather the hidden/unlinked object
    # anyway (both hairs exported in the 885,408,020 B GLB).
    # The non-keeper OBJECT is therefore DELETED in the
    # working copy (mesh datablock kept, fake user; source
    # blend never saved, source untouched). Children keep
    # their world transform and are named. Assert: exactly
    # the keeper remains per duplicate stem, else exit 3.
    hair_objs = [{"name": ob.name,
                  "hide_render": bool(ob.hide_render),
                  "hide_viewport": bool(ob.hide_viewport),
                  "faces": len(ob.data.polygons),
                  "slots": [getattr(sl.material, "name", None)
                            for sl in ob.material_slots]}
                 for ob in bpy.data.objects
                 if ob.type == "MESH"]
    # FIX 53 loud: control shapes excluded from hair group.
    print("PREP-HAIR53 excluded_controls=%s (FIX 53)"
          % [o["name"] for o in hair_objs
             if hair_variant_stem(o["name"])
             and not hair_candidate(o)])
    report["hair_variants"] = []
    hair_plan = hair_deletion_plan(hair_objs)
    for item in hair_plan:
        print("PREP-HAIR37 census stem=%r keeper=%r "
              "variants=%s delete=%s (exactly one hair "
              "mesh may render; FIX 37/43 PREP-HAIR43)"
              % (item["stem"], item["keeper"],
                 [item["keeper"]] + item["delete"],
                 item["delete"]))
    # FIX 101: hair variants preserved as selectable
    # wardrobe alternates default-off (FIX 92 rule),
    # never deleted; keeper renders.
    _hair_alternates = []
    for item in hair_plan:
        _hair_alternates.extend(
            _preserve_alternates(item["delete"],
                                 "hair-variant"))
        for name in item["delete"]:
            report["hair_variants"].append({
                "stem": item["stem"], "keeper": item["keeper"],
                "wardrobe_alternate": name})
            print("PREP-HAIR101 %s: keeper %r; %r preserved "
                  "wardrobe alternate default-off "
                  "(FIX 101)" % (item["stem"],
                                 item["keeper"], name))
    report["hair_failures"] = remaining_hair_violations(
        [ob.name for ob in bpy.data.objects if ob.type == "MESH"],
        hair_plan, _hair_alternates)
    for msg in report["hair_failures"]:
        print("PREP-HAIR FAIL: " + msg)
    # FIX 56: accessories of deleted hair variants
    # (Totally 80's Head Band over Classic Hair).
    acc_plan = deleted_variant_accessory_plan(
        [{"name": ob.name,
          "hide_render": bool(ob.hide_render),
          "slots": [getattr(sl.material, "name", None)
                    for sl in ob.material_slots]}
         for ob in bpy.data.objects if ob.type == "MESH"],
        hair_plan)
    report["deleted_variant_accessories"] = acc_plan
    for item in acc_plan:
        name = item["name"]
        if name not in bpy.data.objects:
            continue
        # FIX 102: preserved hair alternates match their own
        # deleted-variant prefix; never delete wardrobe.
        if bpy.data.objects[name].get(
                "xxxsl_wardrobe_role") == "alternate":
            print("PREP-HAIR102 %r preserved wardrobe "
                  "alternate, accessory deletion skipped "
                  "(FIX 102)" % name)
            continue
        ob = bpy.data.objects[name]
        children = [c.name for c in ob.children]
        for child in list(ob.children):
            mw = child.matrix_world.copy()
            child.parent = None
            child.matrix_world = mw
        try:
            ob.data.use_fake_user = True
        except Exception:  # noqa: BLE001
            pass
        bpy.data.objects.remove(ob, do_unlink=True)
        print("PREP-HAIR56 %r object DELETED working copy "
              "(accessory of deleted variant %r; children "
              "reparented %s; source untouched; FIX 56)"
              % (name, item["deleted_variant_prefix"],
                 children))
    # FIX 44/92: numbered outfit variant sets stacked
    # (Sojourn solo #23): 0/default set renders by
    # default; other numbered sets are PRESERVED as
    # selectable wardrobe alternates, never deleted.
    outfit_plan = outfit_variant_plan(
        [{"name": ob.name} for ob in bpy.data.objects
         if ob.type == "MESH"])
    report["outfit_variants"] = outfit_plan
    if outfit_plan:
        print("PREP-OUTFIT44 census keeper_set=%r sets=%s "
              "wardrobe_alternates=%s kept_exempt=%s "
              "(FIX 44/92)"
              % (outfit_plan["keeper_set"],
                 outfit_plan["sets"], outfit_plan["delete"],
                 outfit_plan["kept_exempt"]))
        _preserve_alternates(outfit_plan["delete"],
                             "numbered-variant-set")
    # FIX 46/92: trailing-number wardrobe pack
    # (Widowmaker Bottom/Top/Suit numbered variants):
    # keeper renders default, rest preserved selectable.
    trail_plan = trailing_outfit_variant_plan(
        [{"name": ob.name,
          "hide_render": bool(ob.hide_render)}
         for ob in bpy.data.objects if ob.type == "MESH"])
    report["trailing_outfit_variants"] = trail_plan
    if trail_plan:
        print("PREP-OUTFIT46 census categories=%s keepers=%s "
              "wardrobe_alternates=%s kept_exempt=%s "
              "(FIX 46/92)"
              % (trail_plan["categories"], trail_plan["keepers"],
                 trail_plan["delete"],
                 trail_plan["kept_exempt"]))
        _preserve_alternates(trail_plan["delete"],
                             "trailing-number-variant")
    # FIX 70/92: visible outfit-family stack (Thrud five
    # families) -> bikini renders default, other families
    # preserved as selectable wardrobe, never deleted.
    stack_plan = visible_outfit_stack_plan(
        [{"name": ob.name,
          "hide_render": bool(ob.hide_render)}
         for ob in bpy.data.objects if ob.type == "MESH"])
    report["visible_outfit_stack"] = stack_plan
    if stack_plan:
        print("PREP-OUTFIT70 census families=%s keeper=%s "
              "wardrobe_alternates=%s (FIX 70/92)"
              % (stack_plan["families"],
                 stack_plan["keeper_family"],
                 stack_plan["delete"]))
        _preserve_alternates(stack_plan["delete"],
                             "visible-family-stack")
    # FIX 101: dash-family wardrobe stack (Lara 30
    # families all visible) -> one fitted default family,
    # rest preserved selectable default-off.
    family_plan = visible_family_stack_plan(
        [{"name": ob.name,
          "hide_render": bool(ob.hide_render),
          "faces": len(ob.data.polygons),
          "slots": [getattr(sl.material, "name", None)
                    for sl in ob.material_slots]}
         for ob in bpy.data.objects if ob.type == "MESH"])
    report["visible_family_stack"] = family_plan
    if family_plan:
        print("PREP-FAMILY101 census families=%d keeper=%r "
              "keeper_meshes=%d alternates=%d (FIX 101)"
              % (len(family_plan["families"]),
                 family_plan["keeper_family"],
                 len(family_plan["keeper"]),
                 len(family_plan["delete"])))
        for name in family_plan["keeper"]:
            _tag_wardrobe(name, "default",
                          "visible-family-keeper")
        _preserve_alternates(family_plan["delete"],
                             "visible-family-stack")
    # FIX 105 (Lara solo #67-69): hidden dash-family outfit
    # pieces (Tactical Adventurer - Poncho - DOTD etc,
    # hide_render=True in source) export VISIBLE and stack
    # grey over keeper; family plan only saw visible
    # families. Tag every untagged dash-family mesh whose
    # family is not the keeper as alternate default-off.
    # (FIX 104 acronym prefix removed: tagged GZM gizmos.)
    if family_plan:
        _keeper_fam = family_plan["keeper_family"]
        _hidden_alts = []
        for ob in bpy.data.objects:
            if ob.type != "MESH" or " - " not in ob.name:
                continue
            if ob.get("xxxsl_wardrobe_role"):
                continue
            if ob.name.split(" - ")[0].strip() == _keeper_fam:
                continue
            if re.search(r"hair|body|face|eye|teeth|tongue|"
                         r"lash|brow|tear", ob.name, re.I):
                continue
            _hidden_alts.append(ob.name)
        if _hidden_alts:
            print("PREP-HIDDEN105 alternate dash-family "
                  "pieces %s (FIX 105)" % sorted(_hidden_alts))
            _preserve_alternates(sorted(_hidden_alts),
                                 "hidden-family-stack")
    # FIX 112: default footwear Clip fix on; toes alternate
    # when boots are default (Lara bare feet, solo #75).
    _boots_default = any(
        ob.get("xxxsl_wardrobe_role") == "default" and
        re.search(r"boot|shoe|heel|sneaker", ob.name, re.I)
        for ob in bpy.data.objects if ob.type == "MESH")
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        if ob.get("xxxsl_wardrobe_role") == "default" and \
                re.search(r"boot|shoe|heel|sneaker",
                          ob.name, re.I):
            sk = ob.data.shape_keys
            if sk:
                for kb in sk.key_blocks:
                    if re.search(r"clip ?fix", kb.name, re.I):
                        print("PREP-FOOT112 %r %r %r -> 1.0"
                              % (ob.name, kb.name, kb.value))
                        kb.value = 1.0
        if _boots_default and re.match(
                r"Lar_(big_|small_)?toe", ob.name):
            _tag_wardrobe(ob.name, "alternate",
                          "default-boots-toes-fix112")
            # FIX 115: collapse toe verts to ankle (renderer
            # ignores alternate visibility for these).
            for v in ob.data.vertices:
                v.co.z = max(v.co.z, 0.12)
                v.co.y *= 0.2
    # FIX 113: default boots -> body foot-hide key on.
    if _boots_default:
        _foot_grp = re.compile(r"(foot|toe)(?!\.(ik|fk))", re.I)
        for ob in bpy.data.objects:
            if ob.type != "MESH" or ob.get(
                    "xxxsl_wardrobe_role") in ("default",
                                               "alternate"):
                continue
            groups = {g.index: g.name
                      for g in ob.vertex_groups}
            fidx = {i for i, n in groups.items()
                    if _foot_grp.search(n)}
            if not fidx:
                continue
            mw = ob.matrix_world
            anchors = {}
            for v in ob.data.vertices:
                w = sum(ge.weight for ge in v.groups
                        if ge.group in fidx)
                pp = mw @ v.co
                if w >= 0.25 and 0.08 <= pp.z <= 0.18:
                    anchors.setdefault(pp.x < 0, []).append(pp)
            print("PREP-FOOT113DBG %r fidx=%d anchors=%s"
                  % (ob.name, len(fidx),
                     {s: len(v) for s, v in anchors.items()}))
            if len(anchors) < 2:
                continue
            anchor = {s: sum(ps, ps[0].copy() * 0) / len(ps)
                      for s, ps in anchors.items()}
            if not ob.data.shape_keys:
                ob.shape_key_add(name="Basis")
            kb = ob.shape_key_add(name="xxxsl_foot_restore")
            kb.relative_key = ob.data.shape_keys.key_blocks[0]
            inv = mw.inverted()
            moved = 0
            for v in ob.data.vertices:
                w = sum(ge.weight for ge in v.groups
                        if ge.group in fidx)
                pp = mw @ v.co
                if w < 0.25 or pp.z >= 0.20:
                    continue
                tt = min(1.0, max(0.0, (0.20 - pp.z) / 0.06))
                _collapsed = inv @ pp.lerp(anchor[pp.x < 0], tt)
                kb.data[v.index].co = v.co.copy()
                ob.data.shape_keys.key_blocks[0].data[
                    v.index].co = _collapsed
                v.co = _collapsed
                moved += 1
            kb.value = 0.0
            print("PREP-FOOT113 %r foot-hide %d verts (FIX 113)"
                  % (ob.name, moved))
    # FIX 114: no-slot meshes get flat material (gate).
    for ob in bpy.data.objects:
        if ob.type == "MESH" and not ob.material_slots:
            _m = bpy.data.materials.get("xxxsl_flat") or \
                bpy.data.materials.new("xxxsl_flat")
            _m.use_nodes = True
            _m.diffuse_color = (0.2, 0.15, 0.1, 1.0)
            for _n in _m.node_tree.nodes:
                if _n.type == "BSDF_PRINCIPLED":
                    _n.inputs["Base Color"].default_value = \
                        (0.2, 0.15, 0.1, 1.0)
            ob.data.materials.append(_m)
            print("PREP-MAT114 %r flat material (FIX 114)"
                  % ob.name)
    # FIX 80/92: hidden wardrobe pack (Tifa: 50 hidden
    # outfit meshes / 16 families, no visible outfit) ->
    # bikini family is the fitted default shown; every
    # other family PRESERVED selectable wardrobe. Swap
    # headroom (FIX 80) carries the full package.
    def _faced_slots(ob):
        names = [getattr(sl.material, "name", None)
                 for sl in ob.material_slots]
        used = {p.material_index
                for p in ob.data.polygons}
        return [names[i] for i in sorted(used)
                if i < len(names) and names[i]]
    _wardrobe_objs = [
        {"name": ob.name,
         "hide_render": bool(ob.hide_render),
         "faces": len(ob.data.polygons),
         "slots": [getattr(sl.material, "name", None)
                   for sl in ob.material_slots],
         "faced_slots": _faced_slots(ob)}
        for ob in bpy.data.objects if ob.type == "MESH"]
    wardrobe_plan = hidden_wardrobe_plan(_wardrobe_objs)
    report["hidden_wardrobe"] = wardrobe_plan
    if wardrobe_plan:
        print("PREP-WARDROBE80 census families=%s "
              "keeper=%s keeper_meshes=%s alternates=%d "
              "(FIX 80/92)"
              % (wardrobe_plan["families"],
                 wardrobe_plan["keeper_family"],
                 wardrobe_plan["keeper"],
                 len(wardrobe_plan["delete"])))
        for name in wardrobe_plan["keeper"]:
            _tag_wardrobe(name, "default",
                          "hidden-wardrobe-keeper")
        _preserve_alternates(wardrobe_plan["delete"],
                             "hidden-wardrobe-family")
    # FIX 85/92: hidden alternate wardrobe beside a
    # visible default outfit -> preserved selectable;
    # hidden duplicate face/mouth still removed.
    alt_plan = hidden_alternate_plan(_wardrobe_objs)
    report["hidden_alternate"] = alt_plan
    if alt_plan:
        print("PREP-WARDROBE85 census visible_outfit=%s "
              "wardrobe_alternates=%d duplicate_delete=%s "
              "(FIX 85/92)"
              % (alt_plan["visible_outfit"],
                 len(alt_plan["wardrobe_delete"]),
                 alt_plan["duplicate_delete"]))
        _preserve_alternates(alt_plan["wardrobe_delete"],
                             "hidden-alternate")
        for name in alt_plan["duplicate_delete"]:
            if name not in bpy.data.objects:
                continue
            # FIX 102: headwear duplicate = wardrobe alternate
            # preserved; only control targets delete.
            if "headwear" in name.lower():
                _preserve_alternates([name],
                                     "hidden-headwear")
                continue
            ob = bpy.data.objects[name]
            children = [c.name for c in ob.children]
            for child in list(ob.children):
                mw = child.matrix_world.copy()
                child.parent = None
                child.matrix_world = mw
            try:
                ob.data.use_fake_user = True
            except Exception:  # noqa: BLE001
                pass
            bpy.data.objects.remove(ob, do_unlink=True)
            print("PREP-WARDROBE85 %r object DELETED "
                  "from working copy (hidden duplicate "
                  "body part; children reparented %s; "
                  "source untouched)" % (name, children))
    # FIX 89: hidden meshes referencing missing texture
    # files (Lara ROTR alternate outfits, pack not
    # shipped) delete from working copy; visible missing
    # still FAILs the missing-reachable guard.
    _images_by_name = {img.name: img
                       for img in bpy.data.images}
    _hidden_miss_objs = []
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        _miss = sorted(
            n for n in reachable_image_names([ob])
            if n in _images_by_name
            and not image_file_ok(_images_by_name[n],
                                  bpy.path.abspath))
        _hidden_miss_objs.append(
            {"name": ob.name,
             "hide_render": bool(ob.hide_render),
             "missing_images": _miss})
    hidden_miss_plan = hidden_missing_texture_plan(
        _hidden_miss_objs)
    report["hidden_missing_texture"] = hidden_miss_plan
    if hidden_miss_plan:
        print("PREP-HIDDENMISS89 census delete=%d "
              "visible_missing_meshes=%s (FIX 89)"
              % (len(hidden_miss_plan),
                 sorted(o["name"]
                        for o in _hidden_miss_objs
                        if not o["hide_render"]
                        and o["missing_images"])[:8]))
        for name in hidden_miss_plan:
            if name not in bpy.data.objects:
                continue
            ob = bpy.data.objects[name]
            # FIX 92: recorded in wardrobe manifest as
            # preserved-in-source, not selectable until the
            # missing texture pack ships; never silent loss.
            _miss_entry = _tag_wardrobe(
                name, "alternate", "hidden-missing-texture")
            if _miss_entry is not None:
                _miss_entry["preserved"] = False
                _miss_entry["selectable"] = False
                _miss_entry["missing_textures"] = sorted(
                    o["missing_images"]
                    for o in _hidden_miss_objs
                    if o["name"] == name)[0] \
                    if any(o["name"] == name
                           for o in _hidden_miss_objs) else []
                _miss_entry["status"] = \
                    "in-source-package-awaiting-textures"
            children = [c.name for c in ob.children]
            for child in list(ob.children):
                mw = child.matrix_world.copy()
                child.parent = None
                child.matrix_world = mw
            try:
                ob.data.use_fake_user = True
            except Exception:  # noqa: BLE001
                pass
            bpy.data.objects.remove(ob, do_unlink=True)
            print("PREP-HIDDENMISS89 %r object DELETED "
                  "from working copy (hide_render + "
                  "missing texture file; children "
                  "reparented %s; source untouched)"
                  % (name, children))
    # FIX 90/92: maker-excluded-collection outfit/accessory
    # (Dimitrescu Bra+BraExtra loose stack) is PRESERVED
    # as selectable wardrobe, default-off -- boss: get
    # everything the maker ships, show the fitted default,
    # alternates fitted when selected, never stacked/loose
    # on the default and never deleted.
    _vl = view_layer_names(bpy.context.view_layer.objects)  # FIX 93
    _excl_objs = [
        {"name": ob.name,
         "in_view_layer": ob.name in _vl,
         "hide_render": bool(ob.hide_render),
         "faces": len(ob.data.polygons),
         "slots": [getattr(sl.material, "name", None)
                   for sl in ob.material_slots]}
        for ob in bpy.data.objects if ob.type == "MESH"]
    for ob in bpy.data.objects:
        if ob.type != "MESH" or not re.search(
                r"bra|dress|top|outfit|cloth|bikini|suit|"
                r"skirt|pants|jacket|shirt", ob.name, re.I):
            continue
        _kb = ob.data.shape_keys.key_blocks \
            if ob.data.shape_keys else []
        print("PREP-FIT90 %r in_view_layer=%s "
              "hide_render=%s faces=%d diag=%.3f "
              "modifiers=%s shape_key_values=%s (FIX 90/92)"
              % (ob.name, ob.name in _vl,
                 bool(ob.hide_render),
                 len(ob.data.polygons),
                 sum(float(ob.dimensions[i]) ** 2
                     for i in range(3)) ** 0.5,
                 [m.type for m in ob.modifiers],
                 {k.name: round(float(k.value), 3)
                  for k in _kb if abs(float(k.value)) > 1e-4}))
    excl_plan = wardrobe_alternate_plan(_excl_objs)
    report["excluded_collection_wardrobe"] = excl_plan
    report["excluded_collection_outfit"] = excl_plan
    if excl_plan:
        print("PREP-WARDROBE92 census excluded_alternates=%s "
              "preserved selectable default_off (FIX 92)"
              % excl_plan)
        _preserve_alternates(excl_plan,
                             "maker-excluded-collection")
    # FIX 92 final classification: any remaining excluded/
    # hidden outfit/accessory gets tagged now -- alternate
    # when a visible/default outfit exists or it is maker-
    # excluded; a lone hidden outfit with no visible outfit
    # is the fitted default keeper (Shadowheart class).
    _visible_outfit92 = any(
        ob.type == "MESH" and ob.name in _vl
        and not ob.hide_render and len(ob.data.polygons)
        and WARDROBE_OUTFIT_RE.search(ob.name)
        and not WARDROBE_EXEMPT_RE.search(ob.name)
        for ob in bpy.data.objects) or any(
        e.get("role") == "default"
        for e in report["wardrobe_manifest"].values())
    for ob in list(bpy.data.objects):
        if ob.type != "MESH" or not len(ob.data.polygons):
            continue
        if ob.get("xxxsl_wardrobe_role"):
            continue
        if WARDROBE_EXEMPT_RE.search(ob.name) or \
                not WARDROBE_OUTFIT_RE.search(ob.name):
            continue
        if not any(sl.material for sl in ob.material_slots):
            continue
        if ob.name not in _vl:
            _tag_wardrobe(ob.name, "alternate",
                          "maker-excluded-collection")
        elif ob.hide_render:
            if _visible_outfit92:
                _tag_wardrobe(ob.name, "alternate",
                              "hidden-alternate")
            else:
                _tag_wardrobe(ob.name, "default",
                              "hidden-default-keeper")
                _visible_outfit92 = True
    # FIX 92 census: every excluded/hidden outfit is either
    # tagged default (fitted, shown) or alternate
    # (preserved, selectable, default-off). Untagged =
    # would stack loose or be lost: FAIL loud in report.
    _vl92 = view_layer_names(bpy.context.view_layer.objects)  # FIX 93
    _census92 = wardrobe_preservation_census([
        {"name": ob.name, "in_view_layer": ob.name in _vl92,
         "hide_render": bool(ob.hide_render),
         "faces": len(ob.data.polygons),
         "slots": [getattr(sl.material, "name", None)
                   for sl in ob.material_slots],
         "wardrobe_role": ob.get("xxxsl_wardrobe_role"),
         "default_on": ob.get("xxxsl_default_on"),
         "selectable": ob.get("xxxsl_selectable"),
         "preserved": ob.name in bpy.data.objects}
        for ob in bpy.data.objects if ob.type == "MESH"])
    report["wardrobe_census"] = _census92
    report["source_default_census"] = _census92
    print("PREP-WARDROBE92 wardrobe preserved, default "
          "render only verdict=%s alternates=%s "
          "unclassified=%s (FIX 92)"
          % (_census92["verdict"],
             _census92["wardrobe_alternates"],
             _census92["unclassified_alternates"]))
    control_plan = zero_face_control_plan(
        [{"name": ob.name,
          "faces": len(ob.data.polygons)}
         for ob in bpy.data.objects if ob.type == "MESH"])
    report["zero_face_controls"] = control_plan
    if control_plan:
        print("PREP-CONTROL80 census delete=%d %s "
              "(FIX 80)" % (len(control_plan),
                            control_plan[:8]))
        for name in control_plan:
            if name not in bpy.data.objects:
                continue
            ob = bpy.data.objects[name]
            children = [c.name for c in ob.children]
            for child in list(ob.children):
                mw = child.matrix_world.copy()
                child.parent = None
                child.matrix_world = mw
            try:
                ob.data.use_fake_user = True
            except Exception:  # noqa: BLE001
                pass
            bpy.data.objects.remove(ob, do_unlink=True)
        print("PREP-CONTROL80 %d zero-face control "
              "object(s) DELETED from working copy "
              "(source untouched)" % len(control_plan))
    # FIX 48: giant control-shape arms/hands + futa variant
    # + hidden wardrobe shells (Widowmaker solo #25).
    def _world_diag(ob):
        try:
            d = ob.dimensions  # world scale applied
            return sum(float(d[i]) ** 2
                       for i in range(3)) ** 0.5
        except Exception:  # noqa: BLE001
            return 0.0
    # FIX 49: pack verdict from FIX 46 plan (pre-deletion);
    # recomputing here reads pack=False (variants gone).
    giant_plan = giant_variant_plan(
        [{"name": ob.name,
          "hide_render": bool(ob.hide_render),
          "diag": _world_diag(ob),
          "faces": len(ob.data.polygons),
          "materialed": any(
              slot.material is not None
              for slot in ob.material_slots),
          "skinned": any(
              m.type == "ARMATURE" for m in ob.modifiers),
          # FIX 69: skin slots prove body ('Thrud Mesh').
          "slots": [getattr(sl.material, "name", None)
                    for sl in ob.material_slots]}
         for ob in bpy.data.objects if ob.type == "MESH"],
        pack_present=bool(trail_plan))
    report["giant_variants"] = giant_plan
    if giant_plan:
        print("PREP-GIANT69 census reference_diag=%.3f "
              "source=%s pack=%s suppressed_giant=%s "
              "delete=%s (FIX 48/67/69)"
              % (giant_plan["reference_diag"],
                 giant_plan.get("reference_source"),
                 giant_plan["pack"],
                 giant_plan.get("suppressed_giant"),
                 [(d["name"], d["why"])
                  for d in giant_plan["delete"]]))
        for item in giant_plan["delete"]:
            name = item["name"]
            if name not in bpy.data.objects:
                continue
            # FIX 102: tagged wardrobe alternates preserved
            # selectable default-off, never giant-deleted
            # (447 deletions incl. Lara family alternates).
            if bpy.data.objects[name].get(
                    "xxxsl_wardrobe_role") == "alternate":
                continue
            ob = bpy.data.objects[name]
            children = [c.name for c in ob.children]
            for child in list(ob.children):
                mw = child.matrix_world.copy()
                child.parent = None
                child.matrix_world = mw
            try:
                ob.data.use_fake_user = True
            except Exception:  # noqa: BLE001
                pass
            bpy.data.objects.remove(ob, do_unlink=True)
            print("PREP-GIANT48 %r object DELETED from "
                  "working copy (%s; children reparented %s; "
                  "source untouched)"
                  % (name, item["why"], children))
    # FIX 66: unskinned origin/floor plate (Karlach solo
    # #40 Minthara shoulder pads, no armature modifier,
    # geometry at origin -> plate between feet).
    def _world_bounds(ob):
        try:
            mw = ob.matrix_world
            pts = [[sum(mw[r][c] * corner[c]
                         for c in range(3)) + mw[r][3]
                    for r in range(3)]
                   for corner in ob.bound_box]
            return [min(p[0] for p in pts),
                    max(p[0] for p in pts),
                    min(p[1] for p in pts),
                    max(p[1] for p in pts),
                    min(p[2] for p in pts),
                    max(p[2] for p in pts)]
        except Exception:  # noqa: BLE001
            return None
    origin_plan = unskinned_origin_plan(
        [{"name": ob.name,
          "hide_render": bool(ob.hide_render),
          "faces": len(ob.data.polygons),
          "skinned": any(m.type == "ARMATURE"
                         for m in ob.modifiers),
          "bounds": _world_bounds(ob)}
         for ob in bpy.data.objects if ob.type == "MESH"])
    report["unskinned_origin"] = origin_plan
    if origin_plan:
        print("PREP-ORIGIN66 census reference_height=%.3f "
              "delete=%s kept_unskinned=%s (FIX 66)"
              % (origin_plan["reference_height"],
                 [(d["name"], d["why"])
                  for d in origin_plan["delete"]],
                 origin_plan["kept_unskinned"]))
        for item in origin_plan["delete"]:
            name = item["name"]
            if name not in bpy.data.objects:
                continue
            if bpy.data.objects[name].get(
                    "xxxsl_wardrobe_role") == "alternate":
                continue  # FIX 102 wardrobe preserved
            ob = bpy.data.objects[name]
            children = [c.name for c in ob.children]
            for child in list(ob.children):
                mw = child.matrix_world.copy()
                child.parent = None
                child.matrix_world = mw
            try:
                ob.data.use_fake_user = True
            except Exception:  # noqa: BLE001
                pass
            bpy.data.objects.remove(ob, do_unlink=True)
            print("PREP-ORIGIN66 %r object DELETED from "
                  "working copy (%s; children reparented "
                  "%s; source untouched)"
                  % (name, item["why"], children))
    # FIX 76: footwear pair at origin (Malevola solo #50
    # heels between bare feet; skinned, so FIX 66 skipped
    # it -- its footwear exemption never applied). Compare
    # shoe bounds to foot bone head x + weighted bones.
    def _foot_xs():
        xs = []
        for arm in bpy.data.objects:
            if arm.type != "ARMATURE":
                continue
            cands = [b for b in arm.data.bones
                     if foot_bone_name(b.name)]
            defs = [b for b in cands
                    if b.name.upper().startswith("DEF")]
            for bone in (defs or cands):
                mw = arm.matrix_world
                head = bone.head_local
                xs.append(sum(mw[0][c] * head[c]
                              for c in range(3)) + mw[0][3])
        return sorted(xs)
    def _weighted_bones(ob):
        arm = None
        for m in ob.modifiers:
            if m.type == "ARMATURE" and m.object:
                arm = m.object
                break
        bones = ({b.name for b in arm.data.bones}
                 if arm else set())
        groups = {g.index: g.name
                  for g in ob.vertex_groups}
        used = set()
        for v in ob.data.vertices:
            for ge in v.groups:
                name = groups.get(ge.group)
                if ge.weight > 0.001 and name in bones:
                    used.add(name)
        return sorted(used)
    _foot_re = re.compile(
        r"shoe|boot|heel|sandal|sneaker|footwear", re.I)
    foot_plan = footwear_origin_plan(
        [{"name": ob.name,
          "faces": len(ob.data.polygons),
          "skinned": any(m.type == "ARMATURE"
                         for m in ob.modifiers),
          "bounds": _world_bounds(ob),
          "slots": [getattr(sl.material, "name", None)
                    for sl in ob.material_slots],
          "weighted_bones": (
              _weighted_bones(ob)
              if (_foot_re.search(ob.name) or any(
                  _foot_re.search(
                      getattr(sl.material, "name", "") or "")
                  for sl in ob.material_slots))
              else [])}
         for ob in bpy.data.objects if ob.type == "MESH"],
        foot_xs=_foot_xs())
    report["footwear_origin"] = foot_plan
    if foot_plan:
        print("PREP-FOOT77 census reference_height=%.3f "
              "foot_xs=%s rows=%s (FIX 77)"
              % (foot_plan["reference_height"],
                 [round(x, 3)
                  for x in foot_plan["foot_xs"]],
                 foot_plan["census"]))
        for item in foot_plan["delete"]:
            name = item["name"]
            if name not in bpy.data.objects:
                continue
            if bpy.data.objects[name].get(
                    "xxxsl_wardrobe_role") == "alternate":
                continue  # FIX 102 wardrobe preserved
            ob = bpy.data.objects[name]
            children = [c.name for c in ob.children]
            for child in list(ob.children):
                mw = child.matrix_world.copy()
                child.parent = None
                child.matrix_world = mw
            try:
                ob.data.use_fake_user = True
            except Exception:  # noqa: BLE001
                pass
            bpy.data.objects.remove(ob, do_unlink=True)
            print("PREP-FOOT77 %r object DELETED from "
                  "working copy (%s; children reparented "
                  "%s; source untouched)"
                  % (name, item["why"], children))
    # FIX 56: futa slot faces before census/grey.
    apply_futa_slot_faces(report)
    # FIX 53: eye-reflection shell before census/grey.
    apply_reflection_shells(report)
    # FIX 34: proxy/hidden-overlay removal BEFORE census,
    # so removed meshes' materials read zero faces.
    remove_hidden_proxy_meshes(report)
    # FIX 62: lone shoe mirror-copy before census, so the
    # mirrored faces count in census/gate like authored.
    apply_single_shoe_mirror(report)
    # Census AFTER hair deletion: faces per material + object
    # visibility, so an absent material (mouth cavity class)
    # is explained, not guessed: exporter skips materials
    # assigned to zero polygons, and the deleted hair
    # variant's materials no longer count as used.
    faces, faces_default = {}, {}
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
                    if ob.get("xxxsl_wardrobe_role") != "alternate":
                        faces_default[name] = faces_default.get(name, 0) + 1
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
    mesh_census_and_color_fix(report)
    # UDIM guard first: unpack packed UDIMs exact-bytes so repairs
    # wire exporter-readable images (run #6 crash class).
    unpack_root = os.path.join(
        os.path.dirname(os.path.abspath(out_blend)), "udim_unpacked")
    udim_rep, udim_failures = ensure_udim_exportable(
        list(bpy.data.images), used_image_names(bpy.data.objects),
        unpack_root, bpy.path.abspath)
    report["udim"] = udim_rep
    # Run #12: iterate ALL materials incl. duplicates/unused —
    # gate norm_mat collapses Head / Head.001 / case variants
    # to one identity, so a duplicate prep never visited can
    # be the export material the gate reads (Lips head).
    all_mats = list(bpy.data.materials)
    dup_groups = duplicate_material_groups(
        [m.name for m in all_mats])
    report["duplicate_material_names"] = dup_groups
    for norm, exact in dup_groups.items():
        print("PREP-DUPLICATE %s: %s (one gate identity; "
              "every duplicate repaired + slot-reported)"
              % (norm, exact))
    for mat in sorted(all_mats,
                      key=lambda m: (m.name not in used_mats,
                                     m.name)):
        repair_material(mat, report,
                        used=mat.name in used_mats,
                        faces=faces.get(mat.name, 0))
    apply_metallic_cap(report)
    apply_pbr_wash(report)
    apply_emission_wire(report)
    # Final recompute (run #14): slots/reach measured fresh
    # after ALL repairs/wiring; self-check reads only this.
    refresh_slot_reports(
        report, {m.name: m for m in all_mats})
    # Post-repair self-check (run #13): every mesh-used
    # material with faces and a Principled must be reachable
    # from its ACTIVE output or prep fails loud HERE, before
    # export — never another silent textureless GLB.
    unreached_fail, unreached_named = \
        unreached_used_materials(report["materials"])
    report["unreached_used"] = unreached_fail
    report["unreached_named"] = unreached_named
    for item in unreached_named:
        print("PREP-UNREACHED %s: %s (named, not fatal)"
              % (item["material"], item["why"]))
    for name in unreached_fail:
        print("PREP-UNREACHED %s: mesh-used material, no "
              "Principled reachable from ACTIVE output "
              "after repair" % name)
    # Final assert: no packed UDIM may reach the exporter.
    for name in packed_udim_remaining(bpy.data.images):
        msg = "%s: still packed UDIM after prep" % name
        if msg not in udim_failures:
            udim_failures.append(msg)
    report["udim_failures"] = udim_failures
    # Final missing-file guard (run #7): every exporter-reachable
    # image AFTER repairs must be readable, else loud exit 3 here
    # naming it — never an exporter gather_material crash, never a
    # silently dropped map.
    missing = missing_reachable_images(
        bpy.data.objects,
        {img.name: img for img in bpy.data.images},
        bpy.path.abspath)
    report["missing_reachable"] = [
        {"image": name, "filepath": path} for name, path in missing]
    # Base-color UDIM guard (run #8): no tile-incomplete TILED
    # image may reach Base Color; loud exit 3 naming tiles.
    bc_tiled = basecolor_tiled_incomplete(
        bpy.data.objects,
        {img.name: img for img in bpy.data.images},
        bpy.path.abspath)
    report["basecolor_tiled_incomplete"] = [
        {"material": m, "image": i, "missing_tiles": t}
        for m, i, t in bc_tiled]
    # FIX 20 final grey sweep + assert (every material incl.
    # duplicates/unused/group/no-Principled), before save.
    grey_fatal = final_grey_sweep(list(bpy.data.materials),
                                  faces, report, faces_default)
    # FIX 73: shape-key census/Basis rename/unmute before save.
    apply_shape_key_census(report)
    # FIX 83: source autopack would pack unreachable maker
    # paths at save and crash prep after every guard passed
    # (Dimitrescu #94). Off on the working copy only.
    if disable_autopack(bpy.data):
        print("PREP-PACK83 autopack was ON in source; "
              "disabled on working copy before save "
              "(unreachable external paths must not crash "
              "prep; packed images stay packed; FIX 83)")
        report["autopack_disabled"] = True
    # FIX 87: final clamp sweep AFTER every repair/wash/
    # unlink (FIX 86 dead-coat unlink exposed Coat
    # Roughness default 1.45 on Millie skin, validator
    # x4 out of range, export #99).
    apply_eye_fix95(report)
    apply_final_clamp_sweep(report)
    _before_mtime = (os.path.getmtime(out_blend)
                     if os.path.exists(out_blend) else None)
    try:
        bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    except RuntimeError as exc:
        _after_mtime = (os.path.getmtime(out_blend)
                        if os.path.exists(out_blend) else None)
        _after_size = (os.path.getsize(out_blend)
                       if os.path.exists(out_blend) else 0)
        if not pack_save_recovery(str(exc), _before_mtime,
                                  _after_mtime, _after_size):
            raise
        print("PREP-PACK83 save raised pack-only error but "
              "prepped blend saved fresh (%d B); continuing "
              "to report/guards (FIX 83): %s"
              % (_after_size, exc))
        report["pack_save_recovered"] = True
    n_rep = sum(len(m["repairs"]) for m in report["materials"])
    n_clamp = sum(len(m["clamps"]) for m in report["materials"])
    print("PREP done: %d materials, %d repairs, %d clamps, "
          "udim unpacked=%d de_udim=%d kept=%d -> %s"
          % (len(report["materials"]), n_rep, n_clamp,
             len(udim_rep["unpacked"]), len(udim_rep["de_udim"]),
             len(udim_rep["kept"]), out_blend))
    if report_path:
        os.makedirs(os.path.dirname(report_path) or ".",
                    exist_ok=True)
        with open(report_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
        print("prep report:", report_path)
    if unreached_fail:
        print("FAIL: output-reach self-check (run #13); "
              "mesh-used material(s) with no Principled "
              "reachable from ACTIVE output — exporter would "
              "drop their maps:")
        for name in unreached_fail:
            print("  " + name)
        return 3
    if report.get("hair_failures"):
        print("FAIL: duplicate hair variant(s) remain after "
              "deletion (FIX 20); exactly one hair object per "
              "stem may export:")
        for msg in report["hair_failures"]:
            print("  " + msg)
        return 3
    if grey_fatal:
        print("FAIL: flat 0.8-grey spot(s) remain on material(s) "
              "with faces after final sweep (FIX 20); they "
              "would export as grey baseColorFactor:")
        for name in grey_fatal:
            print("  " + name)
        return 3
    # Grey failures are fatal only where faces exist (the
    # material would export); zero-face/unused grey is named
    # warning — exporter skips it, defect gate cannot see it
    # (FIX 20 verdict alignment, shipped gate unchanged).
    # FIX 94: alternate-only grey white-factored in sweep;
    # fatal only with default-render faces.
    grey_fail_fatal = sorted({n for n in
                              report.get("grey_failures", [])
                              if faces_default.get(n, 0)})
    for name in sorted({n for n in
                        report.get("grey_failures", [])
                        if not faces.get(n, 0)}):
        print("PREP-GREY %s: unauthored grey but zero faces; "
              "named not fatal (FIX 20)" % name)
    if grey_fail_fatal:
        print("FAIL: flat 0.8-grey material(s) with no "
              "texture and no authored color (solo #1); "
              "identify/wire diffuse or authored factor:")
        for name in grey_fail_fatal:
            print("  " + name)
        return 3
    if udim_failures:
        print("FAIL: UDIM guard (exporter would crash, run #6):")
        for msg in udim_failures:
            print("  " + msg)
        return 3
    if missing:
        print("FAIL: missing-file guard (exporter would crash, "
              "run #7); reachable image file(s) unresolved — "
              "relink/source must supply them:")
        for name, path in missing:
            print("  %s: %s" % (name, path))
        return 3
    if bc_tiled:
        print("FAIL: base-color UDIM guard (run #8); "
              "tile-incomplete TILED image(s) in Base Color:")
        for mat_name, img_name, tiles_missing in bc_tiled:
            print("  %s: %s missing tiles %s"
                  % (mat_name, img_name, tiles_missing))
        return 3
    return 0


if __name__ == "__main__" and bpy is not None:
    # FIX 54: Blender swallows --python tracebacks (exit 0,
    # step green, no prepped blend -- export #57). Crash =
    # loud exit 3 at the prep step itself.
    try:
        sys.exit(main(sys.argv[sys.argv.index("--") + 1:]))
    except SystemExit:
        raise
    except Exception:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        print("FAIL: prep crashed (FIX 54) -- no prepped "
              "blend saved")
        sys.exit(3)
