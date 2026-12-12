# LANE 3 — THE INDUSTRY-STANDARD EXPORTER

Date: Dec 6–7, 2026. Repo read live at HEAD `7008588` (the task brief said
`e4bf4ba`; the repo moved during the work — six commits landed while it was
being read). Proof model: Mileena. Everything below was read from the files
themselves, never guessed.

## 1. How the shape keys died — the exact cause, from the files

The short version Jay asked for: **it was not one broken exporter. It was
two different causes, and the big one was a switch nobody flipped.**

### Cause A — muted shape keys (Mileena, Malevola, Marisa)

Mileena's source `.blend` carries 79 shape keys. Her old exported `.glb`
carried 7. I re-ran the export myself on her real source file and found
the exact reason:

- 72 of her 77 body shape keys are **muted** in the source file — switched
  off in Blender (the maker's whole DAZ-style dial set: `PBM…`, `FBM…`,
  `CTRL…` body and breast dials). Only 5 keys are live.
- Blender's own glTF exporter **never exports a muted shape key**. Its own
  code says so, word for word (`skip_sk` in the exporter that ships inside
  Blender 4.2.0: "Do not export: if muted").
- Proof: exporting her source with morphs switched ON but nothing unmuted
  gives exactly 7 morph targets — the same 7 the repo's manifest records.
  Unmuting the 72 keys first, then exporting with morphs ON, gives all 79.

So Mileena's keys did not die because the exporter lacks morph support.
They died because they were muted in the source and nobody unmuted them
before export. Malevola (670 in source, 668 carried — lost 2) and Marisa
(15 in source, 12 carried — lost 3) show the same small-loss pattern.

### Cause B — a deliberate skip for size (Tifa — nearly all of the loss)

Tifa is where almost everything was lost: her manifest lists 9,187 shape
keys across her 63 meshes in the source and 0 carried. Her manifest's own
note records why, in its own words:

> "morphs NOT exported (GIRL_NO_MORPHS): source shape keys recorded in
> source inventory; GLB size limit on this VM"

That was a deliberate decision to leave the morphs out because the file
would have been too big for the machine doing the export — not an exporter
that cannot do morphs. The other 11 models that had shape keys kept
nearly all of them, which proves the export route used for them could
carry morphs.

