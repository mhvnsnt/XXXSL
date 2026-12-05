#!/usr/bin/env python3
"""Rebuild originals from source_chunks/*.parts folders and verify SHA-256.
Usage: python3 source_chunks/REASSEMBLE.py [parts_dir ...]  (default: all)"""
import os, sys, json, base64, hashlib
root = os.path.dirname(os.path.abspath(__file__))
dirs = sys.argv[1:] or [os.path.join(root, d) for d in sorted(os.listdir(root)) if d.endswith('.parts')]
for d in dirs:
    with open(os.path.join(d, 'MANIFEST.json')) as fh: m = json.load(fh)
    blob = b''.join(open(os.path.join(d, p), 'rb').read() for p in m['pieces'])
    if m['encoding'] == 'base64': blob = base64.b64decode(blob)
    ok = hashlib.sha256(blob).hexdigest() == m['sha256'] and len(blob) == m['size']
    out = os.path.join(os.path.dirname(root), m['original_path'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if ok: open(out, 'wb').write(blob)
    print(('OK  ' if ok else 'FAIL'), m['original_path'], len(blob), 'bytes')
