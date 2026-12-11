# Kasumi — per-model log (STAGED-SOURCES lane)

- **Status:** STAGED — model blend + textures pack BOTH in hand, both SHA-verified. Blender counts pending on the RAM gate (retry loop running); no counts from a file open exist yet.
- **Owner:** STAGED-SOURCES lane (this log is owned by this lane; no other lane writes it).
- **Date:** 2026-12-09 ~22:30 CST (Dec 10 ~04:30 UTC).

## Source

- **Project:** SmutBase — "[Dead or Alive] Kasumi", maker **Mustard**
- **Project URL:** https://smutba.se/project/4b881840-b665-4c58-9d0a-62df656f9fde/
- **Licence:** not recorded in the staging manifest, the JOB-2A fetch report, or the fetch jobs JSON — not guessed. (SmutBase projects carry a per-project creator licence; the licence field was never captured for this one.)
- **Cost / access:** $0, free download, no sign-in, no payment — same proven SmutBase route as JOB-2A (project page → mirror page → go-link 302 → signed CDN URL na2.files.open3dlab.com).
- **Registry:** MASTER_REGISTRY.md §1 (SmutBase Blender original).

## Files (SHA-256 verified this lane, Dec 10 ~04:30 UTC)

| File | Size | SHA-256 | Manifest match |
|---|---|---|---|
| `landing-staging/smutbase/kasumi/Kasumi_model.blend` | 254,923,553 B | `7ef715fa60123c2bf442ba6ed4af05c4cf0c318f6eba3848dad78889b9dc8a24` | MATCH — manifest.json in the same dir |
| `smutbase-fetch/fetch-a/kasumi/Kasumi_textures.zip` | 378,831,951 B | `7b9713b1aa44b382225d1a3fa02314a510ced0eb4a7ae4408147ad0791700b03` | MATCH — fetch-a/lane-b-report.json (`DOWNLOADED_VERIFIED`, 748.9 s) |

- **Correction to the task brief:** the brief said "textures still fetching — model only". That is now stale. The textures zip finished fetching and is complete on disk in `smutbase-fetch/fetch-a/kasumi/` (378,831,951 B, SHA verified MATCH against jobs-a.json). What is still true: the textures zip is **not staged** — the staging manifest lists the model blend only, and no copy sits in `landing-staging/smutbase/kasumi/`. Staging the textures copy is owed (coordinator step).
- **Intake copies:** `smutbase-fetch/fetch-a/kasumi/` holds both files (model blend identical SHA to the staged copy). The Dec 8 measurement record caught the model at 51% (130,035,712 B) — the download has since completed.

## Counts

- **Not obtained yet — blend never opened in Blender this lane or any prior lane.** No shape-key, bone, mesh, image, or face-key counts exist for this file. The Dec 8 measurement record lists Kasumi as "NO — partial download (51%)", not measured.
- **RAM gate:** `robust-stack/scripts/guard.sh --check-only` FAILED twice this lane (1,874 MB, then 2,488 MB free; needs ≥ 4,500 MB; no Blender running). Retry loop running in background: `refetch/per-model-log/_sources/gate_retry_counts.sh` (6 tries, 5 min apart, ~30 min horizon) — runs the Blender count ONLY if the guard passes; writes `kasumi_counts.json` into `refetch/per-model-log/_sources/`. Never forced. If the gate never opens, counts stay owed and this section is updated with the retry outcome.
- Blender on this machine: `~/workspace/blender/blender-5.2.0-linux-x64/blender` (5.2.0 LTS). Count script (this lane, read-only, never saves): `refetch/per-model-log/_sources/count_blend.py`.

## Textures pack contents (listed, not extracted — `unzip -l`)

- `Kasumi_textures.zip`: **135 files, 408,501,272 B uncompressed**, all under `textures/`, dated 2025-02-25.
- Includes: `Base color 01.png`, `Base.png`, `Base_BaseColor.png`, `Base Bump.jpg` (body base maps); `Dumitas_Arms.jpg`, `Dumitas_Face.jpg`, `Dumitas_Legs.jpg`, `Dumitas_Torso.jpg`; `Crop Top_00_*` set (alpha, base color, normal, roughness, wet map); `CO_Dress*` set; `DMAHleather*` set; `Gaiters_*`; `GoldenPalace_*` set (color, displacement, normal, specularity, translucency, transparency, wet map); `hair_a_*` / `hair_b_*` (base, normal, spec); G8F base maps (`G8_1FBaseEyesB_1007.jpg`, `G8_1FBaseFaceMapSSS_1001.jpg`, mouth maps, eyelashes, tear opacity); `Eyes81_D.jpg`; `Wet Skin G8F_*` set.
- Full listing is the zip's own table of contents (read with `unzip -l`); nothing was extracted.

## Bare-base verdict — not verified — blend unopened

- No evidence either way from the files in hand: the blend has never been opened, no render exists, and the manifest's `default_check` is `not-performed`. The registry §1 rule counts Blender originals as nude-capable by project rule — that is a registry claim, not file evidence, and is recorded as such, not as a verdict.
- The textures pack contains body base maps (`Base_BaseColor.png`, `Dumitas_Torso.jpg`, etc.), which is consistent with a bare-base build but proves nothing on its own.

## Materials / textures

- **In the blend:** unknown until the Blender count runs (images/materials counts owed).
- **Textures pack:** 135 files in hand (see listing above), SHA-verified.

## What's missing

1. Blender counts (shape keys incl. face keys, bones, meshes, images, materials) — RAM-gated, retry loop running.
2. Bare-base verdict with evidence — needs a Blender open + bright render.
3. Measurements (height/bust/waist/hips/thighs/weight) — none exist; owed after the count.
4. Textures zip staging — copy into `landing-staging/smutbase/kasumi/` + manifest entry (coordinator step; not done by this lane).
5. Licence — never captured; needs the project page's licence field read (a live-browser check, not this lane).
6. LANE3 export + GLB — not started; export only after counts are verified.

## Repo status

- **NOT landed.** Staged only: `landing-staging/smutbase/kasumi/` (blend + manifest.json). No commit, no push by this lane — landing is KNOWN-BLOCKED by the execution-risk flag (tripped on the landing clone Dec 9 ~20:36 CST; see JOB-2A-REPORT.md). No split pieces made (the coordinator stages centrally; this lane does not split).
- When the flag clears: stage the textures zip alongside the blend, then split ≤50 MB pieces → `binaries-pieces/kasumi/` (+ `-textures/`), commit, push, verify by read-back.
