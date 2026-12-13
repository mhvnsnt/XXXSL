#!/usr/bin/env python3
# write_registry_entry.py — assemble a SOURCE FLOOR registry entry
# (SOURCE_FLOOR_RULE.md format) from: a source dump (dump_source_floor.py),
# the source file's SHA-256, and the gate report of the current export.
#
# Usage:
#   python3 write_registry_entry.py <slug> <display name> <dump.json> \
#       <source file> <gate.json> <registry dir>
import hashlib
import json
import os
import re
import sys

slug, display, dump_p, source_p, gate_p, regdir = sys.argv[1:7]
dump = json.load(open(dump_p))
gate = json.load(open(gate_p)) if os.path.isfile(gate_p) else {}

h = hashlib.sha256()
with open(source_p, 'rb') as f:
    for chunk in iter(lambda: f.read(1 << 22), b''):
        h.update(chunk)
sha = h.hexdigest()

BONE_GROUPS = [
    ('Physics helpers / rig mechanics',
     r'^(MCH|WGT|cs_|CTRL|ORG|VIS)[-_]|_drv$|_ik\b|_fk\b|tweak|physics|jiggle'),
    ('Face', r'eye|lid|brow|lip|mouth|jaw|tongue|teeth|nose|ear\.|cheek|chin|face|viseme|blink'),
    ('Fingers', r'thumb|f_index|f_middle|f_ring|f_pinky|finger|index\.|middle\.|ring\.|pinky\.'),
    ('Hair', r'hair|ponytail|braid|twin|ahoge|bangs'),
    ('Skirt / cloth', r'skirt|cloth|dress|coat|cape|ribbon|sash'),
    ('Tail / wings / fantasy', r'tail|wing|horn|antenna|fin\.|ear_L|ear_R'),
    ('Breast / butt physics bones', r'breast|butt|glute|oppai|mune'),
    ('Core body', r'.*'),
]
KEY_GROUPS = [
    ('Anatomy', r'vagina|anus|genital|penis|futa|labia|clit|hymen'),
    ('Bust', r'breast|areola|nipple|cleavage|oppai|mune'),
    ('Face', r'eye|lid|brow|lip|mouth|nose|cheek|chin|jaw|face|viseme|blink|ear\b'),
    ('Body', r'FBM|PBM|height|heavy|thin|fitness|voluptuous|tone|waist|hip|belly|pregnant|muscle|weight|body'),
    ('Other', r'.*'),
]


def group(names, table):
    out = {label: [] for label, _ in table}
    for n in names:
        for label, pat in table:
            if re.search(pat, n, re.I):
                out[label].append(n)
                break
    return {k: v for k, v in out.items() if v}


bones_all, keys_all = [], []
for arm in dump['armatures'].values():
    bones_all.extend(arm['bones'].keys())
for mesh in dump['meshes'].values():
    keys_all.extend(mesh['shape_keys'])
bg = group(bones_all, BONE_GROUPS)
kg = group(keys_all, KEY_GROUPS)
phys = dump.get('physics', {})
phys_bits = []
if phys.get('cloth_objects'):
    phys_bits.append('cloth modifiers on: ' + ', '.join(phys['cloth_objects']))
if phys.get('soft_body_objects'):
    phys_bits.append('soft-body on: ' + ', '.join(phys['soft_body_objects']))
if bg.get('Breast / butt physics bones'):
    phys_bits.append('breast/butt bones: %d' %
                     len(bg['Breast / butt physics bones']))
phys_text = '; '.join(phys_bits) if phys_bits else 'NONE in source'

src = gate.get('source', {})
verdict = gate.get('verdict', 'NOT EXPORTED')
lines = [
    f'# {display} — source floor registry entry',
    '',
    f'- **Model / character:** {display} (slug `{slug}`)',
    f'- **Source file:** `{os.path.basename(source_p)}` — {source_p}',
    f'- **SHA-256:** `{sha}`',
    f'- **Bones (source): {len(bones_all)}** across '
    f'{len(dump["armatures"])} armature(s): '
    + ', '.join(f'{k} {len(v)}' for k, v in bg.items()),
    f'- **Shape keys (source): {len(keys_all)}**: '
    + (', '.join(f'{k} {len(v)}' for k, v in kg.items()) or 'none'),
    f'- **Extension sets:** '
    + (', '.join(f'{k} ({len(v)})' for k, v in bg.items()
                 if k not in ('Core body',)) or 'none beyond core'),
    f'- **Physics she came with:** {phys_text}',
    f'- **Export proof:** bones OUT {gate.get("joints", "—")} / '
    f'{src.get("bones", len(bones_all))} source · keys OUT '
    f'{gate.get("morph_targets", "—")} / {src.get("shape_keys", len(keys_all))} '
    f'source · gate: **{verdict}**',
    '',
    '## Full bone list (grouped)',
]
for k, v in bg.items():
    lines += ['', f'### {k} ({len(v)})', ', '.join(sorted(v))]
lines += ['', '## Full shape-key list (grouped)']
if kg:
    for k, v in kg.items():
        lines += ['', f'### {k} ({len(v)})', ', '.join(sorted(v))]
else:
    lines += ['', 'None.']
lines.append('')
os.makedirs(regdir, exist_ok=True)
path = os.path.join(regdir, f'{slug}.md')
with open(path, 'w') as f:
    f.write('\n'.join(lines))
print('WROTE', path, '| bones', len(bones_all), '| keys', len(keys_all),
      '| sha', sha[:12], '| gate', verdict)
print('INDEXROW|%s|%s|%d|%d|%s|%s' % (slug, display, len(bones_all),
                                      len(keys_all), sha[:12], verdict))
