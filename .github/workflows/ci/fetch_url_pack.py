#!/usr/bin/env python3
"""FIX 96: fetch a textures pack from a URL inside Actions.

Lara ROTR outfit textures part 2 (1.75 GB) lives on MediaFire;
the browser download was interrupted and the VM route is the
wrong place for a file that size. The runner downloads it
instead: MediaFire file-page URL -> direct download link parsed
from the page, or a direct https archive URL. Verified before
use: https only, exact size when given, SHA-256 when given
(computed + recorded either way), archive magic matching the
extension. The workflow then unpacks it as textures pack 6 and
chunks/commits the archive into the repo, so later runs use
textures_parts_6 and never download it again.

Usage: fetch_url_pack.py --url URL --out-dir DIR
       [--name ARCHIVE.rar] [--sha256 HEX] [--size BYTES]
       [--report REPORT.json]
Prints FIX96 lines + ARCHIVE=<path>. Exit 3 loud on any failure.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.parse

MAGIC = {
    ".zip": (b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08"),
    ".rar": (b"Rar!\x1a\x07\x00", b"Rar!\x1a\x07\x01\x00"),
    ".7z": (b"7z\xbc\xaf'\x1c",),
}
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def fail(msg):
    print(f"FAIL: FIX96 {msg}", file=sys.stderr)
    return 3


def check_url(url):
    """https only, no credentials, no local/private hosts."""
    p = urllib.parse.urlparse(url)
    if p.scheme != "https" or not p.hostname:
        return None
    if p.username or p.password:
        return None
    host = p.hostname.lower()
    if host in ("localhost",) or host.endswith(".local"):
        return None
    if re.fullmatch(r"(127|10|192\.168|172\.(1[6-9]|2\d|3[01]))\..*",
                    host):
        return None
    return p


def mediafire_direct(html):
    """Direct download URL from a MediaFire file page, or None."""
    m = re.search(
        r'href="(https://download[^"]*\.mediafire\.com/[^"]+)"',
        html)
    if m:
        return m.group(1).replace("&amp;", "&")
    m = re.search(r'"(https://download[^"]*\.mediafire\.com/[^"]+)"',
                  html)
    return m.group(1).replace("&amp;", "&") if m else None


def derive_name(url, given=""):
    """Archive filename: explicit name wins, else URL basename."""
    name = given.strip() or urllib.parse.unquote(
        urllib.parse.urlparse(url).path.rsplit("/", 1)[-1])
    name = os.path.basename(name)
    if not name or name in (".", ".."):
        return ""
    return name


def magic_ok(path, name):
    ext = os.path.splitext(name.lower())[1]
    if ext not in MAGIC:
        return False
    with open(path, "rb") as f:
        head = f.read(8)
    return any(head.startswith(m) for m in MAGIC[ext])


def curl(url, dest, resume=False):
    cmd = ["curl", "-fL", "--retry", "5", "--retry-all-errors",
           "--retry-delay", "5", "--connect-timeout", "30",
           "--max-time", "3600", "-A", UA, "-o", dest]
    if resume and os.path.exists(dest) and os.path.getsize(dest):
        cmd[1:1] = ["-C", "-"]
    cmd.append(url)
    return subprocess.run(cmd).returncode


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--name", default="")
    ap.add_argument("--sha256", default="")
    ap.add_argument("--size", default="")
    ap.add_argument("--report", default="")
    a = ap.parse_args(argv)

    if check_url(a.url) is None:
        return fail(f"refusing non-https/local/credential URL: {a.url}")
    expected_size = int(a.size) if a.size.strip() else 0
    if a.size.strip() and expected_size <= 0:
        return fail(f"bad expected size: {a.size!r}")
    expected_sha = a.sha256.strip().lower()
    if expected_sha and not re.fullmatch(r"[0-9a-f]{64}", expected_sha):
        return fail(f"bad expected sha256: {a.sha256!r}")

    os.makedirs(a.out_dir, exist_ok=True)
    direct = a.url
    host = urllib.parse.urlparse(a.url).hostname.lower()
    if host in ("mediafire.com", "www.mediafire.com"):
        page = os.path.join(a.out_dir, "mediafire-page.html")
        if curl(a.url, page) != 0:
            return fail("MediaFire page download failed")
        with open(page, errors="replace") as f:
            direct = mediafire_direct(f.read())
        if not direct or check_url(direct) is None:
            return fail("no direct download link on MediaFire page "
                        "(file gone, or page needs interaction)")
        print("FIX96 MediaFire page -> direct link on "
              f"{urllib.parse.urlparse(direct).hostname}")

    name = derive_name(direct, a.name)
    if os.path.splitext(name.lower())[1] not in MAGIC:
        return fail(f"cannot derive archive name (.zip/.rar/.7z) "
                    f"from URL; pass textures_url_name_6 (got {name!r})")
    dest = os.path.join(a.out_dir, name)
    part = dest + ".part"
    print(f"FIX96 downloading textures pack 6 {name} from {host} "
          f"(expected size {expected_size or 'unknown'}, "
          f"sha {'given' if expected_sha else 'recorded on fetch'})")
    if curl(direct, part, resume=True) != 0:
        return fail(f"download failed for {name} "
                    f"({os.path.getsize(part) if os.path.exists(part) else 0} B partial kept)")
    size = os.path.getsize(part)
    if size == 0:
        return fail(f"downloaded {name} is empty")
    if expected_size and size != expected_size:
        return fail(f"{name} size {size} != expected {expected_size}")
    h = hashlib.sha256()
    with open(part, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    digest = h.hexdigest()
    if expected_sha and digest != expected_sha:
        return fail(f"{name} sha256 {digest} != expected {expected_sha}")
    if not magic_ok(part, name):
        return fail(f"{name} archive magic does not match extension "
                    "(truncated or HTML error page?)")
    os.replace(part, dest)
    report = {"name": name, "size": size, "sha256": digest,
              "source_host": host,
              "expected_sha256": expected_sha or None,
              "expected_size": expected_size or None}
    if a.report:
        os.makedirs(os.path.dirname(a.report) or ".", exist_ok=True)
        with open(a.report, "w") as f:
            json.dump(report, f, indent=1)
            f.write("\n")
    print(f"FIX96 textures pack 6 verified: {name} {size} B "
          f"sha256 {digest}")
    print(f"ARCHIVE={dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
