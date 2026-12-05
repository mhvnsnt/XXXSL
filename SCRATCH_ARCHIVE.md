# SCRATCH ARCHIVE — renders/gallery_work/ classification & preservation record

Boss-approved preservation pass, 2026-12-04 (workshop-floor directive: preserve the
development record first; delete only SHA-256-proven duplicates, on his confirmation).

## What this pile is

`renders/gallery_work/` is the render workshop floor: the working area of the gallery /
model-wave render jobs (2026-12-02 → 2026-12-04). One directory per character (83 dirs)
plus loose scripts and logs at the top level. Each character dir holds that model's
working copies — Blender scene files (.blend), extracted/working textures (png/jpg/tga/
tif), Source/SFM material (vtf/vmt/vtx/vvd/mdl), DAZ bits (duf/dsf/cr2), render outputs,
and the inspect/render/diag logs and Python scripts of the jobs that produced them.
These are working copies and work products — NOT the pristine originals (those live in
`downloads/` and were never touched by this pass).

## Inventory (2026-12-04, full SHA-256 pass)

- Files inventoried: 7,004 (every file: path, size, SHA-256 — see SCRATCH_INVENTORY.tsv)
- Total size: 50.37 GiB
- File types: png 3813, jpg 1765, log 272, vtf 243, vmt 204, tga 131, tif 97, blend 88,
  vtx 47, json 43, py 39, duf 38, webp 33, vvd 33, mdl 33, txt 23, dsf 15, xmp 12,
  cr2 12, obj 10, hdr 7, misc small counts

## Classification

- **A — UNIQUE work product (kept): 6,178 files, 38.41 GiB.** No byte-identical twin
  anywhere (pile, downloads/, or the rest of the repo). Stays, no exceptions.
- **B — TRUE DUPLICATE (deleted after this record was committed): 825 files, 11.96 GiB.**
  SHA-256 byte-identical twin survives elsewhere: 462 files duplicate a kept copy inside
  the pile itself, ~175 duplicate another renders/ location, 155 duplicate builds/,
  33 duplicate downloads/. Every deletion is listed in DELETION_MANIFEST.tsv with the
  surviving copy's location. Spot-verified 6/6 on both sides before deleting.
- **C — regenerable cache: 1 file (~0 GiB).** A Python __pycache__ .pyc; regenerates on
  demand. Listed explicitly in the inventory; deleted with class B.

## Per-directory breakdown (files / total MiB / duplicate MiB)

