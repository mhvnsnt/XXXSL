# PER-MODEL LOG INDEX — everything every XXXSL model comes with

Written Dec 9 ~22:35 CST (coordinator merge of the document-everything lane, Jay's order Dec 9 ~22:24 CST). Scope: the 109 approved models (APPROVED-LIST-2026-12-08.md) + Eirie and Gemma (out of the 109 set, documented by the SPECIALS lane).

## Headline counts

| Bucket | Count |
|---|---|
| Per-model logs written | **32** (30 approved with a file + Eirie + Gemma) |
| Approved models with a file in hand | **30 / 109** |
| Approved models with NO file anywhere reachable | **79 / 109** — listed honestly in §3, "NO FILE IN HAND — NOT DOCUMENTED" |
| Morph/shape-key counts verified from the files | 19 GLBs (comparable totals) + Tifa 9,188 + Lilith 52 + Roku 34/1,229 + Julia 8 (from record) + Eirie (baked morphs) + Gemma 896 (source) |
| Counts still owed (Blender-gated, RAM gate refused all lanes) | Ayane, Honoka, Christie, Mai, Kasumi, Ada (rar unopened) |
| Logs in `refetch/per-model-log/` | 32 `.md` + `COVERAGE-109.md` (109-row table) + `eerie-face-hair-addendum.md` (merge owed — `eerie.md` flaps) + `_sources/` supplements + 2 Roku verify JSONs |

Method: GLB counts are the COMPARABLE total (sum over meshes of the max targets in one primitive) read with pure Python (`refetch/colab-export/verify_glb.py`) — never the raw per-primitive sum. `.blend` counts only where the guard passed (it did not for any lane this round — free RAM 1,461–2,557 MB vs the 4,500 MB minimum). Face keys are separated ONLY where the file separates them; everywhere else the file mixes face + body morphs on merged meshes. Bare-base verdicts come from the file/render evidence only, never assumed. Full detail lives in each model's log — this index is the map, not the evidence.

## §1 — Documented models (32)

| Model | Log | Morph / shape keys (comparable) | Face keys | Rig | Textures | Bare base | File / repo status |
|---|---|---|---|---|---|---|---|
| Ada Wong | ada-wong.md | not counted (rar unopened) | — | — | — | not verified | Rar 230,824,812 B in hand, SHA-verified; staged manifest; not landed |
| Ayane | ayane.md | not counted (guard refused) | — | — | — | not verified | Blend 458,368,316 B in hand; not landed |
| Baker / Paloma Duarte | baker.md | 0 | 0 | 25 joints | 0/9 mats, 0 images | NO | **REMOVED Dec 9 (Jay's call)** — GLB still in repo; removal staged, push flag-blocked |
| Bayonetta | bayonetta.md | 928 | mixed | 214 joints | 23/45 mats, 32 images | YES, textured | GLB in repo; source rar staged (unopened — no RAR extractor) |
| Cammy | cammy.md | 1,120 | mixed | 277 joints | 32/41 mats, 46 images | YES, textured | GLB in repo; textures staged; model blend NOT in hand (re-fetch in progress) |
| Christie | christie.md | not counted (guard refused) | — | — | — | not verified | Zip 459,046,251 B in hand (blend 1,005,286,188 B inside); not landed |
| Chun-Li | chun-li.md | not counted (rar unlistable) | — | — | — | not verified | Rar 202,913,920 B in hand; not landed |
| Eirie | eerie.md (+ addendum) | morphs baked at 1.0 (Body 16,556 deltas, Head 6,106 deltas) | face = Head morph dial (0–1) | 188-bone rig | 15 images | YES, textured | **IN THE GAME** (commit 7e02a1b); source zip staged; hair/physics owed |
| Esau (Female Dark Esau) | esau.md | 114 | mixed | 122 joints | 0/3 mats, 0 images | YES, untextured | GLB in repo; re-export queued (Kaggle) |
| Gemma | gemma.md | 896 (source) | — | 695-bone armature | 60 images (source) | not yet known | **NO GLB** — sources gone from /var (wiped); documented from wireup reports; export owed in a quiet window |
| Honoka | honoka.md | not counted (guard refused) | — | — | — | not verified | Blend 242,308,836 B in hand; not landed |
| Hsien-Ko | hsien-ko.md | 144 | mixed | 284 joints | 0/11 mats, 0 images | YES, untextured | GLB in repo; re-export queued (Kaggle) |
| Julia Chang | julia-chang.md | 8 (from record) | — | 611-bone rig (from record) | 378 images (from record) | YES (measured) | Blend 23,727,736 B in hand; staged; textures 7z still missing |
| Karlach | karlach.md | 6,687 | mixed | 199 joints | 4/55 mats, 1 (1×1) image | YES, untextured | GLB in repo; re-export queued (Kaggle); Minthara contamination itemised |
| Kasumi | kasumi.md | not counted (guard refused) | — | — | — | not verified | Blend 254,923,553 B + textures 378,831,951 B in hand; staged |
| Laura Matsuda | laura-matsuda.md | 56 | mixed | 375 joints | 18/34 mats, 30 images | YES, textured | GLB in repo |
| Lilith (Diablo 4 v2.0) | lilith.md | 52 (source = GLB, Colab-verified) | — | 697 bones | 63 images | not yet known | **GLB on Colab only, NOT on this machine** — in transit via Drive; sources staged |
| Lucia (sk1p) | lucia-sk1p.md | 389 | mixed | 180 joints | 5/29 mats, 1 (1×1) image | YES, untextured | GLB in repo; skin fix PARKED on RAM gate; never `lucia_hobossy` |
| Mai Shiranui | mai-shiranui.md | not counted (guard refused) | — | — | — | not verified | Model 7z 141,542,662 B + textures 7z 440,915,714 B in hand; not landed |
| Malevola | malevola.md | 668 | mixed | 197 joints | 16/25 mats, 22 images | YES, textured | GLB in repo |
| Mandy | mandy.md | 715 | mixed | 356 joints | 30/36 mats, 61 images | YES, textured | GLB in repo |
| Marisa | marisa.md | 14 | mixed | 614 joints | 17/18 mats, 25 images | YES, textured | GLB in repo (bare base proven by morph names `AnusOpen`, `VaginaOpen`) |
| Master Raven | master-raven.md | 4 | mixed | 561 joints | 54/55 mats, 128 images | NOT proven | GLB in repo; no genital mesh/material — Tekken costume meshes + ~40 rig-widget meshes shipped in file |
| Menat | menat.md | 700 | mixed | 260 joints | 30/34 mats, 26 images | YES, textured | GLB in repo |
| Mileena | mileena.md | 79 | mixed | 212 joints | 0/13 mats, 1 (1×1) image | YES, untextured | GLB in repo; re-export queued (Kaggle) |
| Roku (God of Nothing) | roku.md | Cabot v2.0 34 == 34 MATCH; gifdoozer 1,229 == 1,229 MATCH | Cabot 8; gifdoozer 204 FACS | — | — | NO bare base, both | **ND LICENCE HOLD** — measure-only; nothing staged or landed |
| Selene (Underworld) | selene.md | 0 | 0 | 0 joints | 0/75 mats, 0 images | NO | **REMOVE** (re-export lane) — rig-less merged mesh |
| Sindel | sindel.md | 2,205 | mixed | 477 joints | 14/85 mats, 1 (1×1) image | YES, untextured | GLB in repo |
| Thrud | thrud.md | 3,716 | mixed | 185 joints | 7/32 mats, 1 (1×1) image | YES, untextured | GLB in repo; source rars staged (unopened — no RAR extractor) |
| Tifa Lockhart | tifa.md | 9,188 (source = GLB, Colab-verified; 9,237 was over-count) | mixed | 915 bones | 226 images | YES (from record — body mesh is the bare base) | **GLB on Colab only, NOT on this machine** — in transit via Drive; sources staged |
| Valentina | valentina.md | 809 | **174 separated FACS** (only file that separates them) | 266 joints | 3/21 mats, 1 (1×1) image | YES, untextured | GLB in repo; no hair mesh at all (bald as shipped) |
| Vicki | vicki.md | 802 | mixed | 356 joints | 35/41 mats, 58 images | YES, textured | GLB in repo |

Texture-loss cluster (GLB carries a single 1×1 px placeholder image; skin untextured in-GLB though bare-base geometry is present): Karlach, Lucia, Sindel, Thrud, Valentina. Same re-export treatment (relink + LANE3) as already queued for Karlach/Lucia. All 19 first-21 GLBs contain **0 animations**.

## §2 — Staging map (what is staged for the repo, push flag-blocked)

- **Logs staged:** all 32 per-model logs + this INDEX.md + `COVERAGE-109.md` + `_sources/` supplements, copied to `landing-staging/per-model-log/` with a SHA manifest; target repo path `refetch/per-model-log/`.
- **Model files staged (split into 20 MiB pieces + manifest.json, target `binaries-pieces/binaries-pieces/<slug>/`):** `landing-staging/repo-pieces/` — ada-wong-source, julia-chang-source (single file, no split needed), kasumi-source, kasumi-textures, bayonetta-source, thrud-source, thrud-textures, tifa-source, tifa-textures, cammy-textures, lilith-source, eerie-source, honoka-source, ayane-source, chun-li-source, mai-shiranui-source, mai-shiranui-textures, christie-source. Full list + SHAs in `landing-staging/repo-pieces/STAGING-MANIFEST.md`.
- **Already in the repo (no staging needed):** the 19 first-21 GLBs at `builds/siren_league_game/models/`; Eirie's GLB at `binaries-pieces/binaries-pieces/eerie-glb/` (commit 7e02a1b).
- **NOT staged:** Roku (ND hold), `lucia_hobossy.glb` (mislabeled sk1p copy), Bannon models (different game), Tifa/Lilith GLBs (not on this machine yet — Colab/Drive in transit).
- **Push is KNOWN-BLOCKED:** the execution-risk flag tripped on the first `git clone` Dec 9 ~20:36 CST (landing lane) and the removal staging ~21:30 CST. No push attempted, no GitHub-API write workaround. When the flag clears: one push of the staged tree, verified by read-back.

## §3 — No file in hand (79 approved models — NOT DOCUMENTED)

Every name below was searched read-only in all reachable locations (see COVERAGE-109.md for the method). Each is recorded there as "NO FILE IN HAND — NOT DOCUMENTED". Nothing is claimed about any of them.

Atlanta Alphas (12): Rosa Delgado, Summer Brooks, Coral Reyes, Ruby Hart, Brenda "Brick" Mason, Tara Vale, Diamond Cole, Lexi Lane, Black Widow, Wonder Woman, Jinx, Lara Croft.
The HellHounds (9): Lilith REWORK (Diablo 4), Millie, Succubus 4K, Cerberus, Lucifer, Beelzebub, She-Hulk, Lady Dimitrescu, Evelynn.
Sleepy Hollow Mythics (10): Assumi, FemHawke, Huntress, Female Draenei, Sheeva, Zero Gravity Alien, Urbosa, Savera, Tamira, Morrigan.
Carolina Clothed's (20): Monica Hale, Zoe Lindgren, Tasha Greer, Ebony Slater, Shanice Boyd, Nadia Petrova, Scarlett Vane, Amber Sloane, Natasha Ferro, Sana Iqbal, Juno Park, Marla Eddings, Romy Castellano, Britta Sorensen, Debbie Kowalski, Rochelle Vance, Bambi Sorrel, Liz Marano, Alana Prescott, Winnie Callahan.
Overwatch Squad (11): Ana Amari, Widowmaker, Pharah, Brigitte, Zarya, Mercy, Symmetra, Sojourn, Illari, Junker Queen, Sombra.
Dead or Alive Squad (5): Mila, Tina Armstrong, Rachel, NiCo, Momiji.
Resident Evil Squad (4): Jill Valentine, Claire Redfield, Ashley Graham, Sheva Alomar.
Fighting-Game Squad (7): Reina, Nina Williams, Jade, Tanya, Jacqui Briggs, Cassie Cage, Juri Han.
Unassigned (1): Nova.

## §4 — Open items (owed, not hidden)

- **Blender counts owed** (RAM gate refused every lane — free RAM 1,461–2,557 MB vs 4,500 MB minimum): Ayane, Honoka, Christie, Mai (blend inside 7z), Kasumi, Julia (Blender re-count; record count is 8). A background gate-retry loop (`_sources/gate_retry_counts.sh`) is still running for Julia + Kasumi — check `_sources/julia-chang_counts.json` / `kasumi_counts.json` later and fold counts into the logs.
- **RAR wall:** no RAR extractor on this machine (no 7z/unrar/unar/bsdtar, no Python rarfile). Ada, Bayonetta, Thrud (×2), Chun-Li archives are unopened and unlistable. Getting an extractor (or extraction done elsewhere) is a parent step. 7z listing works via `py7zr` in `~/workspace/xxxsl-work/venv/` (used for Mai).
- **Tifa/Lilith GLBs in transit:** verified on Colab, files never landed anywhere (Jay's Dec 9 ~22:27 correction). Drive copy route waits on Jay's one tap; task expires 23:47 CST. Do NOT call them landed until SHAs verify locally.
- **Eirie addendum merge owed:** `eerie.md` flaps in/out of existence (filesystem sync issue, content intact). `eerie-face-hair-addendum.md` + merge script `/tmp/append_eerie_face_hair.py` are staged; merge only when the file is stable (present twice, same size/mtime). Do NOT recreate `eerie.md` from scratch.
- **Gemma sources gone:** `/var/gemma-work/` wiped a second time ~02:37 UTC Dec 9; the verified v2 GLB (181,579,052 B, 896/896 morphs, per SPECIALS lane from the wireup reports) died with it. Rebuild/export owed in a quiet window from the repo-staged sources once they exist.
- **Licences:** none recorded in any SmutBase manifest, fetch report, or jobs JSON for the staged models — recorded as "not recorded, not guessed" in every log. DAZ game use is flagged as needing the $50 Interactive Licence per product (Jay's call, not bought).
- **Fetch failures (Dec 9 batches):** 25 SmutBase targets failed on page timeouts — Mila, NiCo, Rachel, Momiji, Tina Armstrong, Jill Valentine, Lara Croft, Sombra, Jade, Jacqui Briggs, Cassie Cage, Nina Williams, Reina, Widowmaker, Mercy, Pharah, Ana Amari, Symmetra, Sojourn, Illari, Brigitte, Tanya, Claire Redfield, Ashley Graham, Cammy (model blend). No files.
