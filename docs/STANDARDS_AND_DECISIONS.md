# XXXSL — Standards and Decisions (canonical)

This document is the canonical in-repo record of the boss's standing rules and
rulings for XXXSL. It consolidates what was previously only said in chat and in
the working decision log (`DECISIONS.md`). If anything elsewhere conflicts with
this document, this document wins until the boss rules otherwise.

First landed: 2026-12-08, on the boss's order: "Document all that into the repo,
don't just say it — everything we've been talking about, make sure it all gets
documented into the repo, not just said."

---

## 1. Top-Level Standard

- **Best industry-standard, current tools and methods only**, for every kind of
  work: export, decode, extract, convert, fit, retarget, render. Never use a
  known-broken tool, and never take a lazy shortcut or a procedural stand-in
  when the standard method exists.
- **No silent downgrades.** If a step cannot be done at full spec (for example
  textures downscaled to fit a render), that is a defect to name, not a
  workaround to ship quietly. If a machine or spec limit blocks full-spec work,
  **name the exact spec needed** — do not paper over it.
- **Do and fix, don't just log.** A noted gap without a fix attempt and a named
  next action is unfinished work.
- **NO BLOCKERS.** A "blocker" is a job, not a verdict. Every limit has a
  workaround — oversized files get chunked under the limit, gated routes get an
  alternate route, missing tools get installed — and the workaround gets
  executed in the same session. A limit is never presented as a stopping point.
- **Nothing held hostage. Incremental landing.** Every finished item (model
  fetched/verified/extracted, doc, fix) goes into this repo, on `main`, the
  moment it is done, one by one — never batched and pushed at the end — with
  manifests and hashes.
- **Exact file states, always.** Report states precisely: *in repo / on this
  machine / being fetched / sign-in in progress*. "Owned" must never be used to
  mean a file is in hand when it only means the source was listed or claimed.
  Nothing counts as acquired while it merely sits in a phone Downloads folder
  or on one machine.
- **Progress reports end with ranked, research-based suggestions** for what to
  do next and why. Percentages on the progress board move only on proof.
- Files over GitHub's per-file limit go in as chunks under the limit (per the
  repo's `source_chunks` precedent) until every file is in.

## 2. Full-Binding Standard (boss, 2026-12-08)

- **Every model is processed with everything she ships with, fully bound:**
  her rig, her toolchain, her renders, any animations and poses included in
  her file, her shape keys and morphs — nothing left on the table, nothing
  stripped to make a file easier to handle. Files are never allowed to "choke
  the machine" into a reduced pipeline; if the machine is the limit, the spec
  fix gets named and pursued (see Section 1).
- **Physics:** most models do not ship with physics. The league holds
  top-level industry-standard physics packages, and those packages get wired
  onto **every** model.
- **Animation:** some models do ship animations, poses, keys and shapes that
  help animate them; those are documented per model and used. On top of that,
  the league's own animation libraries are retargeted onto **every** model
  until all of them play. Animations are proven working on one pilot model
  first, then applied universally — non-destructively, without sacrificing any
  model's bones, physics/special physics, shape keys or morphs, with a
  preservation check before and after per model.
- **Gaps get filled.** Every gap a model ships with (physics, animation,
  anatomy, textures, expressions) gets a fix path from what the league holds
  or can get, not just a note.
- **The record of all of this is the per-model inventory** in
  `model-inventory/` — one sheet per model: what she has and comes with, what
  she doesn't, and what we hold that can be added (physics, clothes, hair,
  morphs and keys, face and features, makeup, tattoos, accessories), including
  the animations/poses she ships, any physics package she ships, her
  rig/toolchain line, and the held physics packages slated for her.

## 3. Candidate and Hunt Rules

- **FREE ONLY.** Hunts come back free only. A paid item is bought only when
  the boss gives **explicit money words for that specific item** — a "get"
  tap on a paid item is **not** a buy authorization. (Set 2026-12-08: a buy
  queued off a tap was cancelled the same session; see Section 5.)
- **Visual-first searching, at catalogue scale.** Candidates are found by
  scrolling catalogue grids — most popular, most recent — and judging the
  **pictures**, through the thousands of options, not by keyword terms or
  listing copy. Listing text and maker copy are not evidence and get no vote.
  Sweeps traverse whole catalogues and report back in batches; a partial
  sample presented as a full sweep is a failed deliverable, because limited
  options limit the scope and the spectrum.
