# OPEN-SOURCE / FREE SPORTS SYSTEMS — XXXSL

Researched 2026-12-06. Rule: **a licence is only "verified" if it was read in the project's own repo/listing in this pass.** Anything else is marked UNVERIFIED and is study-only until its LICENSE file is read directly. Code licence and asset licence are separate — a permissive code licence does not clear that project's art/models.

## Adopt / study table

| System | Licence (verified how) | What it gives XXXSL | Take | Do NOT take |
|---|---|---|---|---|
| **GameplayFootball** (orig. Bastiaan Konings Schuiling) | **SPLIT — read before use.** Original repo (BazkieBumpercar) is listed as **Unlicense / public domain**; the maintained fork (vi3itor) is listed as **Apache-2.0**. The copy vendored in XXXSL `builds/gameplayfootball` must be matched to its source before any reuse. | Complete 3D soccer: match logic, player AI/steering, ball physics handling, team play, camera. Already in repo and plays standalone (~20% soccer). | Match-logic and AI **patterns**; code only from the copy whose licence is confirmed, with its licence text kept. | Its player models/art as "free" without a separate asset check; any assumption that the vendored copy is the Apache fork. |
| **Google Research Football** (Google, built on GameplayFootball) | **Apache-2.0** (repo `setup.py`/licence field + multiple listings read in this pass). Repo archived (last push 2025) — usable, unmaintained. | Deterministic match simulation, multi-agent AI scenarios, observation/action design, Football Academy skill drills, difficulty-tiered opponent AI. Bullet-based physics in its engine. | AI/scenario/drill design; simulation structure for XXXSL's AI-vs-AI testing (Match 1 was AI-vs-AI — this is the reference for doing that rigorously). | Its bundled engine binaries/assets without checking their provenance (it inherits GameplayFootball assets). |
| **CMU Mocap Database** | **Free for all uses** (CMU site read in this pass): may be included in commercially sold products; **may not be resold directly, even converted**; attribution requested (mocap.cs.cmu.edu, NSF EIA-0196217). | 2,605 trials (XXXSL shelf: 2,514) — locomotion, sport, interaction motion. The animation depth of the whole project. | Retargeted clips inside the game (see ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md). | Never sell/ship the raw or converted dataset as a standalone product. |
| **Quaternius UAL + bases + Modular Outfits** | **CC0** (publisher; confirmed in prior repo research). | 46 UAL clips, canonical 65-joint rig, bases, 62 modular outfit parts. | Ship directly. This is the canonical animation/wardrobe backbone. | Don't confuse free Standard pack contents with the paid Source version (20 hairstyles etc.) — count what is actually downloaded. |
| **MakeHuman / MPFB** | **Exported assets CC0**; the application itself is GPL/AGPL (prior research). | Parametric bodies, 1,258 morphs, skins/hair/clothing starters, game rigs. | Ship the **exports**. Run the app as a tool. | Don't ship the application code inside the game; don't assume third-party MakeHuman community assets are CC0 (they carry their own licences). |
| **Godot Engine** | **MIT** (Godot docs read in this pass). | XXXSL's primary host engine: scene/animation/physics framework, AnimationTree, IK nodes. | Ship as the engine, keep notices per Godot's COPYRIGHT.txt (bundled third-party libs have their own licences). | — |
| **Jolt Physics** | **MIT** (project repo; also Godot 4.4+ integration). Already XXXSL's Godot physics. | Rigid body, character, ragdoll and soft-body physics; multithreaded, deterministic. | Ship; the ragdoll/special-physics layer is built on this. | — |
| **Bullet Physics** | **zlib** (widely published; engine inside Google Research Football — treat as verified at the library level, still read the vendored copy's licence file before shipping code from it). | Reference physics for the soccer donor stack. | Only via the engines above; no separate adoption planned. | — |
| **KayKit packs** (Kay Lousberg) | **CC0** (Godot Asset Library listing read in prior research). | Stylised characters, props, accessories, animation starters. | Ship parts/props where style fits; note: **no finger bones** on KayKit rigs. | Blocked until the itch.io $0 claim lands — do not mirror from unofficial sources. |
| **Microsoft Rocketbox** | **MIT** (prior research catalogue). | 115 rigged avatars, 417 animations, facial blendshapes — crowd/NPC bodies. | Crowd and fan/NPC population (SORTING_RULE: stock/fixed bodies are crowd, not league players). | Don't use as league hero bodies (style/quality bar). |
| **Kenney assets** | **CC0** (prior research catalogue). | Props and simple gear shapes. | Props only. | Not realistic wardrobe — do not file as kit pieces. |

## Study-only (copyleft or unclear) — read the patterns, ship none of the code

| System | Licence | Why study-only |
|---|---|---|
| **OpenFootManager** | **GPL-3.0** (repo metadata read in this pass) | Football manager sim: squad management, season/career structure — the reference for XXXSL's missing save/career design. GPL code in a shipped build would copyleft the build. Design donor only, clean-room the implementation. |
| **YSoccer** | **GPL-2.0** (project listings read in this pass; some third-party listings wrongly say GPL-3.0 — the project's own readme line is GPL-2.0) | Mature arcade soccer: competitions, tactics editor, team/player editors, kit styles, replay/highlights. Excellent **feature checklist** for league presentation. No code, no assets into XXXSL. |
| **Tux Football / Yoda Soccer** | GPL family | 2D arcade soccer; superseded by YSoccer for study purposes. No take. |
| **modelence/open-soccer** and similar no-licence repos | **No licence found = all rights reserved** | Excluded entirely. "Public on GitHub" is not a licence. This is the trap that the GameplayFootball split also warns about: verify the exact copy. |

## What does not exist (stop hunting for it)

- **No open-source wrestling game with a modular CAW-style wardrobe** comparable to WWE/Tekken was found in this or the prior research pass. The wardrobe system is built slot-by-slot (see FITTING_AND_WARDROBE_SYSTEM.md), not adopted whole.
- **No open-source basketball/football-11v11 Godot game** with a verified permissive licence and reusable systems was found. Basketball (~10%, paperwork only) and full football (0%) get built on XXXSL's own stat core + the soccer donors above for AI/match patterns.
- **Mixamo is not open**: free with an Adobe account, usable in games under Adobe's terms, **raw redistribution not allowed**. It is a rigging/animation *service*, never a shippable library. Do not file it as CC0 anywhere.
- **Bounded Buoyancy** (already vendored in the Godot project, swimming water proven): its licence was **not re-verified in this pass** — read its LICENSE in the vendored copy before the swimming mode ships.

## Adoption procedure (every future donor, no exceptions)

1. Identify the **exact** repo/copy and commit. 2. Read its LICENSE file directly; record licence + date + reader in this file. 3. Separately check asset licences inside it. 4. Decide: ship code / ship assets / study-only / excluded — and write which, here. 5. Keep the licence text with the vendored copy in the repo. A donor with no step-2 entry in this table is study-only by default.
