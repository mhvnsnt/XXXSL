# RUN STEPS — Tifa + Lilith Kaggle re-export (browser run)

## ⏰ DEADLINE FIRST — Dec 11, 2026 ~11:02 CST

The 33 download links inside the notebook **expire Dec 11 ~11:02 CST (17:02 UTC)**.
Start this run before then. After that the links are dead and the sources must
be re-uploaded from the local machine (the sources themselves are safe —
SHA-verified copies sit at `~/workspace/xxxsl-work/first21/`).

## What this run does

Re-exports Tifa Lockhart and Lilith v2.0 as GLB files with Blender's own
exporter, on Kaggle's free GPU session. The Dec 9 Colab exports verified
clean (Tifa 9,188 morphs, Lilith 52) but the files were LOST — the Drive
copy never landed and the Colab session is gone. This run makes them again
so they can go into the repo. The notebook is
`kaggle_tifa_lilith_export.ipynb` in
`~/workspace/xxxsl-work/refetch/kaggle-tifa-lilith/`.

Nothing in this run is paid. No Kaggle API key is needed — everything
happens in the Kaggle website in the browser.

## Before you start

1. **Kaggle account.** Sign in at https://www.kaggle.com — click
   **Continue with Google** and pick **fmmg.mars@gmail.com** (Jay's
   account — never show him a sign-in card for this, just click through).
2. **Possible blocker — phone verification.** Kaggle may ask for phone
   verification before the first notebook run. That needs **Jay's phone**
   — if the verification screen appears, stop and tell Jay exactly that;
   do not guess or skip it.
3. **New notebook, GPU on, Internet on.** Create a new notebook
   (or File → Upload notebook — see step 4), and in the notebook
   settings turn the **accelerator to GPU** (2x T4, ~29 GB RAM) and
   **Internet ON**. Internet must be on or the Blender download and the
   chunk downloads fail. A CPU-only session does NOT have enough RAM —
   Tifa's export peaked at 5.58 GB and the notebook stops itself under 8 GB.
4. **Upload the notebook.** In Kaggle, open the notebook editor and use
   File → Upload notebook (or drag the file in), picking
   `kaggle_tifa_lilith_export.ipynb` from
   `~/workspace/xxxsl-work/refetch/kaggle-tifa-lilith/`.
   Confirm it shows **20 cells**.
5. **Keep the tab alive.** A Kaggle session lasts at most 12 hours and
   goes idle after ~20 minutes of no activity. The Tifa export is the
   long step (the whole Colab run took ~5 hours). Keep the tab open and
   check in regularly — do not close the tab or end the session until
   every download in the last step is verified.

## Run the cells, top to bottom, in order

The notebook's own comments number the steps Cell 1–14 (the 4
`%%writefile` cells that write the helper scripts sit between Cell 2
and Cell 3 and need no input — just run them). **Tifa first, then
Lilith, one at a time. Do not run two export cells at once.**

