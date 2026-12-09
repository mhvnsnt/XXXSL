import hashlib, json, os, subprocess, sys

# usage: land_girl.py <slug> <staged_source_file> <girl display> <source_url> <maker> <licence> <d0 one-liner>
slug, src, girl, url, maker, licence, d0note = sys.argv[1:8]
WT = os.path.expanduser("~/workspace/xxxsl-git-land")
PIECE = 20971520

def sha(b): return hashlib.sha256(b).hexdigest()

# 1. pieces + manifest
destdir = os.path.join(WT, "binaries-pieces", slug)
os.makedirs(destdir, exist_ok=True)
name = os.path.basename(src)
with open(src, "rb") as f: data = f.read()
total = len(data); full = sha(data)
n = (total + PIECE - 1) // PIECE
pieces = []
for i in range(n):
    chunk = data[i*PIECE:(i+1)*PIECE]
    pname = f"piece-{i:03d}"
    with open(os.path.join(destdir, pname), "wb") as pf: pf.write(chunk)
    pieces.append({"name": pname, "size": len(chunk), "sha256": sha(chunk)})
manifest = {"original_filename": name, "total_size_bytes": total, "sha256": full,
            "piece_size_bytes": PIECE, "piece_count": n, "pieces": pieces,
            "girl": girl, "source_url": url, "maker": maker, "licence": licence,
            "reassembly": f"cat piece-* > {name}  # then verify: sha256sum {name} == {full}"}
with open(os.path.join(destdir, "manifest.json"), "w") as mf: json.dump(manifest, mf, indent=2)

# 2. per-slug manifest doc in models_source_library/manifests if dir exists
mdir = os.path.join(WT, "models_source_library", "manifests")
if os.path.isdir(mdir):
    with open(os.path.join(mdir, f"{slug}.json"), "w") as mf: json.dump(manifest, mf, indent=2)

# 3. ledger append
ledger = os.path.join(WT, "BINARY_PUSH_LEDGER.md")
entry = (f"\n### {girl} — landed 2026-12-08 (browser download batch)\n\n"
         f"| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |\n"
         f"|---|---|---|---|---|---|---|\n"
         f"| {slug} | {name} | {total} | {full} | {n} | {url} ({maker}) | {licence} |\n\n"
         f"D0: {d0note}\n")
with open(ledger, "a") as lf: lf.write(entry)

# 4. commit + push (only this slug + ledger + manifest doc)
paths = [f"binaries-pieces/{slug}", "BINARY_PUSH_LEDGER.md", "ACQUISITION_INVENTORY.md"]
if os.path.isdir(mdir): paths.append(f"models_source_library/manifests/{slug}.json")
subprocess.run(["git", "-C", WT, "add", "--"] + paths, check=True)
subprocess.run(["git", "-C", WT, "commit", "-q", "-m",
                f"{girl}: source file landed via binaries-pieces/{slug} (verified sha256, {n} pieces)"], check=True)
r = subprocess.run(["git", "-C", WT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
commit = r.stdout.strip()
p = subprocess.run(["git", "-C", WT, "push", "origin", "HEAD:main"], capture_output=True, text=True)
if p.returncode != 0:
    print("PUSH_FAIL", slug, p.stderr[-500:]); sys.exit(2)
print(f"LANDED {slug} commit={commit} size={total} sha={full} pieces={n}")
