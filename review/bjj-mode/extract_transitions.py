#!/usr/bin/env python3
"""Extract named GrappleMap transitions (public domain, pinned 032c8f9) for
paired BJJ proofs. Decoder format from upstream persistence.cpp, same as
combat-gaps-fix/worker-b/decode_grapplemap.py. Skips todo/wip/"..." names.
Each pick is pinned by exact name + keyframe count + starting Core heights
so duplicate names cannot silently swap clips."""
import json, pathlib

HERE = pathlib.Path(__file__).parent
SRC = HERE.parents[1] / "combat-gaps-fix/worker-b/grapplemap/GrappleMap.txt"
JOINTS = ["LeftToe","RightToe","LeftHeel","RightHeel","LeftAnkle","RightAnkle",
"LeftKnee","RightKnee","LeftHip","RightHip","LeftShoulder","RightShoulder",
"LeftElbow","RightElbow","LeftWrist","RightWrist","LeftHand","RightHand",
"LeftFingers","RightFingers","Core","Neck","Head"]

def b62(c):
    if 'a' <= c <= 'z': return ord(c) - 97
    if 'A' <= c <= 'Z': return ord(c) - 65 + 26
    return ord(c) - 48 + 52

def decode_frame(s):
    s = ''.join(s.split())
    assert len(s) == 2 * 23 * 3 * 2, len(s)
    vals = [(b62(s[i]) * 62 + b62(s[i+1])) / 1000 for i in range(0, len(s), 2)]
    players, k = [], 0
    for _ in range(2):
        joints = {}
        for j in JOINTS:
            joints[j] = [round(vals[k] - 2, 3), round(vals[k+1], 3),
                         round(vals[k+2] - 2, 3)]
            k += 3
        players.append(joints)
    return players

def parse(text):
    seqs, desc, frames = [], [], []
    lines, i = text.splitlines(), 0
    def flush():
        nonlocal desc, frames
        if frames:
            seqs.append({"desc": desc, "frames": frames})
        desc, frames = [], []
    while i < len(lines):
        if lines[i].startswith("    "):
            frames.append(decode_frame("".join(lines[i:i+4]))); i += 4
        else:
            if frames: flush()
            desc.append(lines[i]); i += 1
    flush()
    return seqs

# slug, exact GrappleMap name, keyframes, start Core heights [p0,p1], cam_dir
# cam_dir: per-position framing only (ground = lower/wider); posing unchanged.
PICKS = [
    ("01-takedown-entry", "to double leg",            4, [1.17, 1.16], [0.62, 0.34, 0.80]),
    ("02-guard-pass",     "x pass",                   5, [0.76, 0.10], [0.70, 0.55, 0.70]),
    ("03-side-control",   "top lands in side control",4, [0.46, 0.10], [0.70, 0.55, 0.70]),
    ("04-mount",          "top gets mount",           4, [0.48, 0.11], [0.70, 0.55, 0.70]),
    ("05-back-take",      "sprawl and circle to back",7, [0.61, 0.20], [0.70, 0.50, 0.70]),
    ("06-sweep",          "sweep",                    9, [0.10, 0.52], [0.70, 0.55, 0.70]),
    ("07-armbar",         "armbar",                   8, [0.57, 0.16], [0.70, 0.55, 0.70]),
]

def main():
    seqs = parse(SRC.read_text())
    trans = [(i, s) for i, s in enumerate(seqs) if len(s["frames"]) >= 2]
    print(f"sequences={len(seqs)} transitions={len(trans)}")
    out_dir = HERE / "data"; out_dir.mkdir(exist_ok=True)
    manifest = []
    for slug, name, nframes, core_y, cam_dir in PICKS:
        assert not any(x in name for x in ("todo", "wip", "..."))
        hits = [(i, s) for i, s in trans
                if s["desc"] and s["desc"][0].replace("\\n", " ").strip() == name
                and len(s["frames"]) == nframes
                and [round(s["frames"][0][p]["Core"][1], 2) for p in range(2)] == core_y]
        assert len(hits) == 1, (slug, name, len(hits))
        idx, s = hits[0]
        pts = [j for fr in s["frames"] for p in fr for j in p.values()]
        bbox = {"min": [min(p[a] for p in pts) for a in range(3)],
                "max": [max(p[a] for p in pts) for a in range(3)]}
        data = {"slug": slug, "name": name, "desc": s["desc"],
                "sequence_index": idx, "cam_dir": cam_dir,
                "bbox": bbox, "frames": s["frames"]}
        (out_dir / f"{slug}.json").write_text(json.dumps(data))
        manifest.append({k: data[k] for k in
                         ("slug", "name", "desc", "sequence_index", "bbox")})
        manifest[-1]["keyframes"] = nframes
        print(slug, "|", name, "|", nframes, "keyframes | seq", idx, "|", s["desc"])
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print("wrote", len(manifest), "transitions to", out_dir)

if __name__ == "__main__":
    main()
