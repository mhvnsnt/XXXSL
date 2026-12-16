# relink_textures.py — run INSIDE Blender on a WORKING COPY blend.
# Usage:
#   blender -b <source.blend> --python relink_textures.py -- \
#       <textures_dir> <working_copy.blend> [report.json]
#
# External image paths in downloaded blends often point at the maker's
# machine. Matching, in order (industry-standard relink ladder):
#   1. exact basename (case-insensitive)
#   2. UDIM tile pattern (<UDIM> placeholder / .1001. tile files)
#   3. same stem, different image extension (.png/.tga/.jpg/.dds/...)
# Packed images are left alone. The source blend is never saved; the
# relinked scene is saved as the working copy for export.
#
# UDIM NORMALIZE (fixed 2026-12-14 after Shadowheart run #4):
# ROOT CAUSE was ours: find_match spliced "<UDIM>" into the full
# candidate path at the tile's BASENAME offset, mangling
# /home/runner/work/.../Xi Yue_Rh_1001.jpg into
# /home/runn1001ork/.../Xi Yue_Rh_1001.jpg; the Khronos exporter
# then faithfully failed to read that path in __encode_unhappy_udim.
# find_match now splices via udim_placeholder_path (basename-safe).
# Defense in depth, because maker blends also carry source=TILED
# images naming the literal first tile instead of the placeholder,
# and the exporter's unhappy-UDIM path loads filepath_raw from disk
# (packing alone does not bypass it):
# So every resolved TILED / <UDIM> image is normalized here:
#   single tile 1001 on disk -> de-UDIM: source=FILE, filepath=the
#     actual tile file (exporter then reads image.pixels, exact
#     texture, no degradation);
#   multi-tile (or single non-1001 tile) -> keep TILED, filepath AND
#     filepath_raw carry the literal <UDIM> placeholder the exporter
#     substitutes correctly.
# NEVER PACK A UDIM (fixed 2026-12-14 after Shadowheart run #6):
# fix-3 pack()ed kept tiles; prep then direct-wired packed UDIMs
# into Principled slots and export crashed x7 "UDIM packed images
# are not supported for export" + AssertionError. Exporter source
# (encode_image.py __encode_from_image_tile): tile bytes are read
# from filepath_raw with <UDIM> substituted; a packed tile whose
# file is not on disk yields b'' -> empty image -> crash. So a
# packed TILED image is UNPACKED here: exact packed bytes per tile
# written under <working blend dir>/udim_unpacked/<image>/, packed
# data cleared, placeholder repointed at those files. Packed
# non-UDIM images are still left alone (exporter reads those).
# Counts are reported loud: de_udim / udim_kept / unpacked_now.
#
# NORMALIZED-STEM RUNG (fixed 2026-12-14 after Shadowheart run #7):
# blend references Head_N.tif / Body_N.tif; the shipped package
# carries the same maps as HeadN.jpg / BodyN.jpg (manifest
# models_source_library/manifests/shadowheart.json). Basename, UDIM
# and same-stem rungs all miss (head_n != headn), the images read as
# unused warnings here, prep then wired them into Principled Normal
# slots and the exporter crashed on the missing files. Ladder rung 4:
# alphanumeric-only stem equality (separators _-. and spaces dropped,
# case folded) — head_n == headn. Ambiguity guard: several candidate
# files with DIFFERENT bytes -> no match (loud), never guess a map;
# identical-byte duplicates resolve to the extension-ranked first.
# collect_used_images also recurses into GROUP node trees now: a
# texture used only inside a group was invisible to the used check.
#
# FAIL RULE (fixed 2026-12-14 after Shadowheart run 49363525324):
# only images actually USED by material node trees of mesh objects in
# the scene can fail the run (exit 3, listed with object/material).
# Unused/orphan datablocks, Render Result, Viewer Node and
# compositor-only images are loud WARNINGs, not failures — downloaded
# blends routinely carry orphan image datablocks whose files were
# never shipped, and they cannot affect the export. A used texture is
# never invented and never silently dropped.
import hashlib
import json
import os
import re
import sys

try:
    import bpy
except ImportError:  # unit tests import the pure functions only
    bpy = None

IMAGE_EXTS = (".png", ".tga", ".jpg", ".jpeg", ".dds", ".exr",
              ".tif", ".tiff", ".bmp", ".webp", ".hdr")
