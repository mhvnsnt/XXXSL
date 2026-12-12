#!/usr/bin/env python3
"""Encode rendered PNG frames (/tmp/bjj-frames/<slug>/f%04d.png, 20fps)
to bright H.264 MP4 960x540 + final-position still PNG in this folder,
then frame-audit each MP4: consecutive-frame mean abs diff (160x90 gray),
no frozen frames. Writes audit.json. Frames stay in /tmp, never workspace."""
import json, pathlib, subprocess, sys
import numpy as np

HERE = pathlib.Path(__file__).parent
FRAMES = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/bjj-frames")
SLUGS = [p.stem for p in sorted((HERE / "data").glob("*.json"))]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL", cmd[0], r.stderr[-500:]); sys.exit(1)
    return r.stdout

audit = json.loads((HERE / "audit.json").read_text()) if (HERE / "audit.json").exists() else {}
for slug in SLUGS:
    src = FRAMES / slug
    pngs = sorted(src.glob("f*.png"))
    mp4 = HERE / f"{slug}.mp4"; still = HERE / f"{slug}-still.png"
    if pngs:
        assert all(f.stat().st_size > 1000 for f in pngs), (slug, "truncated frame")
        run(["ffmpeg", "-y", "-v", "error", "-framerate", "20",
             "-i", str(src / "f%04d.png"), "-c:v", "libx264", "-pix_fmt",
             "yuv420p", "-crf", "20", "-movflags", "+faststart", str(mp4)])
        # still = a hold frame near the end (final position, full push-in)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(pngs[-3]), str(still)])
    elif not mp4.exists():
        print(slug, "NO FRAMES NO MP4 - skipped"); continue
    probe = json.loads(run(["ffprobe", "-v", "error", "-select_streams",
        "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_frames",
        "-show_entries", "format=duration,size", "-of", "json", str(mp4)]))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4),
        "-vf", "scale=160:90,format=gray", "-f", "rawvideo", "-"],
        capture_output=True).stdout
    n = len(raw) // (160 * 90)
    vid = np.frombuffer(raw[:n * 160 * 90], np.uint8).reshape(n, -1).astype(float)
    diffs = np.abs(np.diff(vid, axis=0)).mean(axis=1)
    audit[slug] = {
        "mp4": str(mp4), "still": str(still),
        "rendered_frames": len(pngs) or n, "mp4_frames": n,
        "width": probe["streams"][0]["width"],
        "height": probe["streams"][0]["height"],
        "duration_s": round(float(probe["format"]["duration"]), 2),
        "bytes": int(probe["format"]["size"]),
        "diff_mean": round(float(diffs.mean()), 3),
        "diff_min": round(float(diffs.min()), 3),
        "frozen_frames": int((diffs < 0.01).sum()),
        "mean_brightness": round(float(vid.mean()), 1),
    }
    print(slug, audit[slug])
(HERE / "audit.json").write_text(json.dumps(audit, indent=1))
print("audited", len(audit), "proofs")
