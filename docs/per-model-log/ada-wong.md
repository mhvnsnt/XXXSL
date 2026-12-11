# Ada Wong — per-model log (STAGED-SOURCES lane)

- **Status:** STAGED — model archive in hand, SHA-verified. Archive NEVER opened: no RAR extractor exists on this machine, so no contents list, no counts, no render, no bare-base evidence yet.
- **Owner:** STAGED-SOURCES lane (this log is owned by this lane; no other lane writes it).
- **Date:** 2026-12-09 ~22:30 CST (Dec 10 ~04:30 UTC).

## Source

- **Project:** SmutBase — "Ada Wong (resident evil 4 remake)", maker **keyd10iori**
- **Project URL:** https://smutba.se/project/35856/
- **Licence:** not recorded in the staging manifest, the JOB-2A fetch report, or the fetch jobs JSON — not guessed. (SmutBase projects carry a per-project creator licence; the licence field was never captured for this one.)
- **Cost / access:** $0, free download, no sign-in, no payment — same proven SmutBase route as JOB-2A (project page → mirror page → go-link 302 → signed CDN URL na2.files.open3dlab.com).
- **Registry:** MASTER_REGISTRY.md §1 (SmutBase Blender original).

## Files (SHA-256 verified this lane, Dec 10 ~04:30 UTC)

| File | Size | SHA-256 | Manifest match |
|---|---|---|---|
| `landing-staging/smutbase/ada-wong/Ada-Wong-Blender_model.rar` | 230,824,812 B | `e584e38ccedfe3ee63dbe12a81c62bb220d1731fd29c68432d5d9558b0ba8df8` | MATCH — manifest.json in the same dir |

- **Intake copy:** `smutbase-fetch/fetch-b/ada-wong/Ada-Wong-Blender_model.rar` — same file, same size (fetch driver B). Fetch report (fetch-b/lane-b-report.json) records it `DOWNLOADED_VERIFIED` in 225.6 s via cdn_host na2.files.open3dlab.com, expected = got size and SHA.
- The Dec 8 measurement record caught this file at 51% (117,587,968 B) — the download has since completed.

## Counts

- **Not obtained — archive unopened.** No shape-key, bone, mesh, image, or face-key counts exist for this model. The Dec 8 measurement record lists Ada as "NO — partial download (51%)", not measured.
- **Why unopened:** the source is a `.rar` archive and **no RAR extractor exists on this machine** — `7z`, `7za`, `unrar`, `rar`, `unar`, and `bsdtar` are all absent, and Python has no `rarfile` module. The measurements lane hit the same wall (MEASUREMENTS-ALL-MODELS.md §3: "needs a RAR extractor (no unrar/7z/unar/bsdtar on this machine)"). This lane does not install tools or bypass anything; getting an extractor is a coordinator/parent step.
- **No extraction was attempted and none was done.** The archive's contents are NOT listed here because they cannot be seen — nothing is claimed about them.

## Bare-base verdict — not verified — archive unopened

- No evidence either way from the files in hand: the archive has never been opened, no render exists, and the manifest's `default_check` is `not-performed`. The registry §1 rule counts Blender originals as nude-capable by project rule — that is a registry claim, not file evidence, and is recorded as such, not as a verdict.

## Materials / textures

- Unknown until the archive is listed/extracted and the blend inside is opened. Nothing claimed.

## What's missing

1. A RAR extractor on this machine (or an extraction done elsewhere) — the blocking item for everything below.
2. Archive contents list (blend name, textures, extras) — owed once an extractor exists.
3. Blender counts (shape keys incl. face keys, bones, meshes, images, materials) — owed after extraction.
4. Bare-base verdict with evidence — needs a Blender open + bright render.
5. Measurements (height/bust/waist/hips/thighs/weight) — none exist; owed after the count.
6. Licence — never captured; needs the project page's licence field read (a live-browser check, not this lane).
7. LANE3 export + GLB — not started; export only after counts are verified.

## Repo status

- **NOT landed.** Staged only: `landing-staging/smutbase/ada-wong/` (rar + manifest.json). No commit, no push by this lane — landing is KNOWN-BLOCKED by the execution-risk flag (tripped on the landing clone Dec 9 ~20:36 CST; see JOB-2A-REPORT.md). No split pieces made (the coordinator stages centrally; this lane does not split).
- When the flag clears and the archive is extracted: split ≤50 MB pieces → `binaries-pieces/ada-wong/`, commit, push, verify by read-back.