# Preferred order when several same-stem files exist.
EXT_RANK = {ext: i for i, ext in enumerate(IMAGE_EXTS)}
SPECIAL_NAMES = {"render result", "viewer node"}
TILE_RE = re.compile(r"[._](1\d{3})(?=[._]|$)")


def norm_name(path):
    return os.path.basename((path or "").replace("\\", "/")).lower()


def stem_of(name):
    return os.path.splitext(name)[0]


def norm_stem(name):
    """Alphanumeric-only lower stem: Head_N.tif -> headn == HeadN.jpg.
    Maker renames that only move separators/case/extension still
    name the same map (Shadowheart run #7)."""
    return re.sub(r"[^a-z0-9]", "", stem_of(name.lower()))


def build_index(tex_dir):
    """Index every file under tex_dir by basename, stem, norm stem."""
    by_basename, by_stem, by_norm = {}, {}, {}
    for dirpath, _dirs, files in os.walk(tex_dir):
        for name in sorted(files):
            full = os.path.join(dirpath, name)
            by_basename.setdefault(name.lower(), []).append(full)
            by_stem.setdefault(stem_of(name.lower()), []).append(full)
            by_norm.setdefault(norm_stem(name), []).append(full)
    return {"by_basename": by_basename, "by_stem": by_stem,
            "by_norm": by_norm}


def _rank(paths):
    return sorted(paths, key=lambda p: (
        EXT_RANK.get(os.path.splitext(p.lower())[1], 99), len(p), p))


def _udim_candidates(base, index):
    """Files matching a UDIM reference, e.g. tex.<UDIM>.png or
    tex.1001.png -> tex.1001.png / tex.1002.png / tex.<UDIM>.png."""
    stem = stem_of(base)
    ext = os.path.splitext(base)[1]
    if "<udim>" in stem:
        prefix = stem.split("<udim>")[0].rstrip("._")
    else:
        m = TILE_RE.search(stem)
        if not m:
            return []
        prefix = stem[:m.start()]
    hits = []
    for cand_stem, paths in index["by_stem"].items():
        if not cand_stem.startswith(prefix):
            continue
        rest = cand_stem[len(prefix):]
        if rest in ("", ".<udim>", "_<udim>") or TILE_RE.fullmatch(
                rest if rest[:1] in "._" else "." + rest):
            hits.extend(paths)
    same_ext = [p for p in hits if p.lower().endswith(ext)]
    return _rank(same_ext or hits)


def find_match(filepath, index):
    """Return (path, method, n_candidates) or (None, None, 0).
    For UDIM tile sets the returned path carries the <UDIM>
    placeholder Blender expects for tiled images."""
    base = norm_name(filepath)
    if not base:
        return None, None, 0
    hits = index["by_basename"].get(base)
    if hits:
        return _rank(hits)[0], "basename", len(hits)
    hits = _udim_candidates(base, index)
    if hits:
        # Placeholder via udim_placeholder_path, which splices at the
        # BASENAME offset. The old code applied the basename span to
        # the full path, mangling /home/runner/work/... into
        # /home/runn1001ork/... (Shadowheart run #4 root cause).
        return udim_placeholder_path(hits[0]), "udim", len(hits)
    hits = [p for p in index["by_stem"].get(stem_of(base), [])
            if os.path.splitext(p.lower())[1] in IMAGE_EXTS]
    if hits:
        return _rank(hits)[0], "stem-ext", len(hits)
    # Rung 4 (run #7): normalized stem, Head_N.tif -> HeadN.jpg.
    # Several candidates are accepted only if byte-identical;
    # different bytes under one normalized stem is ambiguous and
    # must fail loud, never guess which map the maker meant.
    hits = [p for p in index.get("by_norm", {}).get(norm_stem(base),
                                                    [])
            if os.path.splitext(p.lower())[1] in IMAGE_EXTS]
    if hits:
        ranked = _rank(hits)
        if len(ranked) > 1:
            digests = set()
            for path in ranked:
                with open(path, "rb") as fh:
                    digests.add(hashlib.sha256(fh.read()).hexdigest())
            if len(digests) > 1:
                return None, "stem-normalized-ambiguous", len(ranked)
        return ranked[0], "stem-normalized", len(ranked)
    return None, None, 0


