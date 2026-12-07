# AGENTS.md ADDITIONS — XXXSL

Append the section below, verbatim, to the repo's AGENTS.md, and mirror rules 1–12 into the repo workflows index (REPO_INDEX_AND_WORKFLOWS.md). Source specs live in `~/workspace/xxxsl-wiring/` (FITTING_AND_WARDROBE_SYSTEM.md, ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md, OPEN_SOURCE_SPORTS_SYSTEMS.md, PROGRESS_TO_100.md, HANDOFF_WIRING.md). If a rule below and a spec disagree, the spec wins and this section gets corrected.

---

## WIRING RULES — fitting, animation, sourcing, progress (added 2026-12-06)

### Progress reporting
1. Every status report carries the current board from PROGRESS_TO_100.md (overall ≈40% at adoption). A percentage moves only on proof — a real 3D render, a test output, a live run. Code written, files staged, or jobs "reported done" in chat move nothing.
2. Update PROGRESS_TO_100.md in the same commit as the work that changes a number. Counters (girls, models, clips, parts) are updated with the percentages.
3. Expansion content (new sports, new kit lines, new features) starts only after the board reaches 100%. Stabilisation order: binaries land → pilot animations → universal retarget → fitting → model defects/exports → kits → FiveM live → shell → expansion.

