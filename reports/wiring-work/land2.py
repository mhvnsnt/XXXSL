import hashlib, json, os, subprocess, sys
REPO = os.path.expanduser("~/workspace/xxxsl-git-land")
DL = os.path.expanduser("~/workspace/browser_downloads/sess-3590570284")
PS = 20971520
def sha(b): return hashlib.sha256(b).hexdigest()
def git(*a, inp=None, check=True):
    r = subprocess.run(["git",*a], cwd=REPO, input=inp, capture_output=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {a}\n{r.stdout.decode(errors='replace')}\n{r.stderr.decode(errors='replace')}")
    return r
def blob(content):
    return git("hash-object","-w","--stdin", inp=content).stdout.decode().strip()
def mktree(entries):
    # entries: list of (mode, type, hash, name)
    txt = "".join(f"{m} {t} {h}\t{n}\n" for m,t,h,n in entries)
    return git("mktree","--missing", inp=txt.encode()).stdout.decode().strip()
def ls_tree(treeish, path=None):
    a = ["ls-tree", treeish] + ([path] if path else [])
    out = git(*a).stdout.decode().strip().splitlines()
    res = []
    for line in out:
        meta, name = line.split("\t",1)
        mode, typ, h = meta.split()
        res.append((mode, typ, h, name.split("/")[-1] if path is None else name))
    return res
def land(slug, dlfile, clean_name, meta):
    data = open(os.path.join(DL, dlfile),'rb').read()
    pieces = [data[i:i+PS] for i in range(0, len(data), PS)]
    man = {"original_filename": clean_name, "downloaded_as": dlfile,
           "total_size_bytes": len(data), "sha256": sha(data),
           "piece_size_bytes": PS, "piece_count": len(pieces),
           "reassemble": f"cat piece-* > {clean_name}",
           "landed": "2026-12-08", **meta, "pieces": []}
    entries = []
    for i,p in enumerate(pieces):
        nm = f"piece-{i:03d}"
        man["pieces"].append({"name": nm, "size": len(p), "sha256": sha(p)})
        entries.append(("100644","blob",blob(p),nm))
    entries.append(("100644","blob",blob(json.dumps(man, indent=2).encode()),"manifest.json"))
    slug_tree = mktree(entries)
    for attempt in range(8):
        git("fetch","origin","main","--quiet")
        tip = git("rev-parse","origin/main").stdout.decode().strip()
        root_tree = git("rev-parse", f"{tip}^{{tree}}").stdout.decode().strip()
        bp = ls_tree(tip, "binaries-pieces")
        bp_tree = bp[0][2]
        bp_entries = ls_tree(bp_tree)
        bp_entries = [e for e in bp_entries if e[3] != slug] + [("040000","tree",slug_tree,slug)]
        bp_entries.sort(key=lambda e: e[3])
        new_bp = mktree(bp_entries)
        root_entries = ls_tree(root_tree)
        root_entries = [(m,t,(new_bp if n=="binaries-pieces" else h),n) for m,t,h,n in root_entries]
        new_root = mktree(root_entries)
        commit = git("commit-tree", new_root, "-p", tip, "-m",
            f"Land {slug} (RenderHub free get, 2026-12-08): original zip in {len(pieces)} pieces + manifest with SHA-256").stdout.decode().strip()
        r = git("push","origin",f"{commit}:main", check=False)
        if r.returncode == 0:
            print(f"{slug}: LANDED {commit[:7]} ({len(pieces)} pieces, {len(data)} B, sha {man['sha256'][:12]})", flush=True)
            return commit
        print(f"{slug}: push rejected (attempt {attempt+1}), rebuilding on new tip", flush=True)
    raise RuntimeError(f"{slug}: could not land after retries")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from land import ITEMS
if __name__ == "__main__":
    for slug in sys.argv[1:]:
        dl, clean, meta = ITEMS[slug]
        land(slug, dl, clean, meta)