def tile_files(filepath, index):
    """[(tile_number, path)] for tile files on disk matching this
    reference, one per tile number, extension-ranked."""
    seen = {}
    for path in _udim_candidates(norm_name(filepath), index):
        m = TILE_RE.search(os.path.basename(path))
        if m:
            seen.setdefault(int(m.group(1)), path)
    return sorted(seen.items())


def udim_placeholder_path(tile_path):
    """Actual tile path -> same path with <UDIM> for the tile number."""
    folder, base = os.path.split(tile_path)
    m = TILE_RE.search(base)
    if not m:
        return tile_path
    return os.path.join(folder, base[:m.start(1)] + "<UDIM>"
                        + base[m.end(1):])


def normalize_decision(source, filepath, tiles):
    """Pure decision: 'de-udim', 'keep-tiled', or None (not UDIM).
    tiles = [(number, path)] on disk."""
    if source != "TILED" and "<udim>" not in (filepath or "").lower():
        return None
    if len(tiles) == 1 and tiles[0][0] == 1001:
        return "de-udim"
    if not tiles and "<udim>" not in (filepath or "").lower() \
            and not TILE_RE.search(
                os.path.basename((filepath or "").replace("\\", "/"))):
        # TILED datablock resolved to a plain file (run #7:
        # Head_N.tif -> HeadN.jpg): no tiles exist, so it is a
        # plain FILE image; keeping TILED invites exporter UDIM
        # handling on a non-UDIM name.
        return "de-udim"
    return "keep-tiled"


def apply_normalize(img, tiles):
    """Normalize one resolved image in place. Returns action taken
    ('de-udim' / 'keep-tiled' / None). Duck-typed for unit tests:
    img needs .name/.source/.filepath and optionally .filepath_raw,
    .reload(), .pack()."""
    action = normalize_decision(getattr(img, "source", ""),
                                getattr(img, "filepath", ""), tiles)
    if action is None:
        return None
    if action == "de-udim":
        img.source = "FILE"
        if tiles:
            img.filepath = tiles[0][1]
        # no tiles: plain resolved file stays (run #7 HeadN.jpg)
        if "<UDIM>" in img.name:
            img.name = img.name.replace("<UDIM>", "1001")
    else:
        # Placeholder in both filepath and filepath_raw: the exporter
        # substitutes <UDIM> in filepath_raw; a literal 1001 there is
        # what it mangles.
        placeholder = udim_placeholder_path(tiles[0][1]) if tiles \
            else img.filepath
        img.source = "TILED"
        img.filepath = placeholder
        try:
            img.filepath_raw = placeholder
        except Exception:  # noqa: BLE001 - filepath already set
            pass
    try:
        img.reload()
    except Exception:  # noqa: BLE001 - caller reports via entry
        pass
    return action


def is_packed(img):
    return getattr(img, "packed_file", None) is not None or bool(
        getattr(img, "packed_files", None))


def write_packed_tiles(img, unpack_root):
    """Write a packed UDIM image's exact tile bytes to disk.
    Returns [(tile_number, path)]. Duck-typed: img.packed_files[]
    with .filepath/.tile_number/.packed_file.data (Blender 5.0), or
    a lone img.packed_file.data for a single packed tile."""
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
                base = "%s_%d.png" % (stem_of(img.name), tile)
            path = os.path.join(folder, base)
            with open(path, "wb") as fh:
                fh.write(pf.packed_file.data)
            written.append((int(tile), path))
    elif getattr(img, "packed_file", None) is not None:
        base = norm_name(img.filepath) or img.name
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


def clear_packed(img, final_path, source):
    """Clear packed data, then restore the final filepath: Blender's
    unpack() resets filepath to //textures/<name> (verified 5.0.1),
    which may not be where the exact tile bytes were written."""
    try:
        img.unpack()
    except Exception:  # noqa: BLE001 - guard in prep re-checks
        pass
    img.source = source
    img.filepath = final_path
    try:
        img.filepath_raw = final_path
    except Exception:  # noqa: BLE001 - filepath already set
        pass
    try:
        img.reload()
    except Exception:  # noqa: BLE001 - caller reports via entry
        pass


