#!/usr/bin/env python3
"""Resolve package filenames from the apt Packages files sitting in partial/."""
import glob, sys, lzma, re

files = glob.glob('/var/lib/apt/lists/partial/*_Packages') + glob.glob('/var/lib/apt/lists/*_Packages')
pkgs = {}
for f in files:
    try:
        text = open(f, 'rb').read().decode('utf-8', 'replace')
    except Exception:
        continue
    for stanza in text.split('\n\n'):
        name = re.search(r'^Package: (.+)$', stanza, re.M)
        fn = re.search(r'^Filename: (.+)$', stanza, re.M)
        if name and fn:
            pkgs.setdefault(name.group(1), fn.group(1))

for want in sys.argv[1:]:
    print(f"{want} -> {pkgs.get(want, 'NOT-FOUND')}")
