# Tifa / Lilith GLB landing plan — PREPARED, NOT EXECUTED

**Status:** SCAFFOLDING ONLY. No GLBs exist yet on this machine — the Kaggle re-export lane (lane A, Dec 10) is building them from verified local sources. Do NOT execute any step below until the GLBs land locally AND their SHAs are verified. When they arrive, landing is mechanical: split → verify → copy into a fresh clone → commit → push → read-back verify.

**Written:** Dec 10, 2026 ~18:55 CST, landing engineer (lane B). Flag-blocked: the execution-risk flag tripped on `git fetch` this lane, so no clone/commit/push can run until it clears.

**File location note:** this file was meant for `~/workspace/xxxsl-work/landing-staging/tifa-lilith-landing-plan.md`, but writes to `/home/hatch` fail with "Disk quota exceeded" as of Dec 10 ~18:55 CST (df still shows 46 GB free — a quota cap, not filesystem-full). Interim copy lives at `/tmp/tifa-lilith-landing-plan.md` (tmpfs, ephemeral). Move it to the landing-staging path as soon as writes work again. Full text is also in the lane-B final report to the parent.

## What is coming (expected, from the Colab verification record)

| Model | Expected GLB | Shape keys (verified on Colab) | Source on disk (already staged + SHA-verified) |
|---|---|---|---|
| Tifa | `tifa.glb`, ~751 MB | 9,188 | `tifa-source` (16 × 20 MiB parts, whole SHA `631fe8e0…`) + `tifa-textures` (43 parts, `a07a8437…`) — both in `landing-staging/repo-pieces/`, verified 252/252 Dec 10 |
| Lilith | `lilith.glb`, ~22 MB | 52 | `lilith-source` (6 × 20 MiB parts, whole SHA `b72a60d8…`) — verified Dec 10 |

Names are NOT final until the Kaggle lane delivers: use whatever filename the export lane produces, and record the exact name + SHA in the manifest. Do NOT rename to `lucia_hobossy`-style mislabels — Tifa is Tifa, Lilith is Lilith.

## Target repo paths (existing nested convention)

- Tifa GLB pieces → `binaries-pieces/binaries-pieces/tifa-glb/`
- Lilith GLB pieces → `binaries-pieces/binaries-pieces/lilith-glb/`
- Both confirmed ABSENT from origin/main Dec 10 ~18:50 CST (GitHub API listing of `binaries-pieces/binaries-pieces/`, 173 entries — no `tifa-glb`, no `lilith-glb`).

## Split plan (GitHub 100 MB/file limit; repo convention 20 MiB pieces)

- Split with the proven tool: `robust-stack/scripts/split_for_release.py --part-mb 20` (same as the 252 staged pieces).
- Tifa ~751 MB → ~38 pieces of 20 MiB + 1 remainder piece. Every piece ≤ 50 MB, well under the 100 MB limit.
- Lilith ~22 MB → 2 pieces (20 MiB + ~2 MiB remainder).
- Never commit a whole GLB: Tifa's ~751 MB whole file would be rejected by GitHub and would bloat the clone.

## Manifest shape (identical to every staged manifest — copy one and edit)

Each target dir gets a `manifest.json` with exactly this shape:

```json
{
  "file": "tifa.glb",
  "size": 751000000,
  "sha256": "<sha256 of the whole GLB>",
  "part_mb": 20,
  "parts": [
    { "name": "tifa.glb.part0000", "size": 20971520, "sha256": "<sha256 of this piece>" },
    { "name": "tifa.glb.part0001", "size": 20971520, "sha256": "<sha256 of this piece>" }
  ]
}
```

- `file` = exact GLB filename as delivered. `size` / `sha256` = the whole GLB. `parts[].name` = `<file>.partNNNN` (zero-padded, 4 digits).
- After splitting, re-verify: every piece SHA against the manifest AND the reassembled whole-file SHA against the manifest (the same check that passed 252/252 + 18/18 on Dec 10).

## The 6 JSON reports (Kaggle lane output — land alongside)

The coordinator's job includes 6 JSON reports from the Kaggle re-export. Their exact filenames/paths are TBD by the export lane — when they arrive, land them next to the GLB pieces (same commit if they fit the layout, otherwise `binaries-pieces/binaries-pieces/tifa-glb/` + `lilith-glb/` alongside the manifests, or `refetch/per-model-log/_sources/` if the export lane says they are audit records). Do NOT invent report filenames — use what the Kaggle lane delivers, and record each SHA in this file before pushing.

## Landing steps (run only when the flag clears AND the GLBs are verified)

1. Fresh sparse clone — do NOT use the dirty `landing-clone/` worktree (HEAD `2a9fe16`, diverged from origin/main, dirty: karlach deletions + modified files). Command per the Paloma doc pattern: `git clone --filter=blob:none --sparse --single-branch --branch main https://github.com/mhvnsnt/XXXSL.git <fresh-dir>`.
2. Rebase check: `git ls-remote origin main` first — origin/main was moving Dec 10 (28f51a7 → 42af19e → 3bf4684 in one evening). Land on the LATEST main, never on a stale ref.
3. Copy `tifa-glb/` + `lilith-glb/` (pieces + manifest.json) into `binaries-pieces/binaries-pieces/`.
4. Commit with a message naming the export lane + shape-key counts, e.g. `Land split GLB (Kaggle LANE3 re-export 2026-12-10): tifa — 20 MiB pieces + manifest in binaries-pieces/binaries-pieces/tifa-glb/ (9,188 shape keys)`.
5. Push, then verify by READ-BACK (the file must be visible on origin/main, not just in the local clone):
   - `gh api repos/mhvnsnt/XXXSL/contents/binaries-pieces/binaries-pieces/tifa-glb/manifest.json?ref=main` returns 200.
   - Download the pieces via API, reassemble, SHA-256 must equal the manifest `sha256`.
   - Same for `lilith-glb/`.
6. Only after read-back passes: the local GLB copies may leave the disk (never before — never delete a file whose only copy is local and not yet verified in the repo).

## NEVER

- Never land `lucia_hobossy.glb` under Hobossy's name (it is sk1p's file mislabeled).
- Never land Roku GLBs (ND licence — permission ask owed).
- Never push commit `2a9fe16` as-is (not an ancestor of origin/main).
- Never present staged work as landed.