| Directory | Files | Total MiB | Duplicate MiB |
|---|---|---|---|
| lara | 400 | 5841.9 | 1400.8 |
| eve | 257 | 2115.4 | 905.9 |
| cassie | 106 | 1859.7 | 0.0 |
| sfm | 868 | 1806.0 | 280.4 |
| tanya | 3 | 1715.8 | 0.0 |
| thrud | 73 | 1468.4 | 91.7 |
| jacqui | 3 | 1430.3 | 0.0 |
| jade | 3 | 1390.2 | 0.0 |
| ashley | 350 | 1384.5 | 9.3 |
| mai | 100 | 1341.8 | 4.8 |
| marisa | 35 | 1315.7 | 135.5 |
| claire | 267 | 1283.4 | 16.1 |
| juri | 1 | 1194.3 | 0.0 |
| sindel | 281 | 1043.2 | 0.3 |
| reina | 270 | 1042.9 | 11.3 |
| karlach | 211 | 938.5 | 8.4 |
| mila | 1 | 937.1 | 0.0 |
| jessie | 162 | 914.9 | 798.9 |
| gemma | 3 | 912.6 | 0.0 |
| nina | 344 | 892.1 | 13.2 |
| chunli | 130 | 848.9 | 0.8 |
| sombra | 1 | 847.4 | 847.4 |
| pharah | 485 | 788.8 | 34.9 |
| aerith | 287 | 774.6 | 0.9 |
| shadowheart | 107 | 763.8 | 385.6 |
| ada | 1 | 761.1 | 0.0 |
| 2b | 2 | 707.5 | 0.0 |
| lilith_v2 | 54 | 691.8 | 104.5 |
| tsukushi | 1 | 688.8 | 688.8 |
| jill | 1 | 659.4 | 0.0 |
| kaine | 2 | 635.3 | 0.0 |
| kasumi | 135 | 632.7 | 321.7 |
| rachel | 2 | 615.2 | 0.0 |
| symmetra | 1 | 606.4 | 606.4 |
| menat | 62 | 541.1 | 166.1 |
| millie | 1 | 517.9 | 517.9 |
| katarin | 50 | 460.4 | 2.6 |
| illari | 1 | 439.3 | 439.3 |
| ayane | 1 | 437.1 | 437.1 |
| mei | 1 | 423.0 | 0.0 |
| bayonetta | 1 | 418.5 | 0.0 |
| android18 | 1 | 374.3 | 374.3 |
| tina | 1 | 347.5 | 347.5 |
| morrigan | 1 | 331.5 | 0.0 |
| aloy | 2 | 331.3 | 0.0 |
| brigitte | 1 | 330.3 | 330.3 |
| cammy | 64 | 313.2 | 105.9 |
| momiji | 1 | 308.7 | 308.7 |
| julia | 366 | 297.9 | 25.1 |
| julie | 98 | 296.4 | 2.5 |
| sojourn | 203 | 294.5 | 1.1 |
| draenei | 1 | 291.7 | 291.7 |
| midna | 39 | 285.8 | 0.0 |
| scarlet | 1 | 280.6 | 280.6 |
| junkerqueen | 1 | 279.4 | 0.0 |
| nico | 1 | 269.3 | 269.3 |
| masterraven | 167 | 263.2 | 121.5 |
| malevola | 42 | 248.6 | 69.2 |
| honoka | 1 | 231.1 | 231.1 |
| mercy | 96 | 221.0 | 46.6 |
| widowmaker_bl | 81 | 210.0 | 130.9 |
| cipher | 1 | 206.1 | 206.1 |
| laura | 1 | 199.9 | 199.9 |
| zarya | 80 | 190.9 | 47.5 |
| ivy | 1 | 177.6 | 177.6 |
| ana | 1 | 176.8 | 176.8 |
| assumi | 1 | 130.7 | 130.7 |
| frieren | 25 | 109.3 | 0.0 |
| mythra | 1 | 108.8 | 108.8 |
| selene_underworld | 78 | 101.4 | 0.0 |
| widowmaker_ow2 | 37 | 81.9 | 0.0 |
| beatrice | 42 | 45.9 | 0.0 |
| huntress | 12 | 43.9 | 0.0 |
| catwoman_v3 | 34 | 40.3 | 0.0 |
| gerudo | 1 | 27.8 | 27.8 |
| skintone_fix | 256 | 15.2 | 2.9 |
| clemence | 20 | 10.6 | 0.0 |
| selene_hxd | 68 | 5.7 | 1.7 |
| ayame | 11 | 5.3 | 0.0 |
| (loose files) | 74 | 2.6 | 0.0 |
| laura_venn | 13 | 2.3 | 0.0 |
| emmy | 13 | 2.2 | 0.0 |
| chloe | 1 | 0.4 | 0.0 |
| __pycache__ | 1 | 0.0 | 0.0 |

## Method & integrity notes

- Size pre-filter first (a duplicate must share a size), then full SHA-256 of all 7,004
  pile files plus every same-size candidate in downloads/ (34 files) and the rest of
  the repo (7,197 files). Final inventory verified exact: 7,004 hash lines, one per
  current file, no conflicts. One garbled hash line from a /tmp write failure during
  the first pass was caught by per-directory count validation, purged, and re-hashed;
  two exact-duplicate hash lines (eve/) were deduped. Nothing was classified from an
  unverified hash.
- downloads/ originals were only ever read (hashed), never deleted or modified.