### Fitting and wardrobe
4. Uniform whole-piece scaling is banned. Every garment/gear fit is per-segment, per-axis, from the target body's landmark measurements (fitting spec §3 table), with the slot's clearance added. The target's measurements are recorded in her manifest before fitting.
5. Canonical-route girls share one skeleton and one morph set; garments are authored once on the neutral base and carry the same morph deltas. Hero-route girls keep unique bodies and are fitted by wrap-style transfer only.
6. Hard gear (helmet, facemask, visor, pad shells, cleat soles, mouthguard) mounts on bone sockets with zero skin weights. Semi-rigid gear (knee brace, elbow pad) binds its core to the joint bone. Textiles are skinned with weights data-transferred from the body underneath — never hand-painted from zero when a body exists, never fitted by eye.
7. Every occupied slot hides its declared body regions (poke-through system). Garments are never enlarged to hide clipping. Bodies that are separate part meshes (e.g. Selene's 55 parts) take no hide-based slots until re-based onto a continuous body.
8. Team variants are material/palette swaps on one geometry. Decals (wordmark, badge, name, number, eye-black) are a separate decal pass; a kit without its decals rendered on the worn model is not finished.
9. A piece counts as fitted only when all 8 automated QA gates pass (scale sanity, origin, penetration in rest + 5-pose set, weights, hide, 3-view real render, decals where applicable, in-engine toggle). Failures are recorded as `FIT-FAILED (<gate>)` in the manifest.
10. Count parts, never combinations. Picker combination counts are banned from status reports.

### Animation and retargeting
11. Retargeting transfers animation only. It never modifies target geometry, and no job may delete, merge, or rename a bone on a target rig, or drop shape keys, morphs, materials, or physics bodies. Missing bones are handled in the mapping table with a stiffness note; extra bones stay, at rest or procedurally driven.
12. One clip library, stored on the canonical rig (Quaternius 65-joint). Each model has exactly one versioned mapping table (canonical → target). Fix the table, never the clip and never the rig.
13. Originals are read-only; all work on copies; outputs are new files with SHA256 recorded in the manifest (applies to models, clips, and kits alike).
14. Pilot-first order is mandatory: canonical base proves a clip set first, then the stress-test model (Tifa, for her ~5,300 shape keys), then the exported set in defect order. A clip is "universal" only after it passes playback acceptance on the pilots and a batch spot-check.
15. The preservation checklist (retarget spec §5) runs before and after every model's animation/fitting/export pass: file hashes, bone count + name hash + hierarchy, shape key count/names/rest values, morphs, mesh/vertex counts, materials, physics body count/type/parameters, toggles, rest-pose renders. Any unexplained delta = fail and roll back.
16. IK (two-bone arm/leg, foot, hand/contact, look-at) is a runtime layer on top of retargeted clips. IK setups are measured per model from her own rest pose and stored in her mapping table; they are never copied between models.
17. Paired clips (throws, slams, celebrations) ship as two canonical clips plus a shared contact sheet. Never bake a pair into one scene; never adjust one participant's rig to fit the other.
18. CMU mocap may be included in the shipped game but never resold as data, even converted; the CMU attribution line goes in the game's acknowledgements. KayKit-sourced motion carries no finger data (no finger bones on those rigs) — log it, don't fake it.

### Sourcing and licences
19. Free first; shipping sources are CC0/CC-BY (or MIT/Apache/zlib/Unlicense for code/systems) with the licence verified by reading the donor's own LICENSE file, and the licence text kept with the vendored copy. No licence file = all rights reserved = excluded. Code licence and asset licence are checked separately.
20. No commercial game files in the repo or the shipped game: no WWE 2K, Tekken, Def Jam, or any other commercial rip — meshes, textures, or code. Commercial games contribute public slot taxonomy and style references only. (This restates PUSH_BINARIES.md; it is not optional.)
21. Model quality bar: rigged, nude-capable/bare-body default, high quality, every capability the default models have or better. No statues, no unrigged models, no low quality — especially from Sketchfab. New garments are built from real asset pieces and patterns first; hand-tooling/improvisation only for genuine gaps, and logged as such.
22. Genesis 9 is renders/reference only (Interactive Licence not bought). Mixamo is a service, not a shippable library. GPL donors (OpenFootManager, YSoccer class) are design study only — clean-room any implementation, ship none of their code or assets.
23. Signings are the boss's call: proposals are prepared, nobody is assigned without his yes. Paid candidates get free substitutes hunted. No purchases without explicit boss approval.

### Verification and handoff
24. No concept images in progress reporting unless the boss asks. Proof is real 3D renders (front / three-quarter / back for wardrobe; in-engine captures for gameplay).
25. Any job involving binaries is verified in the repo (file present + hash matches manifest) before it is reported as landed. The GitHub connector is text-only; a binary job "pushed" through it did not land.
26. PR #1 is not merged (its own instruction, restated in PUSH_BINARIES.md). Boss-only gates — FiveM Cfx key, Rosa's PC files, CodeWalker go-ahead, scoring ruling, CircleCI OAuth, signing picks — are surfaced, never routed around.

## TOP-LEVEL STANDARD (boss, 2026-12-06 — see TOP_LEVEL_STANDARD.md)
27. Use only top-level industry-standard current tools (exporters, decoders, extractors, converters, fitting, retargeting). Never ship output from a known-broken tool; name tool + version + failure and move to the next standard tool.
28. No lazy substitutions: no procedural stand-ins for real assets, no uniform scaling, no hand-tooling what a standard tool or real source already provides. Hand-build only genuine gaps or true innovations, and record the gap.
29. Do and fix in the same session wherever possible. A logged gap must carry the fix attempted, the tool used, and a named next action with an owner. An audit that ends in an unfixed list has failed.
30. Nothing held hostage: everything made or recovered is pushed to main (or its named repo) the same session, with manifests and hashes. Work on one disk or in one chat is not done.
31. Every progress report ends with ranked, research-based suggestions (next steps, tools, sources) with the payoff of each. Accepted suggestions become tracked work.
32. PICTURE-FIRST, EVERY TURN (boss, 2026-12-06, repeated three times — never again): whenever a candidate, model, outfit, or visual option is mentioned to the boss, SHOW its picture in the same message. Text-only candidate lists and text dumps about visual things are a failed deliverable. If a picture cannot be pulled, say exactly why in one line and give the page link — never silently substitute a text description.
33. NOTHING HOSTAGE, INCLUDING KNOWLEDGE: every handoff document, ledger, audit, and review produced in any session is pushed to this repo (main) the same session. Work or knowledge that lives only on one agent's machine is the exact failure that lost the 132-file set.
