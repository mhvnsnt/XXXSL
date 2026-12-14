#!/usr/bin/env python3
"""Rebuild originals from source_chunks/**/*.parts folders and verify SHA-256.

Usage:
  python3 source_chunks/REASSEMBLE.py [parts_dir ...]   (default: discover all)
  python3 source_chunks/REASSEMBLE.py --list            (discover, print, exit)
  python3 source_chunks/REASSEMBLE.py --verify-only <parts_dir ...>
  python3 source_chunks/REASSEMBLE.py --out-dir DIR <parts_dir ...>

Chunk sets live NESTED under source_chunks/, mirroring the original path
(e.g. source_chunks/downloads_backup/Foo.rar.parts/MANIFEST.json). The old
version only scanned the top level of source_chunks/ for *.parts, found
none, printed nothing and exited 0 -- a silent no-op. Discovery is now
recursive, an empty result is a loud error (exit 2), and any FAIL or
missing piece/manifest exits nonzero. Nothing is ever silently skipped:
*.parts folders without MANIFEST.json are reported as SKIPPED and count
as failure in default-discovery mode.

Streaming: pieces are read, decoded and written incrementally, so multi-GB
sets do not need to fit in RAM. Base64 sets store ONE continuous base64
stream split across pieces, so decoding carries a <4-char remainder
between reads. Output goes to <original>.tmp and is renamed into place
only on PASS (size + SHA-256 exact vs MANIFEST.json); on FAIL the .tmp
is removed and any pre-existing output is left untouched.

--verify-only streams and hashes without writing any output file.
--out-dir DIR writes to DIR/<original_path> instead of the repo tree
(use for proof runs that must not overwrite the shipped original).
"""
import argparse
import base64
import hashlib
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)


def discover(root):
    """Return (valid_parts_dirs, skipped_parts_dirs) found recursively."""
    valid, skipped = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        if dirpath != root and os.path.basename(dirpath).endswith(".parts"):
            if "MANIFEST.json" in filenames:
                valid.append(dirpath)
            else:
                skipped.append(dirpath)
            dirnames[:] = []  # pieces are files; never descend into a set
    return sorted(valid), sorted(skipped)


def load_manifest(parts_dir):
    path = os.path.join(parts_dir, "MANIFEST.json")
    if not os.path.isdir(parts_dir):
        raise ValueError(f"parts dir does not exist: {parts_dir}")
    if not os.path.isfile(path):
        raise ValueError(f"no MANIFEST.json in parts dir: {parts_dir}")
    with open(path) as fh:
        m = json.load(fh)
    for key in ("original_path", "size", "sha256", "pieces"):
        if key not in m:
            raise ValueError(f"{path}: manifest missing required key {key!r}")
    if m.get("encoding", "raw") not in ("raw", "base64"):
        raise ValueError(f"{path}: unknown encoding {m.get('encoding')!r}")
    if not m["pieces"]:
        raise ValueError(f"{path}: manifest lists zero pieces")
    # original_path must stay inside the output root (no absolute / .. escape)
    orig = os.path.normpath(m["original_path"])
    if os.path.isabs(orig) or orig == ".." or orig.startswith(".." + os.sep):
        raise ValueError(f"{path}: unsafe original_path {m['original_path']!r}")
    m["original_path"] = orig
    missing = [p for p in m["pieces"]
               if not os.path.isfile(os.path.join(parts_dir, p))]
    if missing:
        raise ValueError(f"{parts_dir}: missing piece(s): {', '.join(missing)}")
    return m


def reassemble(parts_dir, out_root, verify_only=False):
    """Reassemble one set. Returns True on PASS. Raises ValueError on
    structural problems (missing manifest/pieces, unsafe path)."""
    m = load_manifest(parts_dir)
    encoding = m.get("encoding", "raw")
    out = os.path.join(out_root, m["original_path"])
    tmp = None
    out_fh = None
    if not verify_only:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        tmp = out + ".tmp"
        out_fh = open(tmp, "wb")
    h = hashlib.sha256()
    total = 0
    carry = b""

    def emit(data):
        nonlocal total
        h.update(data)
        total += len(data)
        if out_fh is not None:
            out_fh.write(data)

    try:
        for piece in m["pieces"]:
            with open(os.path.join(parts_dir, piece), "rb") as pf:
                while True:
                    buf = pf.read(1 << 22)
                    if not buf:
                        break
                    if encoding == "base64":
                        buf = carry + buf.replace(b"\n", b"").replace(b"\r", b"")
                        n = (len(buf) // 4) * 4
                        carry = buf[n:]
                        if n:
                            emit(base64.b64decode(buf[:n], validate=True))
                    else:
                        emit(buf)
        if encoding == "base64" and carry:
            emit(base64.b64decode(carry, validate=True))
    except Exception:
        if out_fh is not None:
            out_fh.close()
        if tmp and os.path.exists(tmp):
            os.remove(tmp)
        raise
    if out_fh is not None:
        out_fh.close()
    digest = h.hexdigest()
    ok = digest == m["sha256"] and total == m["size"]
    if ok:
        if tmp is not None:
            os.replace(tmp, out)
    elif tmp and os.path.exists(tmp):
        os.remove(tmp)
    print(("OK  " if ok else "FAIL"), m["original_path"], total, "bytes",
          "sha256", digest,
          ("" if ok else f"(manifest size={m['size']} sha256={m['sha256']})"),
          "[verify-only]" if verify_only else f"-> {out}")
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("parts_dirs", nargs="*",
                    help="*.parts folders (default: discover recursively "
                         "under the source_chunks/ folder holding this script)")
    ap.add_argument("--root", default=SCRIPT_DIR,
                    help="discovery root (default: this script's folder)")
    ap.add_argument("--out-dir", default=None,
                    help="write under DIR/<original_path> instead of the repo tree")
    ap.add_argument("--verify-only", action="store_true",
                    help="hash-check only; write nothing")
    ap.add_argument("--list", action="store_true",
                    help="list discovered sets and exit (no reassembly)")
    args = ap.parse_args(argv)

    skipped = []
    if args.parts_dirs:
        dirs = args.parts_dirs
    else:
        if not os.path.isdir(args.root):
            print(f"ERROR: discovery root does not exist: {args.root}",
                  file=sys.stderr)
            return 2
        dirs, skipped = discover(args.root)
        for s in skipped:
            print(f"SKIPPED (no MANIFEST.json): {s}", file=sys.stderr)
        if not dirs:
            print(f"ERROR: no chunk sets with MANIFEST.json found under "
                  f"{args.root} ({len(skipped)} empty/incomplete .parts "
                  f"folder(s) skipped). Nothing reassembled.",
                  file=sys.stderr)
            return 2
    if args.list:
        for d in dirs:
            print(d)
        print(f"{len(dirs)} set(s) discovered, {len(skipped)} skipped")
        return 0 if not skipped else 1

    out_root = os.path.abspath(args.out_dir) if args.out_dir else REPO_ROOT
    failures = len(skipped)  # incomplete sets in discovery mode are failures
    for d in dirs:
        try:
            if not reassemble(d, out_root, verify_only=args.verify_only):
                failures += 1
        except (ValueError, OSError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            failures += 1
    print(f"{len(dirs) - (failures - len(skipped))}/{len(dirs)} set(s) OK"
          + (f", {len(skipped)} skipped-incomplete" if skipped else ""))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
