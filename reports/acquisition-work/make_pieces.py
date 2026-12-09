import hashlib, json, os, sys

src, destdir = sys.argv[1], sys.argv[2]
PIECE = 20971520
os.makedirs(destdir, exist_ok=True)
name = os.path.basename(src)
h = hashlib.sha256()
pieces = []
with open(src, "rb") as f:
    data = f.read()
h.update(data)
total = len(data)
n = (total + PIECE - 1) // PIECE
for i in range(n):
    chunk = data[i * PIECE:(i + 1) * PIECE]
    pname = f"piece-{i:03d}"
    with open(os.path.join(destdir, pname), "wb") as pf:
        pf.write(chunk)
    pieces.append({"name": pname, "size": len(chunk),
                   "sha256": hashlib.sha256(chunk).hexdigest()})
manifest = {
    "original_filename": name,
    "total_size_bytes": total,
    "sha256": h.hexdigest(),
    "piece_size_bytes": PIECE,
    "piece_count": n,
    "pieces": pieces,
    "reassembly": f"cat piece-* > {name}  # then verify: sha256sum {name} == {h.hexdigest()}",
}
with open(os.path.join(destdir, "manifest.json"), "w") as mf:
    json.dump(manifest, mf, indent=2)
print(f"PIECES_OK {name} {total} {h.hexdigest()} pieces={n}")