def path_exists(filepath):
    """Existence check that understands <UDIM> placeholders."""
    if not filepath:
        return False
    if "<udim>" in filepath.lower():
        pattern = re.sub(r"<udim>", r"1\\d{3}", filepath,
                         flags=re.IGNORECASE)
        folder = os.path.dirname(filepath) or "."
        if not os.path.isdir(folder):
            return False
        rx = re.compile("^" + re.escape(os.path.basename(pattern))
                        .replace(re.escape(r"1\d{3}"), r"1\d{3}") + "$",
                        re.IGNORECASE)
        return any(rx.match(n) for n in os.listdir(folder))
    return os.path.exists(filepath)


def collect_used_images(objects):
    """Map image name -> [(object_name, material_name)] for images
    used by material node trees of mesh objects in the scene.
    Recurses into GROUP node trees (run #7: a texture used only
    inside a group was invisible here, read as an unused warning,
    then prep wired it and the exporter crashed on its file)."""
    used = {}

    def scan(tree, obj_name, mat_name, seen):
        if tree is None or id(tree) in seen:
            return
        seen.add(id(tree))
        for node in tree.nodes:
            if getattr(node, "type", None) == "TEX_IMAGE":
                img = getattr(node, "image", None)
                if img is not None:
                    used.setdefault(img.name, []).append(
                        (obj_name, mat_name))
            elif getattr(node, "type", None) == "GROUP":
                scan(getattr(node, "node_tree", None),
                     obj_name, mat_name, seen)

    for obj in objects:
        if getattr(obj, "type", None) != "MESH":
            continue
        for slot in getattr(obj, "material_slots", []) or []:
            mat = getattr(slot, "material", None)
            tree = getattr(mat, "node_tree", None) if mat else None
            if tree is not None:
                scan(tree, obj.name, mat.name, set())
    return used


def non_carried_missing_role(name, filepath=""):
    """Pure (FIX 52): bump/height/displacement maps have NO glTF
    texture slot (Khronos exporter drops Bump-node chains whole),
    same documented class as gloss/specular (FIX 46/50) and
    emission-strength (FIX 42). Zarya export #55: package ships
    zarya_D_1004/zarya_R_1004 for Arms but maker referenced DAZ
    Victoria8ArmsB_1004.jpg (capital-B bump suffix) never shipped;
    relink exit 3 on a map that cannot ship anyway. Returns
    'bump' for bump-class names, else None. Diffuse/normal/
    roughness/alpha/unknown missing still FAIL loud."""
    for cand in (name or "", os.path.basename(filepath or "")):
        stem = re.sub(r"\.\d+$", "", cand)
        stem = re.sub(r"\.(png|jpe?g|tga|dds|bmp|webp|tiff?|exr|hdr)$",
                      "", stem, flags=re.I)
        stem = re.sub(r"[._]<UDIM>$", "", stem, flags=re.I)
        stem = re.sub(r"[._]1\d{3}$", "", stem)
        tokens = [t.lower() for t in re.split(r"[^A-Za-z0-9]+", stem) if t]
        if tokens and tokens[-1] in ("b", "bump", "height",
                                     "displacement", "disp"):
            return "bump"
        if len(stem) >= 2 and stem[-1] == "B" and stem[-2].islower():
            return "bump"
    return None


def split_non_carried_missing(report):
    """Pure (FIX 52): move bump-class used-missing entries to
    report['non_carried_missing'] ONLY when every using material
    also has a resolved (relinked/already_ok/packed) image --
    proof the material itself ships textured and only the
    non-carried bump is absent. Anything else stays used_missing
    and fails. Returns moved entries."""
    resolved_mats = set()
    for key in ("relinked", "already_ok", "packed"):
        for e in report.get(key, []):
            for u in e.get("used_by", []):
                resolved_mats.add(tuple(u))
    moved, kept = [], []
    for e in report.get("used_missing", []):
        role = non_carried_missing_role(e.get("image"),
                                        e.get("filepath"))
        users = [tuple(u) for u in e.get("used_by", [])]
        if role and users and all(u in resolved_mats for u in users):
            e = dict(e, non_carried_role=role,
                     reason="bump-class map, no glTF slot, file "
                            "not shipped; using material(s) "
                            "resolved textured (FIX 52)")
            moved.append(e)
        else:
            kept.append(e)
    report["used_missing"] = kept
    report.setdefault("non_carried_missing", []).extend(moved)
    return moved


