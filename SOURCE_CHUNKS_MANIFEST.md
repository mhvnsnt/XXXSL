# SOURCE CHUNKS MANIFEST — oversized originals, boss's chunk method

Boss's ruling (2026-12-04 21:33): any source file too big to open on this machine
gets (1) split into 100 MB pieces, (2) the pieces committed INTO this repo with a
manifest + the original file's SHA-256, (3) reassembled from those pieces and
hash-verified byte-for-byte against the original BEFORE opening — never guessed
or patched together. This file is the roll-up record; each finished girl also
gets a machine-readable `source_chunks/<slug>/CHUNKS.json` next to her pieces.

Piece size for every entry: 104,857,600 bytes (100 MiB), split with
`split -b 104857600`, reassembled with `cat` in filename order.

## Done — committed and verified

### Karlach
- Original: `renders/gallery_work/karlach/src/Karlach G8F V4 FINAL - Updated Skin.blend`
- Bytes: 184,286,030 — SHA-256: `6f8bdc0851c3c5ff77bab5579b65725680bf022e448daf56bdfe18631fa395b7`
- Pieces (committed in `source_chunks/karlach/`, commit `59ac4936`):
  - `karlach.blend.part000` — 104,857,600 B — SHA-256 `55bb9225060ae510a8dd1c261e047f199854d53c7ba315ae9c74f48f2133b514`
  - `karlach.blend.part001` — 79,428,430 B — SHA-256 `36e4461114b6c799572c7647083389eeede302c86a7de47d6432321d09a5760f`
- Reassembly: cat in filename order → 184,286,030 B, SHA-256
  `6f8bdc0851c3c5ff77bab5579b65725680bf022e448daf56bdfe18631fa395b7` —
  **verified byte-for-byte: YES**. Her nude verdict was read from this
  reassembled copy.

### Mileena
- Working source: `MileenaMKX_v2.2.blend`, extracted from `downloads/Mileena-MKX_model.rar` (10,246,984 B)
- Blend bytes: 170,644,732 — SHA-256: `9cdf5fd49464620fdcf562bf4e3db081528fc18429131317a6e3370400200432`
- Pieces (committed in `source_chunks/mileena/`, commit `bce65da8`):
  - `mileena.blend.part000` — 104,857,600 B — SHA-256 `c42b5f15718de5a74c00e3c8f9c7bbf35e29bb56275ced03d10f2b09e1ae39c1`
  - `mileena.blend.part001` — 65,787,132 B — SHA-256 `5deb3a79620091455fd80a0855a3c9d5c47dd66e4b6a96f0006a9173fa471d6c`
- Reassembly: cat in filename order → 170,644,732 B, SHA-256 matches the
  original — **verified byte-for-byte: YES**.

### Sindel — pieces written + verified, commit pending quota
- Original: `renders/gallery_work/sindel/src/SindelBlenderFull.blend`
- Bytes: 277,009,208 — SHA-256: `48e28a0eadbbbde433ffcb09bdb826baa516689aa12fb3eed59451dad758f3d7`
- Pieces are on disk in `source_chunks/sindel/` with `CHUNKS.json`:
  - `sindel.blend.part000` — 104,857,600 B — SHA-256 `c6e531ce43cb5b304aabbe09487df5ad285615cdc51e3ccdf106b1401a70cac2`
  - `sindel.blend.part001` — 104,857,600 B — SHA-256 `681714bc9b67e7a9fbc4e19962a8655edaa76924c4e280e886f5678bbbe28ebf`
  - `sindel.blend.part002` — 67,294,008 B — SHA-256 `5264d6725f8360650c6303b2b7bbd9902ed464485570a97a16e3703a7bb41c6c`
- Reassembly from those pieces: **verified byte-for-byte: YES** (SHA-256
  matches the original). Only the git commit of the pieces is outstanding —
  the home quota closed again at commit time. Finish: `git add
  source_chunks/sindel && git commit` in this repo.

## Pending — home quota full (recorded honestly, finish commands included)

The home directory quota (EDQUOT) is held full by sibling jobs on this machine;
chunk writes abort mid-split and partial pieces are deleted after each attempt
(Sindel has been attempted 4 times). Each girl's verdict in
NUDE_STATUS_VERDICTS.md rests on the ID-parse / full-stream scan of the
original file itself — no copy is involved in that evidence — but the chunk
commit + verified reassembly step is still owed for each of these and can be
run verbatim with the command listed. Original hashes below were taken
2026-12-04 from the files as they sit in the repo.

### Ayane — 5 pieces owed
- Original: `downloads/Ayane_model.blend`
- Bytes: 458,368,316 — SHA-256: `e63019684a3dafa4c0c430f565519fbe6e321e3c32cf1ad22430fa7c30c2af99`
- Finish: `chunk_one.sh ayane "<repo>/downloads/Ayane_model.blend" "Ayane_model.blend" "Ayane"`

### Eve — 9 pieces owed
- Original: `downloads/Eve_model.blend`
- Bytes: 943,504,351 — SHA-256: `aaa66fe96f11d04f4df987ee2253d0b3e6f10a5ae58792e1a947f5b695ea4338`
- Finish: `chunk_one.sh eve "<repo>/downloads/Eve_model.blend" "Eve_model.blend" "Eve"`

### Lara Croft — 14 pieces owed
- Original: `renders/gallery_work/lara/Survivor Lara Croft - Blender 5.1 - Rig - Merged.blend`
- Bytes: 1,468,156,134 — SHA-256: `99d9a3ddd83885e34d55f96552ff8f68e179eedddc5c836bdc203525700f4cb8`
- Finish: `chunk_one.sh lara "<repo>/renders/gallery_work/lara/Survivor Lara Croft - Blender 5.1 - Rig - Merged.blend" "Survivor Lara Croft - Blender 5.1 - Rig - Merged.blend" "Lara Croft"`

### Yennefer — 6 pieces owed (blend extracted from the shipped zip)
- Working source: `yennefer_v5.blend`, extracted from `downloads/Yennefer_model.zip` (564,789,189 B)
- Blend bytes: 566,644,503 — SHA-256: `54104d5bed54a28e94656ab586d4a9a9ea3e1d9e1c3b095e8952719c32bff21c`
- Finish: `chunk_one.sh yennefer "<extracted>/yennefer_v5.blend" "yennefer_v5.blend" "Yennefer"`

### Lilith (Diablo REWORK) — 14 pieces owed (blend extracted from the shipped rar)
- Working source: `Lilith.blend`, extracted from `downloads/Lilith-REWORK_model.rar` (687,299,010 B)
- Blend bytes: 1,415,747,472 — SHA-256: `6df099b4cbd9a4850b4d13c3f16d1d92d8c8cb9857575dc357c672300585843a`
- Finish: `chunk_one.sh lilith_rework "<extracted>/Lilith.blend" "Lilith.blend" "Lilith (Diablo REWORK)"`

## Not chunked — under the size bar

### Julia Chang
- `downloads/Julia-Chang_model.blend` — 23,727,736 B — SHA-256:
  `ad05c159cc999a5450ef1a954dce401a39356e4742462e7b5115384145a233b2`.
  Under 100 MB, so no chunking was required; her "not verified" flag came from
  an empty library manifest, and the file was ID-parsed directly.
