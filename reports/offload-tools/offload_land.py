#!/usr/bin/env python3
"""Plumbing landing helper for mhvnsnt/XXXSL (blob:none clone safe).

Usage:
  offload_land.py --repo ~/workspace/xxxsl-git --message "..." \
      --put <repo_path>=<local_file> [--put ...] [--del <repo_path> ...]

Builds a new commit on top of the CURRENT origin/main tip (read via gh api),
reusing existing tree/blob SHAs from the API tree, creating new trees only
along changed paths (mktree --missing), then pushes the exact commit.
Never force-pushes: if the remote tip moved, GitHub rejects and we retry.
"""
import argparse, base64, json, os, subprocess, sys

REPO_SLUG = "mhvnsnt/XXXSL"
ENV = dict(os.environ, GIT_AUTHOR_NAME="Muse", GIT_AUTHOR_EMAIL="muse@localhost",
           GIT_COMMITTER_NAME="Muse", GIT_COMMITTER_EMAIL="muse@localhost")

def run(cmd, cwd=None, inp=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, input=inp, capture_output=True, text=False, env=ENV)
    if check and r.returncode != 0:
        raise RuntimeError(f"cmd failed {cmd}: {r.stderr.decode(errors='replace')[:500]}")
    return r

def gh_tip():
    out = run(["gh", "api", f"repos/{REPO_SLUG}/git/ref/heads/main"]).stdout
    return json.loads(out)["object"]["sha"]

def gh_tree(commit):
    out = run(["gh", "api", f"repos/{REPO_SLUG}/git/trees/{commit}?recursive=1"]).stdout
    d = json.loads(out)
    if d.get("truncated"):
        raise RuntimeError("tree truncated")
    return d["tree"]

class Dir:
    __slots__ = ("dirs", "files", "sha", "dirty")
    def __init__(self):
        self.dirs = {}    # name -> Dir
        self.files = {}   # name -> (mode, sha)
        self.sha = None   # existing tree sha if known
        self.dirty = False

class TreeBuilder:
    """Repo tree with per-dir SHAs; rebuilds only dirty dirs via mktree."""
    def __init__(self, entries):
        self.root = Dir()
        for e in entries:
            parts = e["path"].split("/")
            if e["type"] == "tree":
                node = self.root
                for p in parts:
                    node = node.dirs.setdefault(p, Dir())
                node.sha = e["sha"]
            elif e["type"] == "blob":
                parent = self.root
                for p in parts[:-1]:
                    parent = parent.dirs.setdefault(p, Dir())
                parent.files[parts[-1]] = (e["mode"], e["sha"])
    def set(self, path, leaf):
        parts = path.split("/")
        node = self.root
        node.dirty = True
        for p in parts[:-1]:
            node = node.dirs.setdefault(p, Dir())
            node.dirty = True
        if leaf is None:
            node.files.pop(parts[-1], None)
        else:
            node.files[parts[-1]] = (leaf[0], leaf[2])
    def build(self, repo, node=None):
        if node is None:
            node = self.root
        if not node.dirty and node.sha:
            return node.sha
        lines = []
        for name in sorted(set(node.dirs) | set(node.files)):
            if name in node.dirs:
                sub = self.build(repo, node.dirs[name])
                lines.append(f"040000 tree {sub}\t{name}")
            else:
                mode, sha = node.files[name]
                lines.append(f"{mode} blob {sha}\t{name}")
        inp = ("\n".join(lines) + "\n").encode()
        r = run(["git", "mktree", "--missing"], cwd=repo, inp=inp)
        return r.stdout.decode().strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--message", required=True)
    ap.add_argument("--put", action="append", default=[])
    ap.add_argument("--del", dest="delete", action="append", default=[])
    ap.add_argument("--expect-tip", default=None)
    args = ap.parse_args()

    tip = gh_tip()
    if args.expect_tip and tip != args.expect_tip:
        print(f"TIP MOVED: expected {args.expect_tip}, now {tip}", file=sys.stderr)
        return 3
    entries = gh_tree(tip)
    tb = TreeBuilder(entries)

    for spec in args.put:
        rpath, lpath = spec.split("=", 1)
        r = run(["git", "hash-object", "-w", lpath], cwd=args.repo)
        sha = r.stdout.decode().strip()
        mode = "100755" if os.access(lpath, os.X_OK) else "100644"
        tb.set(rpath, (mode, "blob", sha))
    for rpath in args.delete:
        tb.set(rpath, None)

    new_tree = tb.build(args.repo)
    r = run(["git", "commit-tree", new_tree, "-p", tip, "-m", args.message], cwd=args.repo)
    new_commit = r.stdout.decode().strip()
    r = run(["git", "push", "origin", f"{new_commit}:main"], cwd=args.repo, check=False)
    if r.returncode != 0:
        print(f"PUSH FAILED: {r.stderr.decode(errors='replace')[:800]}", file=sys.stderr)
        return 4
    # verify from remote
    tip2 = gh_tip()
    print(json.dumps({"parent": tip, "commit": new_commit, "tip_after": tip2,
                      "ok": tip2 == new_commit}))
    return 0 if tip2 == new_commit else 5

if __name__ == "__main__":
    sys.exit(main())