**Count warning — the repo's own numbers disagree about Tifa.** Three
different counts exist in repo docs: the manifest's per-mesh sum (9,187),
Part 2A / GAME_STATUS_AND_PHASES.md ("~5,300 shape keys inventoried but
not exported"), and the inventory file ("0 of 1,784"). They are different
ways of counting (per-mesh vs. unique names), and none of them has been
settled. The Mileena proof verified the manifest's counting on her file
(79 per-mesh = 79 counted in Blender), but Tifa's true count is only
settled by her re-export with before/after counts. Her source is a
Blender 5.0 file on the other computer only (see §5).

### Cause C — two export scripts with morphs hard-switched off

Two scripts in the repo set `export_morph=False` in writing:

- `builds/route_battle_3d/export_model.py` (the Laura/Karlach demo
  exporter), line 441: `('export_morph', False)`.
- `builds/siren_league_game/modules/fighter3d/tools/aelia_blender.py`
  (the Aelia demo exporter), line 335: `export_morph=False`.

Neither one cost anything on its own model — Laura and Karlach have 0
shape keys in their sources — but either script reused on a morph-heavy
model would strip every key. Both need fixing (see §3).

### The full 16, from their own manifests

Source vs. carried shape keys, per model, read from
`builds/siren_league_game/models/manifests/<girl>.json`:

| Girl | Source | Carried | Lost |
|---|---|---|---|
| Baker | 0 | 0 | 0 |
| Bayonetta | 928 | 928 | 0 |
| Cammy | 1,118 | 1,118 | 0 |
| Female Dark Esau | 226 | 226 | 0 |
| Hsien-Ko | 144 | 144 | 0 |
| Karlach | 0 | 0 | 0 |
| Laura Matsuda | 0 | 0 | 0 |
| Lilith v2.0 | 52 | 52 | 0 |
| Malevola | 670 | 668 | 2 |
| Marisa | 15 | 12 | 3 |
| Master Raven | 3 | 3 | 0 |
| Menat | 964 | 964 | 0 |
| Mileena | 79 | 7 | 72 |
| Selene | 0 | 0 | 0 |
| Thrud | 3,716 | 3,716 | 0 |
| Tifa Lockhart | 9,187 | 0 | 9,187 |
| **Total** | **17,102** | **7,838** | **9,264** |

Tifa alone is 99% of all lost keys. Eleven of the sixteen carried
everything they had.

## 2. The industry-standard export route (standing procedure)

**Tool: Blender's own glTF 2.0 exporter** (`bpy.ops.export_scene.gltf`,
the Khronos glTF-Blender-IO add-on that ships inside Blender). Verified
two ways: the Blender manual (docs.blender.org, glTF 2.0 — "Data - Shape
Keys: Export shape keys (morph targets)") and this VM's Blender 4.2.0
install, where the exporter's own defaults are `export_morph=True`,
`export_morph_normal=True`, `export_skins=True`. No third-party exporter,
no paid tool, no new software. The DAZ/Diffeomorphic side is not the
problem: those morphs arrive in the `.blend` as ordinary Blender shape
keys, and the export step is this same Blender exporter.

**Do this, in this order, for every model:**

1. Open the source `.blend` as-is. Never export from a shipped/served file.
2. **Unmute every shape key** on every mesh (`key_block.mute = False`).
   Keys at value 0.0 stay at 0.0, so the model still looks the same at rest.
   This is the step that was missing. Skip it and the exporter silently
   drops every muted key.
3. **Unhide viewport-hidden meshes** (Mileena had 5 hidden in the viewport;
   a selection-based export leaves them out).
4. Select the character meshes + the main armature, then export:
   - `export_format='GLB'`
   - `export_morph=True`, `export_morph_normal=True`
   - `export_skins=True`, `export_def_bones=True`
   - `export_apply=False` (baking modifiers can break the shape-key stack)
   - `export_yup=True`, `export_animations=False` (animation pass separate),
     no lights, no cameras
5. **Verify by reading the exported file itself** (not by looking at the
   Blender screen): count morph targets per mesh, joints, and skin-weight
   coverage, and compare against the source counts. The proof passes only
   if the shape-key count matches exactly.

The exact runnable version of this procedure is
`exporter-proof/export_proof2.py` (plus `inspect_mileena.py` /
`inspect_keys.py` for the counting).

## 3. The proof — Mileena, before vs. after, from the files

Proof model: **Mileena**. Her real source file
(`MileenaMKX_v2.2.blend`) is in the repo itself as split pieces
(`source_chunks/models/mileena.blend.parts/`); reassembled here and
hash-checked (SHA-256 `9cdf5fd4…00432`, 170,644,732 bytes — exact match
with the repo's MANIFEST.json). Lane 1's refetch folder was checked too:
it holds free bases and parts, but no other fetched source with shape
keys — Mileena from the repo is the right proof, and she is one of the 16.

**Source, read in Blender 4.2.0:**
- 18 real meshes; shape keys (not counting Basis): body 77, belt 1,
  mask 1 — **79 total**
- 72 of the 77 body keys muted; only 5 live (4 driven by bone drivers,
  plus `HideNipples` at value 1.0)
- Armature `Mileena_Rig`: 546 bones (matches her manifest's 546)
- Skin weights: 0 unweighted verts on every skinned mesh

**Exports, all from that same source file:**

| Run | Morphs | Unmuted | Morph targets out | Joints |
|---|---|---|---|---|
| Control (old behaviour) | OFF | no | **0** | 212 |
| Morphs ON, nothing else | ON | no | **7** (body 5, belt 1, mask 1) | 212 |
| **Fixed** | **ON** | **yes (72)** | **79 (body 77, belt 1, mask 1)** | **212** |

The middle run matters most: it reproduces the repo manifest's 7 carried
keys exactly, which proves the old export already had morphs switched on
and the keys died on the mute switch, not the morph switch.

**Fixed export verified two independent ways:**
- Direct read of the `.glb` file (pygltflib): 79 morph targets, names
  kept (`CTRLBreastsImplants`, `FBMBodySize`, `FBMFitnessDetails`, …),
  212 joints, 0 verts with zero skin weight.
- Re-imported back into Blender: body 77 shape keys, belt 1, mask 1,
  armature 212 bones.

**Verdict: PASS.** 79 of 79 source shape keys survive, same count, names
kept, bones 212 = the manifest's 212.

Proof files: `~/workspace/xxxsl-work/refetch/exporter-proof/` — source
copy, all three exported files, before/after counts
(`before_after_counts.json`), the scripts, and a README. (Note: the proof
export holds 12 meshes, not the manifest's 15 — the 5 viewport-hidden
meshes were left out and the 2 sai hand props included instead. None of
the hidden meshes carries shape keys, so the 79-of-79 result stands, but
a complete re-export must unhide them first.)

## 4. What this changes about the earlier claim

Jay's correction said a broken exporter killed the shape keys. The files
say something more precise: **the exporter was fine — the keys were
muted in the source (Mileena) or deliberately left out for file size
(Tifa), and two demo scripts do have morphs hard-switched off.** The fix
is still the industry-standard exporter, but with the unmute step added —
morphs ON alone only recovers 7 of Mileena's 79. Any re-export that
skips the unmute step will report the same loss again.

## 5. Still owed

1. **Tifa re-export** — the big one (9,187 keys by the manifest's count,
   or ~5,300, or 1,784 — unsettled until counted). Blocked on two things:
   her source `.blend` lives only on the other computer, and it is a
   Blender 5.0 file, so it needs Blender 5.x (this VM has 4.2.0, which
   cannot open it). Run the §2 procedure on the builder's machine and
   record before/after counts.
2. **Malevola (−2) and Marisa (−3)** — tiny losses, almost certainly the
   same muted-key cause; re-export each with the §2 procedure and record
   before/after.
3. **Fix the two hard-off scripts** — `export_model.py` line 441 and
   `aelia_blender.py` line 335: `export_morph=False` → `True`, plus the
   unmute step, before either is reused on a morph-heavy model.
4. **Complete Mileena re-export** — unhide her 5 viewport-hidden meshes
   and re-run, to land a full 15-mesh file (this proof's 12-mesh file is a
   proof, not a finished game model).
5. **Roll-out** — the same §2 procedure + before/after count check for
   every future export; a manifest that records `shape_keys_carried` must
   equal the source count or name the gap.

## What Jay must tap or do

Nothing right now — the proof is done and the procedure is written; the Tifa re-export waits on her source file reaching a machine with Blender 5, which needs the other computer.

## STANDING RULE — the exporter, no regressions (Jay, Dec 8 ~19:00 CST)

Jay's repeated order, recorded here because agents kept regressing to hand-written export scripts:

- **The ONLY exporter is Blender's own glTF 2.0 exporter** (`bpy.ops.export_scene.gltf`, Khronos glTF-Blender-IO, ships inside Blender, free), with the §2 procedure above. No third-party exporter, no paid tool, no new software — and no hand-written export script.
- **No custom export script, ever.** No script that does material surgery, texture downscaling, re-rigging, or tattoo compositing inside the export step. The Gemma v2 export script (`export_gemma_v2.py`) is the banned route: it produced black skin, missing hair, wrong eyes, flat hair, and a dropped normal map.
- **No `export_morph=False`, no `export_morph_normal=False`.** The aelia script is fixed to `True` + unmute step (committed in the clone Dec 8, rides the next push); export_model.py is not in this checkout (whole route_battle_3d folder missing on disk here) — still owed. If the standard exporter runs out of memory, wait for a quiet window and retry — never flip a switch to False.
- **Fix problems in the SOURCE file, not in the export.** Eyes, hair, skin, or missing pieces get fixed in the `.blend` (or an export copy of it), then the standard exporter runs on it.
- **This rule goes in every agent's brief.** Every subagent doing export/render work carries it. It is also in AGENTS.md and MEMORY.md. If a future turn contradicts it, the rule wins.
