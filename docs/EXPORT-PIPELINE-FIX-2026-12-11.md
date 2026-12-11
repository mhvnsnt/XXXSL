# Export pipeline fix — never lose a long job to a dead session again

Jay, Dec 11 16:51 CST: "what's the top industry standard solution instead of just keep noting and mentioning that it failed instead of fixing it and get it pulled in and wired up so it gets fixed and solved."

This is that fix, written plain. It applies to every export and render from now on, all games.

## What kept failing, in plain words

We ran a long, heavy job — Tifa's export, 9,188 shape keys, 176 meshes, 226 images — inside a notebook session you have to sit and watch [interactive session]. Those sessions are built for short tries, not hour-plus jobs. They die quietly: the page says "Draft Session off," the run looks alive, nothing is actually running, and because the job saved nothing along the way, we lose everything and start over.

Evidence, Dec 11 alone: interactive export attempts ran **61 minutes, 66+ minutes, and 136 minutes** with no GLB ever produced. Cells 1–6 passed every time (sources verified, Tifa counted 9,188 exact) — the export step itself got orphaned when the session died. Colab losses before this were the same shape: long job, watched session, session dies, all-or-nothing, nothing saved.

**Root cause: a long CPU job in an interactive session, with no checkpoint, all-or-nothing.** Not the model, not the exporter, not the script — the fixed script passed every check put in front of it.

## The industry standard way

How studios and cloud pipelines actually run long jobs:

1. **Batch jobs, not watched sessions** [batch execution]. You hand the job to the machine's queue, it runs server-side, output is saved whether or not anyone is looking. Kaggle "Save & Run All," GitHub Actions, a render farm queue — same idea everywhere.
2. **Split the work** [job decomposition]. One model per job, one stage per step. Lilith (52 keys) never waits behind Tifa (9,188). A failure costs one piece, not the whole run.
3. **Save after every stage** [checkpointing]. Each finished stage writes its output to storage that outlives the machine [durable storage] — private bucket, repo, versioned output folder — before the next stage starts.
4. **Safe to rerun** [idempotent / resumable]. Rerunning skips finished stages by checking fingerprints [SHA-256]. A retry continues; it never restarts from zero and never duplicates.
5. **A machine sized for the job, running headless** [dedicated compute]. Enough memory up front, no screen, no session to babysit. Memory/size estimated before starting [preflight], not discovered by dying.
6. **A queue with logs, heartbeat, and timeout** [job management]. The job writes progress lines as it goes; silence past a set limit means dead, and we switch route instead of waiting hours on a corpse.
7. **Outputs versioned with fingerprints** [artifact management]. Every GLB lands with its report, size, and SHA-256, verified by reading the file back — morph counts equal to source (Tifa 9,188 = 9,188, Lilith 52 = 52).

None of this is new invention. No-scratch law: these are existing tools and patterns, pulled in and wired up.

## Our wired route, ranked

### Route 1 — Kaggle batch (running now)

Tifa/Lilith fixed notebook went to **Save Version → Save & Run All** batch at ~16:50 CST Dec 11, Private, CPU, Internet ON. Server-side run, output persisted. Download links valid until **Dec 13, 12:42 PM CST**. On completion download: `lilith.glb`, the 6 JSON reports, `lilith-textures.json`, `renders.json`, 8 stills + sidecars, `out/` split pieces + manifest; whole `tifa.glb` only if pieces are incomplete. Verify counts, fingerprint, stage/land in private `mhvnsnt/XXXSL`.

Going forward on Kaggle: batch is the default for anything over ~15 minutes. Interactive is for checking only — counts, preflight, small tests.

### Route 2 — Oracle reader machine, headless job (ready if batch fails)

We already have a running Oracle machine from the rescue (`rescue-reader2`, Ubuntu 24.04) and a private bucket (`rescue-2026-12-11`) with verified uploads. **Do not interfere with the rescue upload running on it** — export work waits until rescue copy-out finishes, or uses a separate instance scaled within the trial credits (~$247 left, ends Dec 17; no PAYG, no paid shape without Jay).

Exact steps, existing script, no new exporter:

```bash
# 1. Get inputs + driver onto the machine (sources verified local, exact sizes;
#    upload links also valid to Dec 13 12:42 CST)
#    tifa5_v1_11_0.blend 318,228,088 B · tifa5_textures_v11.zip 897,930,391 B
#    Lilith_V2.0.blend 107,796,896 B · lane3_export.py · verify_glb.py
sha256sum tifa5_v1_11_0.blend Lilith_V2.0.blend   # must match manifest

# 2. Install Blender 5.2.0 headless (same version that verified on Colab;
#    Tifa's blend is a 5.0 file, 4.x cannot open it)
# 3. Lilith FIRST (small job proves the route), as a background job with logs:
nohup blender --background --python lane3_export.py -- \
  Lilith_V2.0.blend out/lilith.glb out/lilith-report.json \
  > logs/lilith.log 2>&1 &
# 4. Checkpoint immediately: upload lilith.glb + report to private bucket,
#    verify size + SHA-256 read-back. Only then start Tifa, same pattern:
nohup blender --background --python lane3_export.py -- \
  tifa5_v1_11_0.blend out/tifa.glb out/tifa-report.json \
  > logs/tifa.log 2>&1 &
# 5. Verify by reading the GLB back (verify_glb.py): morphs 52 / 9,188 exact.
# 6. Split GLBs into ≤50 MB pieces + manifest of sizes/SHA-256, upload pieces
#    to bucket, then land in private repo; local copies off only after
#    fingerprint read-back matches.
```

Exporter settings unchanged, per the exporter rule: Blender's own glTF 2.0 exporter, `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`, unmute every shape key, unhide hidden meshes, view-layer prep in the export copy only. Out of memory = bigger machine or quiet window, never a switch flipped to False.

### Route 3 — GitHub Actions (small models)

Free runners, batch by nature, output as versioned artifacts. Good for Lilith-size and smaller, counts, verification, split/land steps. Not for Tifa-size: runner memory/time limits make it the wrong tool, and pretending otherwise repeats the pattern.

### Route 4 — Local quiet window (last resort)

This machine is 6 GB. Local export only when nothing else is running, one model at a time, Blender lock respected, output checkpointed to repo/bucket immediately. Eirie proved the local route works for Genesis-8-size girls; Tifa-size does not belong here.

## Rules going forward — every export, every render

1. **Never interactive over ~15 minutes.** Checking and preflight interactive; real work batch/headless.
2. **Checkpoint every stage** to durable storage before the next stage starts. A dead machine costs minutes, not the job.
3. **Small before big.** Lilith-size proves the route, then Tifa-size runs it. Never debug a pipeline on the biggest model.
4. **Separate jobs per model.** One failure never blocks or repeats another girl's finished work.
5. **Output to storage immediately**, fingerprint-verified read-back, then land in the appropriate private repo in ≤50 MB split pieces. Whole files only, never shrunk.
6. **Heartbeat + timeout.** Progress logged; silence past the limit = dead. **Failure means switch route the same turn** — batch → Oracle → Actions/local by size — never retry the same dead route and note it again.
7. **Preflight every job:** source sizes/fingerprints, key/mesh/image counts, memory estimate, machine chosen to fit. Counts verified in the GLB read-back, not the Blender screen.
8. **Private always.** Kaggle notebooks/outputs Private, bucket private, repos private. Nothing paid without Jay's explicit say.

## If the batch also fails

No new decision needed from Jay — Route 2 executes same turn: inputs are already verified locally at exact sizes and upload links live until Dec 13 12:42 PM CST; driver script is `refetch/kaggle-tifa-lilith/lane3_export.py` as-is. Lilith first on the Oracle machine (after rescue upload clears, or a separate trial-credit instance), checkpoint to bucket, verify 52 = 52, then Tifa, verify 9,188 = 9,188, split, land. Report exact error from batch, not a retry of it.

## Score

Export pipeline: interactive all-or-nothing (0 for 3 on Dec 11, 61/66+/136 min) → batch + checkpoint + ranked fallback routes, wired and documented. Tifa/Lilith counts owed until GLBs verified: clean girls stay 6/234 until they land and show moving.