| Step | What it does | Success looks like |
|---|---|---|
| Cell 1 — environment check | RAM + disk check | `RAM + disk OK` (RAM ~29 GB). If it stops, you are not in a GPU session — switch the accelerator to GPU and start over. |
| Cell 2 — install Blender 5.2.0 | Downloads Blender 5.2.0 from blender.org (Clarkson mirror if the first link fails) | Prints `Blender 5.2.0` and `Blender 5.2.0 OK at …`. Why 5.2.0: Tifa's blend is a Blender 5.0 file, so 4.x cannot open it, and 5.2.0 is the exact version that verified on Colab. |
| %%writefile × 4 | Writes `lane3_count.py`, `lane3_export.py`, `verify_glb.py`, `render_still.py` into `/kaggle/working/tifa-lilith/` | Each prints `wrote … bytes`. |
| Cell 3 — download sources | Downloads the 33 chunks, reassembles the 3 source files, SHA-checks every chunk and every whole file | `ALL 3 SOURCES VERIFIED` (tifa blend 318,228,088 B, Lilith blend 107,796,896 B, Tifa textures zip 897,930,391 B). **Any SHA mismatch stops the run — never export from a bad file. Report the exact mismatch.** |
| Cell 4 — Tifa textures | Unzips Tifa's textures next to the blend | `extracted … files` (225 files under `textures/`). |
| Cell 5 — Lilith textures | Tries to fetch Lilith's textures from the repo; never blocks the run | Either `LILITH TEXTURES FETCHED: 38 pieces, … files extracted`, **or** `LILITH TEXTURES NOT FETCHED: …` with a note. The second one is EXPECTED — the repo is private, so Kaggle gets a 404 without a login. The run continues either way: the Colab run proved Lilith exports fine from the blend alone (her textures are packed in the .blend). Either way a `lilith-textures.json` is written — download it. |
| Cell 6 — count Tifa | Counts shape keys in Tifa's source blend | `TIFA SOURCE COUNT MATCHES (9,188)` — 9,188 keys, 176 meshes, 8 armatures, 915 bones, 226 images, 0 muted. Any other number: STOP and report it. |
| Cell 7 — EXPORT TIFA | The long step (~9k morphs). Do nothing else while it runs. | Prints `LANE3 EXPORT DONE` and the `tifa.glb` file exists (expect ~751 MB). |
| Cell 8 — verify Tifa | Reads the GLB back and compares morphs to the source | `TIFA VERIFIED: morph counts match (9,188 = 9,188)`. Anything else: STOP, do not continue to Lilith — report both numbers. |
| Cell 9 — count Lilith | Counts shape keys in Lilith's source blend | `LILITH SOURCE COUNT MATCHES (52)` — 52 keys, 48 meshes, 1 armature, 697 bones, 63 images, 0 muted. |
| Cell 10 — EXPORT LILITH | Exports Lilith (much quicker than Tifa) | Prints `LANE3 EXPORT DONE` and `lilith.glb` exists (expect ~22 MB). |
| Cell 11 — verify Lilith | Reads the GLB back and compares morphs | `LILITH VERIFIED: morph counts match (52 = 52)`. Anything else: STOP and report both numbers. |
| Cell 12 — renders | 8 bright, textured, full-body stills (plain light-grey background): per model — bare front, bare 3/4, clothed front, clothed 3/4 | `ALL 8 STILLS RENDERED` plus one line per still. Each still has a `.json` sidecar saying which clothing objects were hidden (bare shots) and how many images were missing. **Look at the stills before reporting.** If a bare still hid 0 clothing objects, its sidecar says the still shows the source default state — that is honest, not a failure. |
| Cell 13 — split GLBs | Splits each GLB into ≤50 MB pieces + `out/manifest.json` (repo-ready) | `tifa … bytes -> … pieces`, `lilith … bytes -> … pieces`. Tifa should be ~16 pieces, Lilith 1. |
| Cell 14 — final listing + SHAs | Lists every output and prints both GLB SHA-256s | Both SHAs printed. Expect Tifa ~751,495,576 B / `df5f09c3…` and Lilith ~22,369,520 B / `cb1b6a84…` (the Dec 9 values) — size/SHA may differ slightly; **what must match exactly is morphs: Tifa 9,188, Lilith 52.** |

## Download (do this now — do NOT end the session first)

From the Kaggle file browser, download everything in
`/kaggle/working/tifa-lilith/`:

- `tifa.glb`, `lilith.glb`
- The 6 JSON reports: `tifa-count.json`, `tifa-export.json`,
  `tifa-verify.json`, `lilith-count.json`, `lilith-export.json`,
  `lilith-verify.json`
- `lilith-textures.json`, `renders.json`
- The 8 stills in `stills/` (+ their `.json` sidecars):
  `tifa_bare_front.png`, `tifa_bare_three-quarter.png`,
  `tifa_clothed_front.png`, `tifa_clothed_three-quarter.png`,
  `lilith_bare_front.png`, `lilith_bare_three-quarter.png`,
  `lilith_clothed_front.png`, `lilith_clothed_three-quarter.png`
- From `out/`: the split pieces + `out/manifest.json` (fallback if a
  whole-GLB download fails — reassemble with the manifest SHAs)

**Verify the downloads on the other side first** (SHA-256 against the
values Cell 14 printed — Tifa `df5f09c3…` / Lilith `cb1b6a84…` if they
match Dec 9, otherwise the new values Cell 14 printed). Only then end
the Kaggle session or delete `/kaggle/working/tifa-lilith/`. Unlike
Colab there is **no Drive copy as a backstop** — the downloads ARE the
landing. If a download fails, re-download from the still-running
session; do not close it.

## After the download verifies

Hand the GLBs + reports + stills to the export lane for the repo
landing (split pieces + manifest, same as any other model). The landing
plan is staged at
`~/workspace/xxxsl-work/landing-staging/tifa-lilith-landing-plan.md`.
The landings are currently gated on the push flag — the files land when
it clears, staged-not-landed until then. Do NOT present anything as
landed until the repo read-back verifies.

## If something goes wrong

- **A cell asserts / errors:** stop, copy the exact error + the last
  few lines of output, and report it. Do not re-run the export blindly.
- **Session dies mid-run:** start a fresh GPU notebook, upload the
  notebook again, and run from Cell 1. The download cell skips chunks
  already verified, and the count/export cells are safe to re-run — but
  only before the Dec 11 ~11:02 CST link deadline. After the deadline,
  flag it immediately: a re-upload from the local machine is needed.
- **Out of memory:** the notebook stops itself rather than flipping any
  export switch. Never change an export setting to make it fit — the
  rule is fixed: morphs on, always. Report it and wait for a quiet
  window / retry.
- **Kaggle asks for phone verification:** stop and tell Jay — that step
  needs his phone.