def split_hidden_missing(report, hidden_objects):
    """Pure (FIX 89): Lara export #101 relink exit 3 on 296
    used-missing, ALL under 'Textures/Outfit/Rise of the
    Tomb Raider/...' -- the ROTR outfit texture pack part 2
    is MISSING from the source package (manifest gap); the
    five shipped packs relinked 316. Those ROTR outfits are
    alternate wardrobe beside the visible default. A missing
    image used ONLY by hide_render meshes cannot be the
    visible default: move it to report['hidden_missing']
    (loud), prep then deletes those hidden meshes (FIX 89
    PREP-HIDDENMISS89) so they cannot ship broken. Missing
    used by ANY visible mesh stays used_missing and fails
    exit 3 exactly as before. Returns moved entries."""
    hidden = set(hidden_objects or [])
    moved, kept = [], []
    for e in report.get("used_missing", []):
        users = [tuple(u) for u in e.get("used_by", [])]
        if users and all(u[0] in hidden for u in users):
            e = dict(e, reason="used only by hide_render "
                               "mesh(es); texture pack not "
                               "shipped, prep deletes the "
                               "hidden mesh(es) (FIX 89)")
            moved.append(e)
        else:
            kept.append(e)
    report["used_missing"] = kept
    report.setdefault("hidden_missing", []).extend(moved)
    return moved


def is_special(img):
    if img.name.lower() in SPECIAL_NAMES:
        return True
    return getattr(img, "source", "") in ("VIEWER", "GENERATED") \
        and not img.filepath