- **No attractiveness filtering or verdicts — ever.** Who is sexy or hot is
  **the boss's call alone**. Hunts and sweeps never filter, rank or verdict on
  sexiness. They present **every** pictured in-lane candidate that passes the
  objective gates (free, bare-capable, rigged, licensed) and file body-type
  lanes descriptively. (The sweep line "none sexier than Larae" is void —
  availability only.)
- **Picture-first presentation, every time.** Any candidate, model or outfit
  mentioned gets its **actual picture shown in the same message**. A text-only
  list of visual options is a failed deliverable. If a picture genuinely
  cannot be pulled, say why in one line and give the page link — never
  silently substitute a description.
- **Diversity is filed from pictures, not labels.** Physique variance across
  the whole spectrum (10–25 sub-variants/combinations: thicker/fatter/muscular,
  bimbo, extreme hourglass, BBW, BBL, pornstar-type, shortstack, tall, and
  everything between) and Black, Latina and Asian women in every lane, with
  realistic face variance at GTA 6 grade. Body shape, size and stature are
  **not** age disqualifiers — adult women span all shapes and sizes, including
  very short / dwarfism-range and small-chested bodies; shortstack-type adult
  models are wanted diversity, and adult versions of characters are fine. Only
  actual minors / child-form depictions are out.
- **Every new get gets a smooth D0 default render shown to the boss** — shown,
  not logged.

## 4. Signing Standard

- **Bare + anatomy in the file is core.** The game's default and base is a
  bare body with anatomy present. A candidate who cannot go bare is never
  suggested for a player slot (bare-incapable finds are background pool only),
  and for candidates who can go bare, **the model file is checked for anatomy
  before she is presented for signing**. Every signing yes is conditional
  until D0-verified: bare body base, clothing removable/swappable, nothing
  fused, anatomy present.
- **Versions with invisible or missing parts get replaced and deleted.** A
  version whose body is missing pieces gets replaced by an anatomy-complete
  version, and the broken version is deleted — it is not needed, because the
  bare anatomical base is one of the most important parts of the game.
  Current cases: the **Master Raven old port** (head only) and the **Gerudo
  patch-body pack** (see Section 5).
- **Exception — Lilith (Vana3D) is KEPT** (boss, 2026-12-08 11:04). This
  version is good and does not get deleted. Only a **proven better** version,
  with the boss's approval, could replace her.
- **Default attire = the bare body** (D0 = bare body + hair + tattoos). The
  bikini is its own separate part set and attire, swapped in or out like any
  other attire. **Exception: Carolina Clothed's** — their default is with
  clothes, the bikini is secondary, bare bodies come later.
- **Per-player identity inside team kits:** same team colours/jersey family,
  but every player varies her look (tied shirt, crop top, pads-only, long
  sleeve, shorts vs short tights, arm sleeve, gloves or none, helmet type,
  visor or none, mouthpiece or none, accessories, face paint) — more
  individuality than real sports games, street-football/Blitz style. Clothing
  is fitted to each individual model's body, size and physique (landmark/
  segment measurements, like WWE 2K / Tekken fitting) — never one uniform
  overall scale.
- **Physique lock.** A model's body, face, bones, keys and morphs are never
  changed without the boss's explicit say-so for that model. Donor transfers
  (best rigs, shape keys, morphs, expressions, physics, labelled per model
  from her file) are **additive only**, with donor provenance and licence
  recorded.
- **Components are additive dials, never overwrites**, recorded in each
  girl's manifest and wired into the customization / parts-selection /
  creation menus from one data feed. Components sit under attires; attires
  refit over dialed bodies.
- **Attire reskin rule:** each model's own wardrobe pieces are her personal
  piece library (they already fit her). Every piece exists as (1) the
  **original**, kept exactly as authored and selectable, and (2) **reskinned**
  team/second/third versions of the same fitted piece. Originals are never
  overwritten.
- **Feature rules already locked:** real-time in-engine cutscenes (GTA-style,
  interruptible by gameplay), never pre-rendered; match types 1v1 / 2v2 / 3v3
  / small-sided / full team plus street-game specials, single-player first;
  the battle highlight under a character is a thin glowing outline ring, not
  a solid disc; get the game working and playable first — models into the
  Godot game with in-engine proof — before expanding beyond 100%.

## 5. Factual Corrections on Record (2026-12-08)

These correct earlier entries that were wrong. The corrected facts below are
the current record.

