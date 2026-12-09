import os, subprocess, sys
REPO = os.path.expanduser("~/workspace/xxxsl-git-land")
def git(*a, inp=None, check=True):
    r = subprocess.run(["git",*a], cwd=REPO, input=inp, capture_output=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {a}\n{r.stdout.decode(errors='replace')}\n{r.stderr.decode(errors='replace')}")
    return r
def blob(content): return git("hash-object","-w","--stdin", inp=content).stdout.decode().strip()
def mktree(entries):
    txt = "".join(f"{m} {t} {h}\t{n}\n" for m,t,h,n in entries)
    return git("mktree","--missing", inp=txt.encode()).stdout.decode().strip()
def ls_tree(treeish, path=None):
    a = ["ls-tree", treeish] + ([path] if path else [])
    out = git(*a).stdout.decode().strip().splitlines()
    res = []
    for line in out:
        if not line: continue
        meta, name = line.split("\t",1)
        mode, typ, h = meta.split()
        res.append((mode, typ, h, name if path is None else name.split("/")[-1]))
    return res
def set_path(root_tree, parts, blobhash):
    # recursively rebuild trees along parts; returns new tree hash
    entries = ls_tree(root_tree)
    name = parts[0]
    if len(parts) == 1:
        entries = [e for e in entries if e[3] != name] + [("100644","blob",blobhash,name)]
    else:
        sub = next(e[2] for e in entries if e[3] == name)
        newsub = set_path(sub, parts[1:], blobhash)
        entries = [(m,t,(newsub if n==name else h),n) for m,t,h,n in entries]
    entries.sort(key=lambda e: e[3])
    return mktree(entries)
def land_files(mapping, msg):
    # mapping: repo_path -> local file path
    blobs = {p: blob(open(f,'rb').read()) for p,f in mapping.items()}
    for attempt in range(8):
        git("fetch","origin","main","--quiet")
        tip = git("rev-parse","origin/main").stdout.decode().strip()
        root = git("rev-parse", f"{tip}^{{tree}}").stdout.decode().strip()
        for path, h in blobs.items():
            root = set_path(root, path.split("/"), h)
        commit = git("commit-tree", root, "-p", tip, "-m", msg).stdout.decode().strip()
        r = git("push","origin",f"{commit}:main", check=False)
        if r.returncode == 0:
            print(f"LANDED {commit[:7]}: {msg}", flush=True)
            return commit
        print(f"push rejected (attempt {attempt+1}), rebuilding", flush=True)
    raise RuntimeError("records landing failed")
if __name__ == "__main__":
    W = os.path.expanduser("~/workspace/xxxsl-wiring/work/records")
    mapping = {
        "model-inventory/arzu.md": f"{W}/sheet-arzu.md",
        "model-inventory/nanami.md": f"{W}/sheet-nanami.md",
        "model-inventory/meena.md": f"{W}/sheet-meena.md",
        "components/gymbo-fantasy-fbb.json": f"{W}/gymbo-fantasy-fbb.json",
        "components/gymbo-female-bodybuilder.json": f"{W}/gymbo-female-bodybuilder.json",
        "builds/siren_league_game/league/data/components.json": f"{W}/feed-components.json",
        "docs/FITTING_SYSTEM.md": f"{W}/FITTING_SYSTEM.md",
    }
    if os.path.exists(os.path.expanduser("~/workspace/xxxsl-wiring/FREE_GETS_LANDING_REPORT.md")):
        mapping["FREE_GETS_LANDING_REPORT.md"] = os.path.expanduser("~/workspace/xxxsl-wiring/FREE_GETS_LANDING_REPORT.md")
    land_files(mapping, "records: five RenderHub free gets landed (Arzu/Nanami/Meena sheets + file inventories, Gymbo component registry + feed wired to landed, docs/FITTING_SYSTEM.md)")
