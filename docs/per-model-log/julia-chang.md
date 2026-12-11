# Julia Chang — per-model log (STAGED-SOURCES lane)

- **Status:** STAGED — model blend in hand, SHA-verified. Textures pack NOT in hand. Blender re-count pending on the RAM gate (retry loop running); all counts below are **from record** until the gate opens.
- **Owner:** STAGED-SOURCES lane (this log is owned by this lane; no other lane writes it).
- **Date:** 2026-12-09 ~22:30 CST (Dec 10 ~04:30 UTC).

## Source

- **Project:** SmutBase — "[Julia Chang]" (Tekken), maker **Mokujinh**
- **Project URL:** https://smutba.se/project/d9392d3f-0757-4343-94df-a5564722cde6/
- **Licence:** not recorded in the staging manifest, the JOB-2A fetch report, or the fetch jobs JSON — not guessed. (SmutBase projects carry a per-project creator licence; the licence field was never captured for this one.)
- **Cost / access:** $0, free download, no sign-in, no payment — route proven in JOB-2A (Anubis PoW solved in Python, project page → mirror page → go-link 302 → signed CDN URL na2.files.open3dlab.com, curl with browser UA + Referer).
- **Registry:** MASTER_REGISTRY.md §1 (SmutBase Blender original).

## Files (SHA-256 verified this lane, Dec 10 ~04:30 UTC)

| File | Size | SHA-256 | Manifest match |
|---|---|---|---|
| `landing-staging/smutbase/julia-chang/Julia-Chang_model.blend` | 23,727,736 B | `ad05c159cc999a5450ef1a954dce401a39356e4742462e7b5115384145a233b2` | MATCH — manifest.json in the same dir |
| `Julia-Chang_textures.7z` (expected) | 286,045,671 B (expected) | `d409e852097fcd5003cb2603ad6c1445653add6933cec9399ff3b63c35d70f29` (expected) | NOT IN HAND — no copy anywhere in `~/workspace/xxxsl-work` (searched Dec 10 ~04:30 UTC); staging manifest lists model only, "textures pending (driver B fetching Julia-Chang_textures.7z)" |

- **Intake copy:** `smutbase-fetch/fetch-b/julia-chang/Julia-Chang_model.blend` — same file, same size (fetch driver B). Fetch report (fetch-b/lane-b-report.json) records Julia's re-fetch attempt erroring on a project-page read timeout — the blend in hand is the earlier Dec 9 03:13 UTC route-test download (JOB-2A: "Route test: Julia-Chang_model.blend, 23,727,736 B, SHA-verified, 479 KB/s").

## Counts — from record (measurements, Dec 8)

Source: `measurements/batch-fetch-jobs.md` (Batch D) + raw profile `measurements/julia_profile.json`. Measured from this exact blend (SHA verified MATCH at measure time). **Not re-counted in Blender this lane — RAM gate closed (see below).**

- **Shape keys: 8** — Basis, VagOpen, MustardUI Float - Hide Nipples, AnusOpen, Anus Pull, AnusIn, AnusClosed, MustardUI Float - BodyType2 — all at default on open (BodyType2 = 0.0).
- **Rig: 611 bones.**
- **Images in file: 378.**
- **Body mesh:** bare `Julia Body`, 7,131 verts. 188 boundary edges (not fully watertight — genital/anus openings), so volume/weight is approximate.
- **Face keys:** none separated in the record — the 8 keys above are the full list; no dedicated face/expression keys recorded.
- **Outfits (from record):** Bikini, Classic, Jaycee, Nature, Researcher, T4, T6, T7.
- **Hairstyles (from record):** Classic, Free, Jaycee Mask, T6, T7.
- **Pose on open:** T-pose (arms horizontal).

## Measurements — from record (Batch D, same method as Batch C)

- Height 5'8.7" (1.745 m) · Bust 41.3 in · Waist 26.3 in · Hips 43.9 in · Thighs 23.4 in per thigh · Weight ~151 lb (±20%, ~121–181 lb).
- Body-type variant: fit athletic fighter — slim waist, moderate hips, full chest; slimmer than all five favorites; waist-to-hips 0.60.
- Record notes: fullest bust of any model measured so far (41.3 in, above Megami's 35.3 in); narrowest waist (26.3 in) and narrowest hips (43.9 in) measured yet; smallest thighs (23.4 in per thigh). Bust second reading 42.3 in at z=1.38 m sits just below where arms join the loop — 41.3 in at z=1.34 m reported. Hips 43.9 in loop at z=0.91 m is pelvis+thighs merged at crotch level; clean loop just above reads 40.0 in at z=0.95 m. Thigh rule: one thigh, upper, per leg (two clean closed loops) — do not compare directly with the favorites' thigh numbers until their rule is re-checked.
- Raw mesh verts run z 0.0004–1.745 m; the file's `Julia Body` bound_box (z 0.165–1.647 m) is stale/posed — always use raw verts for height here.

## Bare-base verdict — YES (from record, measured)

- The measured mesh IS the bare body: bare `Julia Body` mesh only, no clothes in the measured set, with VagOpen/Anus shape keys and a bare-base build. **Bare base present.**
- Not yet re-proven by a render this lane (no render run — RAM gate).

## Materials / textures

- **In the blend (from record):** 378 images in file.
- **Textures pack:** NOT in hand — `Julia-Chang_textures.7z`, 286,045,671 B expected, SHA `d409e852…` (from jobs-b.json). Still missing; the fetch driver B job for it has not completed. Until it lands, the blend's packed images are the only textures in hand.

## What's missing

1. `Julia-Chang_textures.7z` — not on disk anywhere; fetch owed (driver B).
2. Blender re-count + render check — blocked on the RAM gate (see below). Counts above are from the Dec 8 measurement record, not a fresh open.
3. Licence — never captured; needs the project page's licence field read (a live-browser check, not this lane).
4. LANE3 export + GLB — not started; export only after textures land and counts are re-verified.

## RAM gate (Blender counts)

- `robust-stack/scripts/guard.sh --check-only` FAILED twice this lane: 1,874 MB free, then 2,488 MB free (needs ≥ 4,500 MB; no Blender running either time). Free disk 55 GB — disk is fine, RAM is the block.
- Retry loop running in background: `refetch/per-model-log/_sources/gate_retry_counts.sh` (6 tries, 5 min apart, ~30 min horizon) — runs Blender counts for Julia + Kasumi ONLY if the guard passes; writes `julia-chang_counts.json` / `kasumi_counts.json` into `refetch/per-model-log/_sources/`. Never forced. If the gate never opens, the counts stay "from record" and the retry outcome is recorded here.
- Blender on this machine: `~/workspace/blender/blender-5.2.0-linux-x64/blender` (5.2.0 LTS). Count script (this lane, read-only, never saves): `refetch/per-model-log/_sources/count_blend.py`.

## Repo status

- **NOT landed.** Staged only: `landing-staging/smutbase/julia-chang/` (blend + manifest.json). No commit, no push by this lane — landing is KNOWN-BLOCKED by the execution-risk flag (tripped on the landing clone Dec 9 ~20:36 CST; see JOB-2A-REPORT.md). No split pieces made (the coordinator stages centrally; this lane does not split).
- When the flag clears: stage textures 7z alongside the blend when it arrives, then split ≤50 MB pieces → `binaries-pieces/julia-chang/` (+ `-textures/`), commit, push, verify by read-back.