- **Gerudo pack — body is patches only.** The D0 render (clothes hidden)
  shows disconnected patches: two upper arms, one abdomen/pelvis section, two
  feet, loose finger fragments. There is **no chest, no thighs, no calves, no
  forearms** in the skin mesh, and the pelvis section is smooth with no
  anatomy (single skin material, zero shape keys). The earlier inventory-based
  D0 entry claiming a "complete body, gens build owed" was made from the
  object list, not a render, and was **wrong** — there is no complete body to
  graft onto as extracted. Slated for replacement by an anatomy-complete
  version and deletion (Section 4).
- **Master Raven (old port) — head only.** With all outfit sets hidden, the
  file contains a floating head and hair and **no body mesh at all**; the skin
  lives inside the outfit meshes. Confirmed in the strongest form: there is
  nothing to attach anatomy to. Replaced by the Shinteo version; the old port
  is deleted (Section 4).
- **Lilith (Vana3D) — complete body, smooth pelvis.** Her body is complete
  and textured; the pelvis has no genital geometry or material slot, so
  anatomy is absent — but the version is **kept** per the boss's exception
  (Section 4). Her textures were recovered from the repo pieces archive
  during the render pass; the acquisition folder copy was incomplete.
- **Eirie Kimotahla ($6.00) is the sole authorized paid purchase.** Boss
  authorized Eirie (GrimmSpring, RenderHub, Genesis 8 Female) and released
  the buy 2026-12-08 10:40 ("Buy Eirie for $6"), paid via **Amazon Pay** (his
  choice, 2026-12-08 11:04; RenderHub checkout offered only Amazon Pay and
  PayPal, no card form). **No other spending is authorized.** In particular:
  the Caroline (bikdingle, $8) buy queued 2026-12-08 10:36 off a "get" tap
  was **cancelled at 10:37** on the boss's correction that he had not
  authorized spending on anything other than Eirie; Milagros ($5.10) was
  declined as not worth the money; Elmina ($4.80) was declined because she is
  paid; Larae ($12.49) was passed. Any future paid item needs his explicit
  money words for that item.
- **Spectrum filing corrections (visual-only re-filing, 2026-12-08 10:55).**
  Labels inherited from listing text were struck or corrected from picture
  evidence; the full table lives in the spectrum filing record. Headline
  cases: **Nanami** is slim petite, not heavy curvy/hourglass (the maker's
  listing words were filed instead of her picture); **Zhi's** face reads
  Korean with very good variance (the listing's "Chinese" label does not
  stand); Honoka slim petite; Pharah mid athletic; Rachel thick athletic;
  Tina Armstrong mid curvy; Mila slim athletic; Larae mid curvy; Zarya
  muscular with no fat visible; She-Hulk muscular. Portrait-only or otherwise
  unreadable pictures are filed **VISUAL UNVERIFIED** — no build label stands
  on a picture that cannot support it.

## 6. Export Pipeline Standard (2026-12-08, in-engine fix pass)

- **The UDIM-merge export step is REMOVED from the pipeline.** It dropped
  Shadowheart's Arms and Mouth-Cavity primitives (42,042 source faces →
  33,998 shipped); it was a Cycles-rendering preparation step, not a glTF
  step, and it must not be used on export copies.
- **Standard export path:** Diffeomorphic-informed Principled rewire (the
  maker's true diffuse/normal texture sets, scalar roughness ≈ 0.5–0.55, no
  SSS/translucency/droplet maps in any slot, eye-moisture/cornea as
  transparent blend, stray emissive zeroed) → official Blender 5.3.1 Khronos
  glTF exporter with embedded images → official Godot import.
- **Exports run on blends in their ORIGINAL folders.** Copied blends break
  relative texture paths and the exporter silently drops the images.
- **Hand-rolled GLB texture injection is superseded and does not count.**
- **Root cause on record:** DAZ 'Cycles Only' group shaders carry no
  Principled core, so the glTF exporter mis-wires them (wrong maps in the
  base-color slot, stray emissive carried, the rest dropped). Diffeomorphic
  `import_daz` v5.3.0 (official release) is installed as the reference
  standard.

---

## Sources

- The boss's rulings in chat, 2026-12-06 through 2026-12-08.
- Working decision log: `DECISIONS.md` (signings2 working copy) — the detailed
  per-decision record this document consolidates.
- Standing rules in `AGENTS.md` (2026-12-06): top-level tools only, do-and-fix,
  nothing held hostage, NO BLOCKERS.
- Per-model evidence: `model-inventory/`, the D0 checks, and the intake and
  hunt reports in the repo.
