# WWE 2K26 .cak extraction — bakedfile02 + bakedfile50

Source: `mhvnsnt/WWE-2k-repo` (private), `2k26-raw/extracted/2k26/`.
Tool: AuroraForge CAK Foundry v1.7.9.b (`tools/auroraforge-nt100-2.2.25/`),
headless `cak-reader.js` run on Linux with plain node — the container
opens and lists cleanly here. The drivers in this folder (`list_cak.js`,
`extract_raw.js`, `dump_catalog.js`) are thin glue over that library.

## What is here

- `bakedfile02-catalog.tsv` — all 197 entries, names resolved, with
  sizes, compression flags, and hashes. Every entry is a `.jsfb` data
  table: the full Create-A-Superstar catalog (BOTTOMS, BRASSIERE,
  CAP_HATS, ELBOW_PADS, HAIR, FACE_PAINT, GLASSES, BELT, ARM_ACCESSORY,
  BODY_HAIR_*, BODY_PAINT_*, SuperstarDataTable, …) plus Arena,
  BattlePass, and Belts tables. Total expanded ~27.4 MB.
- `bakedfile50-catalog.tsv` — all 89 entries. These are `sound/*.pck`
  Wwise audio packs listed as external references — no payload bytes
  live in this archive.
- `bf02-raw/` — the 7 uncompressed payloads, extracted byte-for-byte
  (Arena list, BattlePass style table, 2 environment prop sets, 2
  Orion registries, promo mic mapping).

## What is NOT decoded yet (exact blockers)

1. **190 of the 197 bf02 payloads are Oodle-compressed.** Extracting
   them needs `oo2core_9_win64.dll` — the game's own Oodle library.
   It is not on this VM. The fix: pull it from the Oracle VM's
   extracted game (`/data/2k/extracted/`, the full game is there) and
   run the repo's `oodledec` (Windows .exe, needs mingw + wine) or the
   AuroraForge unpacker with `AURORA_OODLE_PATH` set.
2. **The `.jsfb` payloads are obfuscated binary, not plain JSON** —
   even the 7 raw extracts read as high-entropy bytes. Reading them
   needs a `.jsfb` decoder, which is not in the repos checked. The
   catalog names above are the readable part; the table contents
   stay locked until a jsfb parser is found or written.
3. **No meshes live in these two archives.** bf02 is data tables;
   bf50 is audio pointers. The superstar meshes live in the bigger
   bakedfiles (bf01, bf03, …), which are multi-GB and only partially
   on the Oracle VM — not in any repo. Those are a separate job.

## Verification

- `bakedfile02.cak` SHA-256 `677fc507072d43814fd8ee5138a5fc14bd8a82e5a06dee7cc135e49e78a5184d`
- `bakedfile50.cak` SHA-256 `01425567021d1a70f3e8dc31e2af18e731a48edb82b50ea95fc84067b92bc050`
- AuroraForge source zip SHA-256 `66e380d756c0790b3097372eb95c2d85c3739df3481da121f5daf317121bd9a4`
- All three match their manifests. The listing above was produced by
  opening the archives with the verified reader, not by guessing.