def main(argv):
    tex_dir, out_blend = argv[0], argv[1]
    report_path = argv[2] if len(argv) > 2 else None
    index = build_index(tex_dir)
    used = collect_used_images(bpy.data.objects)
    report = {"relinked": [], "used_missing": [], "warnings": [],
              "already_ok": [], "packed": [], "de_udim": [],
              "udim_kept": [], "unpacked_now": []}
    unpack_root = os.path.join(
        os.path.dirname(os.path.abspath(out_blend)), "udim_unpacked")

    def normalize(img, entry):
        """UDIM-normalize a resolved image; record + print loud.
        A packed UDIM is unpacked exact-bytes to udim_unpacked/
        first (run #6: packed UDIM crashes the exporter)."""
        if normalize_decision(getattr(img, "source", ""),
                              getattr(img, "filepath", ""),
                              [(1001, "")]) is None:
            return
        packed_tiles = []
        if is_packed(img):
            packed_tiles = write_packed_tiles(img, unpack_root)
        tiles = tile_files(img.filepath, index)
        own = bpy.path.abspath(img.filepath)
        m = TILE_RE.search(os.path.basename(own))
        if m and os.path.exists(own):
            # Prefer the image's own resolved tile file over a
            # same-pattern copy elsewhere in the textures tree.
            num = int(m.group(1))
            tiles = [(t, own if t == num else p) for t, p in tiles]
            if num not in [t for t, _ in tiles]:
                tiles = sorted(tiles + [(num, own)])
        if packed_tiles:
            # Packed bytes are the source floor; they win over any
            # same-pattern disk copy.
            tiles = packed_tiles
        action = apply_normalize(img, tiles)
        if action is None:
            return
        if packed_tiles:
            clear_packed(img, img.filepath, img.source)
            entry["unpacked_tiles"] = [p for _, p in packed_tiles]
            report["unpacked_now"].append(entry)
            print(f"UNPACKED {img.name}: {len(packed_tiles)} packed "
                  f"UDIM tile(s) -> {img.filepath} "
                  "(packed UDIM crashes exporter, run #6)")
        entry["udim_action"] = action
        entry["tiles"] = [t for t, _ in tiles]
        entry["final_filepath"] = img.filepath
        if action == "de-udim":
            report["de_udim"].append(entry)
            print(f"DE-UDIM {img.name}: plain/single-tile -> "
                  f"source=FILE {img.filepath}")
        else:
            report["udim_kept"].append(entry)
            print(f"UDIM-KEPT {img.name}: tiles "
                  f"{[t for t, _ in tiles]} -> {img.filepath}")

    for img in bpy.data.images:
        users = used.get(img.name, [])
        entry = {"image": img.name, "filepath": img.filepath,
                 "used_by": [list(u) for u in users]}
        if img.packed_file is not None:
            report["packed"].append(entry)
            # Packed TILED images crash the exporter (run #6);
            # normalize unpacks them exact-bytes. Packed non-UDIM
            # images are left alone inside normalize.
            normalize(img, entry)
            continue
        if is_special(img):
            entry["reason"] = "special datablock (Render Result/Viewer)"
            report["warnings"].append(entry)
            print(f"WARNING special image ignored: {img.name}")
            continue
        if not img.filepath:
            if users:
                entry["reason"] = "used image has no filepath"
                report["used_missing"].append(entry)
                print(f"USED-MISSING {img.name}: no filepath, "
                      f"used by {users}")
            else:
                entry["reason"] = "unused image, no filepath"
                report["warnings"].append(entry)
                print(f"WARNING unused image, no filepath: {img.name}")
            continue
        if path_exists(bpy.path.abspath(img.filepath)):
            report["already_ok"].append(entry)
            normalize(img, entry)
            continue
        hit, method, n = find_match(img.filepath, index)
        if hit:
            entry.update({"relinked_to": hit, "method": method,
                          "candidates": n})
            report["relinked"].append(entry)
            print(f"RELINK [{method}] {img.name}: "
                  f"{img.filepath} -> {hit}"
                  + (f" ({n} candidates)" if n > 1 else ""))
            img.filepath = hit
            try:
                img.reload()
            except Exception as exc:  # noqa: BLE001 - report, gate decides
                print(f"RELINK reload failed {img.name}: {exc}")
                entry["reload_error"] = str(exc)
            normalize(img, entry)
        elif users:
            entry["reason"] = (
                "normalized-stem candidates differ in bytes; "
                "ambiguous, refusing to guess (run #7 guard)"
                if method == "stem-normalized-ambiguous" else
                "no basename/UDIM/stem/normalized-stem match "
                "under textures")
            entry["candidates"] = n
            report["used_missing"].append(entry)
            print(f"USED-MISSING {img.name}: {img.filepath} "
                  f"used by {users} ({entry['reason']})")
        else:
            entry["reason"] = "unused/orphan datablock, file not shipped"
            report["warnings"].append(entry)
            print(f"WARNING unused image missing (not shipped, "
                  f"cannot affect export): {img.name}: {img.filepath}")

    for e in split_non_carried_missing(report):
        print(f"NON-CARRIED-MISSING {e['image']}: {e['filepath']} "
              f"used by {e['used_by']} -- bump-class, no glTF "
              f"slot, material resolved textured (FIX 52)")
    # FIX 89: hidden-only missing (Lara ROTR alternate
    # outfits, pack not shipped) is loud, not fatal; prep
    # deletes those hidden meshes. Visible-used missing
    # still fails below.
    _hidden_objs = {ob.name for ob in bpy.data.objects
                    if ob.type == "MESH" and ob.hide_render}
    _visible_objs = {ob.name for ob in bpy.data.objects
                     if ob.type == "MESH" and not ob.hide_render}
    print(f"FIX89 census visible_meshes={len(_visible_objs)} "
          f"hidden_meshes={len(_hidden_objs)}")
    for e in split_hidden_missing(report, _hidden_objs):
        print(f"HIDDEN-MISSING {e['image']}: {e['filepath']} "
              f"used by {e['used_by']} -- hide_render only, "
              f"prep deletes hidden mesh(es) (FIX 89)")
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print(f"working copy saved: {out_blend}")
    print(f"relinked={len(report['relinked'])} "
          f"already_ok={len(report['already_ok'])} "
          f"packed={len(report['packed'])} "
          f"de_udim={len(report['de_udim'])} "
          f"udim_kept={len(report['udim_kept'])} "
          f"unpacked_now={len(report['unpacked_now'])} "
          f"warnings={len(report['warnings'])} "
          f"used_missing={len(report['used_missing'])} "
          f"non_carried_missing="
          f"{len(report.get('non_carried_missing', []))} "
          f"hidden_missing="
          f"{len(report.get('hidden_missing', []))}")
    if report_path:
        os.makedirs(os.path.dirname(report_path) or ".", exist_ok=True)
        with open(report_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
        print(f"relink report: {report_path}")
    if report["used_missing"]:
        print("FAIL: used texture(s) still missing:")
        for e in report["used_missing"]:
            print(f"  {e['image']}: {e['filepath']} used by {e['used_by']}")
        return 3
    print("all USED referenced images resolved "
          f"({len(report['warnings'])} unused warning(s))")
    return 0


if __name__ == "__main__" and bpy is not None:
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:]))
