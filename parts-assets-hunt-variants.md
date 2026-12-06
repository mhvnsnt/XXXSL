# XXXSL — Attire Variants + Swaps Mapped to the Three-System Attire

Date: Dec 6, 2026
Asked by Marquis, Dec 6, 2026: variants for the lack of attires where they wear
(a) nothing but sports gear, (b) nothing but accessories, (c) both sports gear +
accessories, (d) with uniform, (e) with casual clothes, (f) clothed options,
(g) uniform options, (h) swaps — accessories swaps, gear swaps, uniform swaps,
casual swaps. Plus belts, harnesses, garters, garter belts, leg straps, arm straps,
lingerie, BDSM/goth/wrestling parts, jewelry for all women.

> **CORRECTION — Attire defaults, Marquis Dec 6, 2026 (supersedes the
> previous default in this file): DEFAULT is bare bodies — with the ability
> to swap ANY parts in or off, interchangeable. Default bare bodies for all
> teams, EXCEPT Carolina Clothed's: their defaults are WITH clothes, and
> their secondaries are with bikinis, and we make bare bodies for Carolina
> later (not now). See §0A. Everything in §§1–2 below is now read as
> swap-in states FROM that default, not as separate fixed kits.**

Sources (do not invent slots — everything below is traced to these):
- `~/workspace/xxxsl/san-antonio-stars-kit/kit-set.md` (Stars kit, Dec 6, 2026)
- `~/workspace/xxxsl/teams-kit/teams-kit-index.md` (all 13 teams, Dec 6, 2026)
- `~/workspace/xxxsl/reference-images-20-outfit-audit.md` (20 refs, Dec 6, 2026)
- Repo docs as summarised in those files (not re-read live in this run — the
  raw-GitHub fetch returned 404 on `main` in the Stars kit job; re-check file
  paths before writing this into the repo): ATTIRE_SYSTEM.md, CLOTHING_AND_HAIR_LAYERS.md,
  WARDROBE_PROGRAM.md.
- Nothing written to GitHub. No .glb / .tscn exists yet for any of the 13 kits.

## 0. The three systems and the GTA slots — the ground rules

Three separate on/off systems (ATTIRE_SYSTEM.md, Dec 4):
1. **ATTIRE** — uniform / bikini / nude (the body + base layers + uniform/casual)
2. **ACCESSORIES** — jewellery, wristbands, belts, glasses, hair
3. **SPORTS GEAR** — helmet, pads, gloves, boots, guards
Full outfit = saved combination of the three.

GTA slots (CLOTHING_AND_HAIR_LAYERS.md): 0 head, 1 mask, 2 hair, 3 arms/torso,
4 legs, 5 hands/gloves, 6 feet, 7 necklace, 8 undershirt, 9 armour/vest/pads,
10 decals, 11 top/jacket. Props: hat/helmet, glasses, earrings, watch.

Stacks (from the audits):
- **Football (LFL/X League):** base body → bikini → pads + clear-visor helmet → printed kit.
  Pads sit OVER the bikini top, not over a jersey — 16/18 reference shots prove it.
  A full football jersey is an alternate / throwback, not the default.
- **Basketball (BBA):** base body → bikini base → sports-bra / boy-shorts kit, no pads/helmet.
- **Base body is the DEFAULT (D0)** — bare body, nothing swapped in yet (Marquis
  Dec 6, 2026). It is layer 0 underneath everything, and it is also the starting
  outfit: every girl starts bare, and ANY part from ANY system can be swapped in
  or off, interchangeably — gear, accessories, bikini, uniform, casual, clothed,
  it does not matter which system it comes from. There is no fixed kit a girl
  is locked into; (a)–(h) below are swap-in states from D0, not separate fixed
  kits. "Nothing but X" in variants (a)–(c) means: D0 + the named system(s) ON,
  everything else OFF — including the bikini, unless stated. That is exactly
  what the nude half of the 20 references shows: nude body + only helmet / pads /
  socks / cleats / wrist tape / eye black / garter (refs #9, #11, #13–#18).
  Hair (slot 2) and tattoos (slot 10, if the girl has them) are part of the
  body itself, so they stay ON in D0; everything else in §3 starts OFF in D0
  and is swapped in. Numbers / name decals start OFF in D0 (no surface to put
  them on until a piece is swapped in; numbers painted on skin are a swap-in,
  not part of D0).

### Slot-assignment honesty note
The repo docs assign a slot to: hair (2), shoulder pads / vest (9), necklace (7),
top/jacket (11), undershirt (8), decals (10), gloves (5), feet (6), legs (4),
arms/torso (3), head (0), mask (1), helmet (prop). Where the repo gives no slot
for a piece, this file says **"no repo slot — proposed"** and gives the closest
slot, so a builder can confirm it rather than treating a guess as canon.
Do not treat a "proposed" slot as a repo fact.

### Scope note — Marquis Dec 6, 2026 (overrides earlier audit note)
Belts, harnesses, garters, garter belts, leg straps, arm straps, all other types of
women's accessories and clothing and lingerie and BDSM and goth and wrestling-like
parts CAN be used for all women, and jewelry too. This OVERRIDES the earlier audit
note that said do NOT build belt/harness/jewellery for the game kit. The references
show 0/18 for belt/harness/jewellery — those pieces are XXXSL-only, not LFL copies.

### Team exception — Carolina Clothed's (CORRECTED Dec 6, 2026)
Carolina is the clothed team: stock GTA girls only, jersey-only.
**Carolina default = WITH clothes** (clothed jersey + shorts/pants + shoes,
numbers/badge decals on the jersey). **Carolina secondary = with bikinis**
(bikini top/bottoms swapped in, as a secondary outfit). **Carolina bare
bodies are made LATER — not now.** Do NOT build a bare-body default for
Carolina in this pass, and do NOT treat Carolina's (a)–(c) as bare-body looks:
for Carolina, (a) = clothed base + gear, (b) = clothed base + accessories,
(c) = clothed base + gear + accessories, and the bikini is a secondary
swap-in, not a never. The old line in this file that said "the bikini layer
never turns ON for Carolina" is WRONG and is replaced by this section.
The tables below are the league default (D0 = bare); Carolina overrides the
default row, not the bikini row.

### 0A. Defaults — Marquis Dec 6, 2026 (CORRECTION, read this first)

| Default | What it is | What is ON | What is OFF (swap in as needed) |
|---|---|---|---|
| **D0 — league default, all teams EXCEPT Carolina** | **Bare body** | Bare body (layer 0) + hair (slot 2) + tattoos (slot 10, if the girl has them) | EVERYTHING else: all sports gear, all accessories, bikini top/bottoms, jersey/crop/tank, shorts/pants, socks, cleats, gloves, pads, wrist tape, arm sleeves, eye black, mouthguard, chin strap, belts, harness, garters, straps, lingerie, BDSM/goth/wrestling parts, jewelry, numbers/name + badge decals |
| **D0-Carolina — Carolina Clothed's only** | **WITH clothes** | Clothed jersey (slot 11) + shorts/pants (slot 4) + shoes (slot 6) + hair (2) + tattoos (10, if present) + numbers/name + badge decals on the jersey (10) | All sports gear, all accessories, bikini (secondary, see below), casual (swap-in) |
| **Carolina secondary** | **With bikinis** | Bikini top (8) + bikini bottoms/boy-shorts (4), swapped in place of the clothed top/bottoms | Clothed jersey/pants (swapped out for the bikini); gear/accessories OFF unless swapped in |
| **Carolina bare bodies** | **LATER — not now** | — (do not build) | Do not build a bare-body default, bare-body (a)/(b)/(c), or bare-body swaps for Carolina in this pass. |

**Interchangeability rule (all teams):** from the default, ANY part can be
swapped in or off, in any combination, across all three systems — there is no
"gear goes with uniform only" or "accessories go with casual only" restriction.
A girl can be D0 + helmet only, D0 + belt only, D0 + bikini + harness + cleats,
D0 + full football uniform, D0 + casual + jewelry, D0 + clothed + gear — every
combination in §§1–2 is a valid swap-in from D0, and (h) is the swap table for
changing one piece at a time. The only restriction is Carolina's: her girls
start clothed, go to bikini as secondary, and bare comes later.

**What changed vs the previous version of this file:** the previous version
treated the football pads+bikini stack as "the default" and treated Carolina
as "NO bikini, never". Both are corrected here: the **attire default is bare
bodies** (the football stack is the default *football uniform*, not the attire
default — see the (g1) note below), and **Carolina's bikini is a secondary,
not a never**. No ON/OFF cell in §§1–2 changed — the cells already described
swap-in states from a bare base; what changed is which state is the starting
point (D0 = bare, not D0 = pads+bikini) and Carolina's row.

### 2D vs 3D — read HAVE correctly
- **HAVE-2D** = a design image exists in `teams-kit/` or `san-antonio-stars-kit/`
  (88 .webp / 74 -alpha.png league-wide, Dec 6, 2026). It is a texture reference, not a 3D asset.
- **HAVE-base** = a real free/open-source file exists that can be retextured / fitted
  (CC0 / CC BY / free GLB, links in §3). No files were downloaded in this job.
- **NEED-make** = no ready file; make from that source's base, or build on the
  Godot/Blender cloth base (Quaternius / Kenney CC0, Godot SoftBody3D + Jolt,
  Blender cloth bake — see Stars kit-set §3).
- **NEED-3D** = HAVE-2D but no .glb / .tscn yet. This is true of every kit piece
  league-wide: no 3D asset exists for any of the 13 kits yet.

---

## 1. Master matrix — which pieces are ON / OFF in each variant

Legend: **● ON** · **○ OFF** · **◐ ON only in the named sub-variant** · **⇄ SWAP — see §2(h)**.
Read every column as a **swap-in state from the default D0 (bare body)** — ● means
that piece is swapped IN for that variant, ○ means it stays OFF (still at D0).
"Base body" is ON in every variant (it is layer 0, never a piece to remove).
**Carolina:** read the same columns from D0-Carolina (clothed) instead of D0 (bare);
her bikini column entries are her secondary, and her bare-body state is LATER, not now.

| Part | Slot / layer | (a) Gear only | (b) Accessories only | (c) Gear + Accessories | (d) Uniform | (e) Casual | (f) Clothed | (g) Uniform options |
|---|---|---|---|---|---|---|---|---|
| Helmet / visor | Prop hat/helmet (+1 mask for visor*) | ● | ○ | ● | ● football / ○ basketball | ○ | ○ (◐ football-clothed) | ● football / ○ basketball |
| Shoulder pads | 9 armour/vest/pads | ● | ○ | ● | ● football / ○ basketball | ○ | ○ | ● football / ○ basketball |
| Jersey / crop top / tank | 11 top/jacket | ○ | ○ | ○ | ● (uniform top) | ○ | ● | ● — pick one, see (g) |
| Sports bra / bikini top | 8 undershirt (layer 2) | ○ | ○ | ○ | ● under pads (football) / ● as kit (basketball) | ○ | ○ (Carolina: bikini is her secondary, not her default) | ● football-under / ● basketball-kit |
| Bikini bottoms / boy-shorts | 4 legs (layer 2) | ○ | ○ | ○ | ● under kit (football) / ● as kit (basketball) | ○ | ○ (Carolina: bikini is her secondary, not her default) | ● |
| Shorts / pants | 4 legs | ○ | ○ | ○ | ● basketball shorts / ● football pants (alternate) | ● casual shorts/pants | ● | ● basketball shorts / ◐ football pants |
| Knee-high socks | 4 legs (tube on leg) — no repo slot, proposed 4 | ● | ○ | ● | ● | ◐ (casual socks) | ◐ | ● football / ● basketball |
| Cleats / boots | 6 feet | ● | ○ | ● | ● | ○ (casual shoes instead) | ◐ | ● |
| Gloves | 5 hands/gloves | ● | ○ | ● | ● football / ○ basketball | ○ | ○ | ● football / ○ basketball |
| Elbow pads | 3 arms/torso — no repo slot, proposed 3 | ● | ○ | ● | ● football / ○ basketball | ○ | ○ | ● football / ○ basketball |
| Knee pads | 4 legs — no repo slot, proposed 4 | ● | ○ | ● | ● football / ○ basketball | ○ | ○ | ● football / ○ basketball |
| Wrist tape | 3 arms/torso (wrist) — no repo slot, proposed 3 | ● | ● (tape counts as accessory here — see note) | ● | ● | ○ | ○ | ● |
| Arm sleeves | 3 arms/torso | ● | ○ | ● | ◐ (alternate) | ○ | ◐ long-sleeve clothed | ◐ |
| Eye black | 0 head / 10 decals (face texture) | ● | ○ | ● | ● football / ◐ basketball | ○ | ○ | ● football / ◐ basketball |
| Mouthguard | 1 mask — no repo slot, proposed 1 | ● | ○ | ● | ● football / ○ basketball | ○ | ○ | ● football / ○ basketball |
| Chin strap | Prop helmet (part of helmet) | ● | ○ | ● | ● with helmet / ○ without | ○ | ○ | ● with helmet |
| Belts | ACCESSORIES, no repo slot — proposed waist/4 | ○ | ● | ● | ◐ (uniform belt alternate) | ● | ● | ◐ |
| Harnesses | ACCESSORIES, 9 armour — proposed | ○ | ● | ● | ○ | ◐ | ◐ | ○ |
| Garters (incl. garter belt) | 4 legs (thigh) | ○ | ● | ● | ○ | ◐ | ◐ | ○ |
| Leg straps | 4 legs | ○ | ● | ● | ○ | ◐ | ◐ | ○ |
| Arm straps | 3 arms/torso | ○ | ● | ● | ○ | ◐ | ◐ | ○ |
| Lingerie (bralette / bottoms) | 8 undershirt / 4 legs | ○ | ● | ● | ○ | ◐ | ○ (Carolina: not in her default or secondary — her secondary is bikini) | ○ |
| BDSM / goth / wrestling parts | Per piece: 9 / 3 / 4 / 7 (see §3) | ○ | ● | ● | ○ | ◐ themed casual | ◐ themed clothed | ○ |
| Jewelry (necklace/choker, earrings, bracelet, watch) | 7 necklace; earrings/watch = props; bracelet 5 — proposed | ○ | ● | ● | ○ (◐ off-field only) | ● | ● | ○ |
| Hair | 2 hair | ● (under helmet / loose) | ● | ● | ● | ● | ● | ● |
| Tattoos | 10 decals (body texture) | ● (if on body) | ● (if on body) | ● | ● (if on body) | ● (if on body) | ● (if on body) | ● (if on body) |
| Numbers / name decals | 10 decals | ● on pads/bottoms | ○ | ● on pads/bottoms | ● | ○ | ● (clothed jersey) | ● |
| Team badge decals | 10 decals | ● on pads | ○ | ● on pads | ● | ○ | ● | ● |

\* Visor: clear transparent plane on the helmet (Stars kit-set). Bar face-mask is the
Riddell variant (refs #14/#15) — same helmet base, swap visor for bars; see (h) gear swaps.

**Wrist-tape note:** wrist tape is white tape on the wrist bone — it is listed in
ACCESSORIES (wristbands) in the repo system and in SPORTS GEAR use in the game.
It is ON in (b) as an accessory and ON in (a)/(c)/(d) as gear. It is the one piece
that belongs to both systems; do not double-count it as two pieces.

**Numbers note:** in (a) and (c) there is no jersey, so numbers live on the pads
and on the bikini bottoms / skin, exactly as the references show (pads 8/18 shots,
bottoms 6/18, painted on skin 4/18). Numbers are never OFF in a game variant —
only the surface they sit on changes.

---

## 2. Per-variant tables — exactly what is ON and what is OFF

### (a) Nothing but sports gear
Base body ON. Bikini OFF. Uniform OFF. Casual OFF. Accessories OFF.
This is the nude + gear look from the references (nude team photos, refs #9, #13–#18).

| ON | Slot / layer |
|---|---|
| Base body (nude layer) | Layer 0 |
| Helmet + clear visor (+ chin strap, mouthguard) | Prop hat/helmet; visor 1 mask (proposed); chin strap = helmet part; mouthguard 1 mask (proposed) |
| Shoulder pads | 9 armour/vest/pads |
| Knee-high socks | 4 legs (proposed) |
| Cleats / boots | 6 feet |
| Gloves | 5 hands/gloves |
| Elbow pads | 3 arms/torso (proposed) |
| Knee pads | 4 legs (proposed) |
| Wrist tape (+ finger tape) | 3 arms/torso (proposed) |
| Arm sleeves | 3 arms/torso |
| Eye black | 0 head / 10 decals |
| Hair | 2 hair |
| Tattoos (if the girl has them) | 10 decals |
| Numbers / name decals — on pads (and on skin, nude-layer only) | 10 decals |
| Team badge decal — on pads | 10 decals |

| OFF | Why |
|---|---|
| Sports bra / bikini top, bikini bottoms / boy-shorts | ATTIRE layer off — this is the "nothing but gear" definition |
| Jersey / crop top / tank, shorts / pants | No uniform, no casual |
| Belts, harnesses, garters, leg straps, arm straps, lingerie, BDSM/goth/wrestling parts, jewelry | ACCESSORIES system off — all of it |
| **Carolina:** D0-Carolina is clothed, bare comes LATER (not now) — Carolina (a) = clothed base + gear, not bare + gear; her bikini is a secondary swap-in, not part of (a) |

**HAVE vs NEED for (a):** HAVE-base: helmet, shoulder pads, gloves, elbow/knee pads,
cleats. NEED-make: knee-high socks (no source file — tube mesh + texture; most-visible
missing piece, 15/18 refs), wrist tape (texture + cylinder, no source file), arm sleeves
(tube mesh, Kenney base), eye black (face-texture decal), mouthguard (tiny mesh, no source),
chin strap (build with helmet), numbers/name + badge decals (0 produced league-wide).

### (b) Nothing but accessories
Base body ON (D0). Sports gear OFF. Uniform OFF. Casual OFF. Bikini OFF (league default;
Carolina: clothed base ON instead of bare — D0-Carolina, see §0A; bare for Carolina is LATER).

| ON | Slot / layer |
|---|---|
| Base body (nude layer) | Layer 0 |
| Belts (incl. pouch / buckle belts) | ACCESSORIES, no repo slot — proposed waist/4 |
| Harnesses (chest harness) | ACCESSORIES, 9 armour (proposed) |
| Garters + garter belt (thigh bands) | 4 legs |
| Leg straps | 4 legs |
| Arm straps | 3 arms/torso |
| Lingerie (lace bralette + bottoms) | 8 undershirt / 4 legs |
| BDSM / goth / wrestling parts (leather harness, studded choker, fishnet sleeves, fang/raven/crescent pendants) | Per piece: 9 / 3 / 4 / 7 |
| Jewelry (choker/necklace, earrings, bracelet, watch, pendants) | 7 necklace; earrings/watch = props |
| Wrist tape / wristbands | 3 arms/torso (proposed) |
| Hair (+ headband / hair ties where the team has one) | 2 hair; headband = hair/head slot |
| Tattoos (if the girl has them) | 10 decals |
| Eye black — OFF in strict (b); ON only if the look is a locker-room / photo look (refs #9/#11 show eye black + garter + wrist tape on nude bodies) | 0 head / 10 decals |

| OFF | Why |
|---|---|
| Helmet/visor, shoulder pads, gloves, elbow/knee pads, cleats, socks, arm sleeves (gear version), mouthguard, chin strap | SPORTS GEAR system off — all of it |
| Sports bra / bikini top, bikini bottoms, jersey/crop top/tank, shorts/pants | ATTIRE / uniform off |
| Numbers / name decals, team badge decals | No kit surface to put them on (no pads, no jersey, no bottoms with numbers) |

**HAVE vs NEED for (b):** HAVE-2D: expanded accessories sets exist for 10 of 13 teams
(Atlanta, Carolina, Cairo Sphinxes, Beach Queens, San Antonio Stars, Cutters, Portland
Goths, Salem Witches, Jersey Cheerleaders, Beverly Hills Bunnies). NOT generated for
3 teams — HellHounds, Sleepy Hollow Mythics, Florida Fighters (image tool blocked them;
see teams-kit-index §Open items 2). NEED-3D for ALL accessory pieces: no ready model
found for belt / harness / garter / leg strap / arm strap / lingerie / jewelry as 3D
assets — all are simple meshes to build (belt = belt mesh + buckle; garter = ruffle +
ribbon torus on the thigh; choker = torus on the neck; harness = strap meshes on torso).
References show 0/18 for belt/harness/jewellery — no LFL source to copy; these are
XXXSL-only pieces, built from the expanded-accessories 2D flat lays.

### (c) Both sports gear + accessories
Base body ON. Bikini OFF (league default). Uniform OFF. Casual OFF.
This is (a) + (b) combined — the fullest "no uniform" look.

| ON | Slot / layer |
|---|---|
| Everything ON in (a) | See (a) table |
| Everything ON in (b) | See (b) table |
| Garter / thigh bands + knee-high socks together (refs #9/#11: garter + wrist tape on nude bodies; socks + garter are not mutually exclusive) | 4 legs |
| Jewelry under gear where it fits (choker/necklace under pads; earrings with helmet — check clip: earrings + helmet strap can clash, fit-check per girl) | 7 necklace; earrings = prop |

| OFF | Why |
|---|---|
| Sports bra / bikini top, bikini bottoms / boy-shorts | ATTIRE layer off |
| Jersey / crop top / tank, shorts / pants | No uniform, no casual |
| Numbers / name decals — ON on pads (gear surface); team badge — ON on pads | 10 decals |

**HAVE vs NEED for (c):** HAVE = (a) HAVE + (b) HAVE-2D. NEED = (a) NEED + (b) NEED-3D.
New NEED created by combining: fit-checks — harness straps under shoulder pads,
leg straps under knee pads, choker under helmet chin strap, jewelry + gloves (bracelet
under glove cuff). No combined (c) 2D image exists for any team; the (a) gear set and
(b) accessories set are separate flat lays and have never been laid out together.

### (d) With uniform
Base body ON → bikini ON (football: under pads; basketball: as the kit) → gear ON
(football) / OFF (basketball) → uniform ON. Accessories OFF except wrist tape.
Split into the two sports because the stacks differ.

#### (d1) Football uniform (default *football* stack — not the attire default; the attire default is D0 bare, §0A)
| ON | Slot / layer |
|---|---|
| Base body | Layer 0 |
| Sports bra / bikini top (tie-front / sports-bra style, team colour) | 8 undershirt (layer 2) |
| Bikini bottoms / boy-shorts (number on back/hip) | 4 legs (layer 2) |
| Shoulder pads OVER the bikini top | 9 armour/vest/pads |
| Helmet + clear visor + chin strap + mouthguard | Prop hat/helmet |
| Knee-high socks, cleats, gloves, elbow pads, knee pads, wrist tape, arm sleeves (alternate) | 4 / 6 / 5 / 3 / 4 / 3 / 3 |
| Eye black | 0 head / 10 decals |
| Football-cut jersey — ONLY as the alternate over the pads (not the default; refs show 1 tank in 18 shots, no full jersey) | 11 top/jacket |
| Hair, tattoos | 2 hair; 10 decals |
| Numbers / name decals — on pads + on bottoms + on jersey (when worn) | 10 decals |
| Team badge decal — on pads (+ on jersey when worn) | 10 decals |
| OFF: belts, harnesses, garters, leg/arm straps, lingerie, BDSM/goth/wrestling parts, jewelry (game kit stays clean; those are (b)/(c) pieces, not game pieces) | ACCESSORIES off |

#### (d2) Basketball uniform
| ON | Slot / layer |
|---|---|
| Base body | Layer 0 |
| Sports bra / boy-shorts kit (sleeveless jersey + shorts) | 8 undershirt (bra) / 11 top/jacket (jersey) / 4 legs (shorts) |
| Knee-high socks, cleats/boots (basketball shoes in the kit images) | 4 (proposed) / 6 feet |
| Wrist tape / wristbands | 3 arms/torso (proposed) |
| Hair, tattoos | 2 hair; 10 decals |
| Numbers / name decals — on jersey + shorts | 10 decals |
| Team badge decal — on jersey | 10 decals |
| OFF: helmet, shoulder pads, gloves, elbow/knee pads, mouthguard, chin strap, eye black (◐ optional), all ACCESSORIES (belts/harness/garter/lingerie/jewelry) | Gear off (basketball = no pads/helmet) |

**HAVE vs NEED for (d):** HAVE-2D: full jersey + crop top + basketball images for all
13 teams; football-cut 2D for Stars only. HAVE-base: helmet, pads, sports bra, gloves,
elbow/knee pads, cleats. NEED-3D: football-cut jersey + pants 0/72 league-wide; no .glb /
.tscn for any uniform; numbers/name decals 0 produced; socks NEED-make; wrist tape
NEED-make; arm sleeves NEED-make; eye black NEED (face decal). Wardrobe Batch 1 only:
Alphas + HellHounds basketball home + bikini bases produced; basketball jersey home
12/12 texture-only (claimed, not file-seen).

### (e) With casual clothes
Base body ON. Casual clothes ON instead of uniform. Gear OFF. Accessories ON (optional
— casual is the variant where jewelry/belts are most natural). Bikini OFF (casual
replaces it as the outer layer; bikini may stay as the under-layer — see note).

| ON | Slot / layer |
|---|---|
| Base body | Layer 0 |
| Casual top — T-shirt (refs #17: red/white T-shirts as a top layer), tank top, long-sleeve sports-bra top (ref #5: red "ATL" long-sleeve), crop tee | 11 top/jacket |
| Casual bottoms — shorts, pants (no full-length pants in the refs — pants are a XXXSL-only piece; build from Quaternius CC0 base) | 4 legs |
| Casual shoes (not cleats) | 6 feet |
| Belts, jewelry, hair, tattoos | ACCESSORIES; 7 necklace; earrings/watch props; 2 hair; 10 decals |
| ◐ Harnesses / garters / leg straps / arm straps / lingerie / BDSM-goth-wrestling parts — ON only in themed casual (e.g. Goths fishnet + choker casual, Cutters leather casual) | Per piece |
| ◐ Knee-high socks / ankle socks (ref #11: white ankle socks, locker-room only) | 4 legs (proposed) |

| OFF | Why |
|---|---|
| Uniform (jersey / football-cut / basketball kit) | Casual replaces uniform |
| Helmet, shoulder pads, gloves, elbow/knee pads, cleats, mouthguard, chin strap, eye black, arm sleeves (gear version), wrist tape (gear version) | SPORTS GEAR off |
| Sports bra / bikini top + bikini bottoms as the visible layer — OFF as outerwear; ◐ ON as the under-layer beneath a casual top (the stack allows bikini under casual, like bikini under uniform) | Layer 2, covered |

**HAVE vs NEED for (e):** HAVE-2D: T-shirt / tank references only in the audit text
(refs #5, #17) — no casual-clothes kit images exist for any of the 13 teams.
HAVE-base: Quaternius Modular Outfits CC0 (12 outfits, 62 parts) + Kenney CC0
character assets — the casual base to build on. NEED-make: per-team casual sets
(13 teams × top + bottom + shoes, in team colourways); no casual 2D images yet;
no 3D assets yet.

### (f) Clothed options
"Clothed" = fully covered, no bikini layer visible, no nude layer visible.
This is the Carolina Clothed's DEFAULT (D0-Carolina, §0A), offered as a
swap-in option for the other 12 teams (from D0 bare, swap the clothed pieces in).
Sub-variants (pick one per outfit — they are alternatives, not layers):

| Sub-variant | ON | Slot / layer | OFF |
|---|---|---|---|
| (f1) Long-sleeve jersey | Long-sleeve jersey, shorts/pants, socks, shoes | 11 top/jacket / 4 legs / 6 feet | Bikini top/bottoms, crop top, tank, gear (except ◐ wrist tape) |
| (f2) Tank / sleeveless jersey | Tank top ("SAN ANTONIO" / "ATLANTA" across the back, ref #5 model), shorts/pants | 11 top/jacket / 4 legs | Bikini, crop top, long sleeves, gear |
| (f3) Warm-up jacket + pants | Zip warm-up jacket, warm-up pants, shoes | 11 top/jacket / 4 legs / 6 feet | Bikini, jersey, crop top, gear |
| (f4) Full pants kit | Football-cut jersey + full-length pants (no pants in the refs — XXXSL-only), socks, cleats | 11 / 4 / 6 | Bikini bottoms visible, shorts |
| (f5) Themed clothed | Team-themed clothed top + bottoms (e.g. Salem witch clothed, Goths clothed, Cairo clothed) + themed accessories (choker, harness over clothes) | 11 / 4 + ACCESSORIES | Bikini, nude layer visible |

**Common to all (f):** hair ON (2), tattoos ON if present (10), numbers/name + badge
decals ON on the jersey (10), jewelry/belts ◐ ON (accessories allowed over clothes),
gear OFF except where a clothed football variant adds pads + helmet over the jersey
— that is (f) + (d1) combined, flag it as a combined variant, not plain (f).
**HAVE vs NEED for (f):** HAVE-2D: Carolina full jersey + long-sleeve alternate +
magnolia variant (5 webp + 5 alpha); Stars warm-up jacket NOT made (5th variant owed);
tank 2D for Stars only. HAVE-base: Quaternius CC0 jacket/top bases. NEED-make: (f3)
warm-up jacket for all 13 teams (Stars first, then the rest); (f4) full pants for all
13 (0/72 football pants); (f1) long-sleeve jerseys for 12 teams (Carolina only has one).

### (g) Uniform options
Uniform = the game kit, per sport / per cut. Sub-variants (pick one per outfit):

| Sub-variant | ON | Slot / layer | OFF |
|---|---|---|---|
| (g1) Football — pads + bikini (default *football uniform*; the attire default is D0 bare, §0A) | Bikini top/bottoms, pads, helmet/visor, socks, cleats, gloves, elbow/knee pads, wrist tape, eye black | 8 / 4 / 9 / prop / 4 / 6 / 5 / 3 / 4 / 3 / 0+10 | Jersey (unless g3), casual, accessories |
| (g2) Basketball — sports-bra / boy-shorts | Sports-bra kit, sleeveless jersey, shorts, socks, shoes, wrist tape | 8 / 11 / 4 / 4 / 6 / 3 | Helmet, pads, gloves, elbow/knee pads, accessories |
| (g3) Crop-top uniform | Crop top + shorts (Stars crop-top image; all 13 teams have a crop-top image), socks, shoes | 11 / 4 / 4 / 6 | Helmet/pads (◐ optional for football-crop), bikini visible under crop (◐) |
| (g4) Tank uniform | Sleeveless tank ("ATLANTA" model, ref #5) + bikini bottoms/shorts, socks, cleats | 11 / 4 / 4 / 6 | Long sleeves, jacket, accessories |
| (g5) Football-cut jersey (ALTERNATE) | Football-cut jersey over pads + pants, helmet, socks, cleats | 11 / 9 / 4 / prop / 4 / 6 | Bikini visible (covered by jersey), crop top |
| (g6) Warm-up / jacket uniform | Zip warm-up jacket + warm-up pants over the kit (Stars 5th variant, NOT made) | 11 / 4 | Game gear under the jacket (◐ pads off under a jacket) |
| (g7) Themed uniform | Team-themed jersey variant (e.g. Florida gi variant, Beach Queens tropical night, HellHounds demon hellfire, Mythics headless horseman) | 11 / 4 | Non-themed uniform pieces |

**HAVE vs NEED for (g):** HAVE-2D: (g1) accessories sets all 13 teams; (g2) basketball
images all 13; (g3) crop-top images all 13; (g4) tank 2D Stars only; (g5) football-cut
2D Stars only; (g6) NOT made for any team; (g7) themed variants for most teams
(Atlanta eclipse, HellHounds hellfire, Mythics horseman, Carolina magnolia, Cairo
pyramid, Beach Queens tropical night, Florida gi, Cutters vampire, Portland raven,
Salem witch, Jersey pink devil, Bunnies glam). NEED-3D: every (g) sub-variant — no
.glb / .tscn for any of them; decals 0 produced; socks/wrist-tape/arm-sleeve NEED-make.

### (h) Swaps
A swap changes ONE piece (one slot / one layer) and keeps the rest of the outfit.
Swaps are per-system — an accessory swap never changes gear, a gear swap never
changes the uniform, and so on, unless the swap is explicitly listed as a combined swap.

#### (h1) Accessories swaps (ACCESSORIES system only — slot stays the same, piece changes)
| Swap | From → To | Slot | HAVE vs NEED |
|---|---|---|---|
| Belt swap | Team belt (wolf / star / fang / raven buckle) → plain belt / pouch belt / chain belt | Waist, no repo slot (proposed 4) | HAVE-2D most teams; NEED-3D all |
| Harness swap | Chest harness → crossed harness → leather harness → chain harness | 9 armour (proposed) | HAVE-2D most teams; NEED-3D all |
| Garter swap | Garter belt → thigh garter bands → lace garters | 4 legs | HAVE-2D most teams; NEED-3D all; refs 5/18 |
| Leg-strap swap | Leg straps → thigh-high stocking straps → garter + strap combo | 4 legs | HAVE-2D most teams; NEED-3D all |
| Arm-strap swap | Arm straps → fishnet arm sleeves → lace arm bands | 3 arms/torso | HAVE-2D most teams; NEED-3D all |
| Lingerie swap | Lace bralette → sports-bra lingerie → tie-side bottoms | 8 / 4 | HAVE-2D most teams; NEED-3D all |
| Jewelry swap | Choker → necklace + pendant → earrings + bracelet → watch | 7 necklace; earrings/watch props | HAVE-2D most teams; NEED-3D all |
| BDSM/goth/wrestling swap | Studded choker → leather harness → fishnet sleeves → fang/raven/crescent pendant set | Per piece | HAVE-2D goth teams (Cutters, Portland, Salem); NEED-3D all |
| Wrist swap | Wrist tape → wristbands → bracelet | 3 (proposed) | NEED-make (tape); HAVE-2D wristbands most teams |
| **Blocked for 3 teams:** HellHounds, Mythics, Florida have NO expanded-accessories 2D at all — their (h1) swaps are NEED-2D first, then NEED-3D | — | — | NEED-2D: HellHounds, Mythics, Florida |

#### (h2) Gear swaps (SPORTS GEAR system only)
| Swap | From → To | Slot | HAVE vs NEED |
|---|---|---|---|
| Helmet swap | Clear visor → bar face mask (Riddell, refs #14/#15) | Prop hat/helmet | HAVE-base (Saidrax); NEED-make bar-mask variant |
| Helmet colour swap | White shell → team-colour shell (same base, retexture) | Prop hat/helmet | HAVE-base; NEED retexture per team (13 textures) |
| Pad swap | Shoulder pads → pads + number decal / pads + badge decal | 9 armour/vest/pads | HAVE-base (Daniel Louis / 3DAssets); NEED decals |
| Glove swap | Receiver gloves → fingerless gloves → team-colour gloves | 5 hands/gloves | HAVE-base (3DAssets / Sketchfab buh) |
| Pad swap (limbs) | Elbow pads ↔ knee pads (same set, different limb) | 3 / 4 | HAVE-base (3DAssets pad set) |
| Sock swap | Black knee-high → team-colour knee-high → ankle socks (locker-room only) | 4 (proposed) | NEED-make (no source file) |
| Cleat swap | Cleats → boots → team-colour cleats (pink cleats refs #4/#5) | 6 feet | HAVE-base (3DAssets / Mint CC0) |
| Arm-sleeve swap | Plain sleeve → team-name sleeve ("SAN ANTONIO" / "ATLANTA" down it, ref #8) | 3 arms/torso | NEED-make (tube mesh; Kenney base) |
| Mouthguard swap | Red mouthguard (ref #12) → green mouthguard (ref #18) → none | 1 mask (proposed) | NEED-make (tiny mesh) |
| Knee-brace swap | Knee pad → hinged knee brace (ref #5, 1 shot) | 4 legs (proposed) | NEED-make (pad set + hinge strap); low priority |

#### (h3) Uniform swaps (ATTIRE system only)
| Swap | From → To | Slot | HAVE vs NEED |
|---|---|---|---|
| Football ↔ basketball | (g1) pads + bikini ↔ (g2) sports-bra kit | 8/9/11/prop ↔ 8/11 | HAVE-2D both; NEED-3D both |
| Jersey ↔ crop top | Full jersey ↔ crop top (+ shorts) | 11 top/jacket | HAVE-2D both, all 13 teams |
| Jersey ↔ tank | Full jersey ↔ sleeveless tank | 11 top/jacket | HAVE-2D jersey all 13; tank 2D Stars only — NEED-2D tank for 12 teams |
| Football-cut ↔ pads-only | (g5) jersey over pads ↔ (g1) pads + bikini, no jersey | 11 on/off | HAVE-2D Stars only for (g5); NEED-2D (g5) for 12 teams |
| Home ↔ themed | Home jersey ↔ themed variant (tropical night / hellfire / horseman / gi / vampire / raven / witch / pink devil / glam) | 11 top/jacket | HAVE-2D most teams |
| Shorts ↔ pants | Basketball shorts ↔ football pants | 4 legs | HAVE-2D shorts; NEED-3D pants (0/72) |
| Bikini top ↔ sports bra | Tie-front bikini top ↔ sports-bra top | 8 undershirt | HAVE-base (Virtual Pandora); NEED tie-front variant mesh |
| Bikini bottoms ↔ boy-shorts | Tie-side bottoms ↔ boy-shorts | 4 legs | HAVE (Batch 1 bases); NEED side-tie variant |

#### (h4) Casual swaps (ATTIRE system only — casual layer)
| Swap | From → To | Slot | HAVE vs NEED |
|---|---|---|---|
| Top swap | T-shirt ↔ tank ↔ long-sleeve sports-bra top ↔ crop tee | 11 top/jacket | HAVE-base (Quaternius/Kenney CC0); NEED-2D + NEED-3D per team |
| Bottom swap | Shorts ↔ pants ↔ skirt (no skirt in refs — XXXSL-only, flag before building) | 4 legs | HAVE-base (Quaternius CC0); NEED per team |
| Shoe swap | Casual shoes ↔ boots ↔ sandals (no sandals in refs — flag) | 6 feet | NEED per team |
| Casual ↔ clothed | Casual top/bottoms ↔ (f) clothed jersey/long-sleeve/warm-up | 11 / 4 | HAVE-2D Carolina (f); NEED-2D casual for all 13 |
| Themed casual swap | Plain casual ↔ goth / witch / beach / glam themed casual (same team theme, casual cut) | 11 / 4 + ACCESSORIES | NEED-2D + NEED-3D all |

**Swap rule:** a swap never turns another system ON or OFF. Example: swapping a belt
does not add a helmet; swapping football ↔ basketball turns the helmet/pads OFF
because those are part of the uniform sub-variant being swapped out, not because
the swap touched the gear system — the gear change is inside the (g1)↔(g2) swap itself.

---

## 3. Per-part HAVE vs NEED table (all 29 parts — league-wide, all 13 teams)

Status key: **HAVE-base** = free/open-source file exists to retexture/fit.
**HAVE-2D** = design image exists, no 3D asset. **HAVE-system** = the slot/system
exists, the piece does not. **NEED-make** = no ready file; build it. **NEED-3D** =
HAVE-2D/HAVE-base but no .glb / .tscn yet. **NEED-2D** = no design image yet either.
Sources are the links in the Stars kit-set and the 20-image audit; no files were
downloaded in this job; no proprietary Steam / commercial-game assets.

| # | Part | Slot / layer | Status (league-wide) | Source / how to make it | Notes |
|---|---|---|---|---|---|
| 1 | Helmet / visor | Prop hat/helmet; visor = clear plane (1 mask proposed) | **HAVE-base** + HAVE-2D all 13; NEED-3D | Sketchfab CC BY Football Helmet by Saidrax, 34.9k tris; Ergin ERYILDIR CC BY helmet; vinish.dev CC BY 4.0 GLB helmet; 3DAssets.dev Stadium Kit helmet | Retexture per team (13 colourways). Visor = transparent plane, no separate source. Bar-mask variant = same base, swap visor for bars. Refs 15/18. |
| 2 | Shoulder pads | 9 armour/vest/pads | **HAVE-base** + HAVE-2D all 13; NEED-3D; 0 produced as 3D in repo | Sketchfab Football Shoulder Pads by Daniel Louis (Riddell Phenom SK base); 3DAssets.dev Stadium Kit pad assembly (free GLB) | Pads sit OVER the bikini top, not over a jersey. Refs 16/18. |
| 3 | Jersey / crop top / tank | 11 top/jacket | **HAVE-2D** all 13 (full jersey + crop top); tank HAVE-2D Stars only; **NEED-3D** all; football-cut jersey + pants 0/72 | Quaternius Modular Outfits CC0 (12 outfits, 62 parts); Kenney CC0 character assets; tank = sleeveless top base | Full football jersey is an ALTERNATE, not the default *football uniform* (refs: 1 tank in 18 shots). The attire default is D0 bare (§0A). Crop top = Sports Bra base + longer hem, Godot SoftBody3D on hem. |
| 4 | Sports bra / bikini top | 8 undershirt (layer 2) | **HAVE-base** + HAVE-2D; bikini bases Batch 1 HAVE | Sketchfab CC BY Sport Bra by Virtual Pandora (CLO3D, 10.4k tris); Female Gym Outfit by kane_sk06 CC BY | Tie-front variant = same base + tie mesh. Refs 16/18. |
| 5 | Bikini bottoms / boy-shorts | 4 legs (layer 2) | **HAVE** (Batch 1 bikini bases) + HAVE-2D | Quaternius Modular Outfits CC0 shorts bases | Boy-shorts = same bottom mesh, longer leg; side-tie = tie meshes at hips. Number on back/hip (refs 6/18). |
| 6 | Shorts / pants | 4 legs | Shorts **HAVE-2D** all 13; pants **NEED-3D** (football pants 0/72); no full pants in refs | Quaternius Modular Outfits CC0; Kenney CC0 | Basketball shorts = HAVE-2D; football pants = one master mesh, recolour per team. |
| 7 | Knee-high socks | 4 legs (proposed) — no repo slot | **NEED-make** (no source file; never specced before this audit) + HAVE-2D all 13 | Tube mesh + texture on the leg, team colours (Stars: white + teal/pink star band, not black) | Most-visible missing piece — refs 15/18. One mesh, 13 textures. Ankle-sock variant = same mesh, shorter (locker-room only). |
| 8 | Cleats / boots | 6 feet | **HAVE-base** + HAVE-2D all 13; NEED-3D | 3DAssets.dev Stadium Kit cleats (free GLB); Mint Soccer Cleats CC0 (static, check fit) | Retexture per team. Pink cleats refs #4/#5 prove coloured cleats are in-style. Refs 13/18. |
| 9 | Gloves | 5 hands/gloves | **HAVE-base** (UPDATED in 20-image audit — kit-set said NEED) + HAVE-2D all 13; NEED-3D | 3DAssets.dev Stadium Kit receiver gloves (144 tris, free GLB); Sketchfab CC BY "Gloves" by buh, 21.1k tris | Green gloves ref #18 = best fingerless/receiver reference. Refs 9/18. |
| 10 | Elbow / knee pads | Elbow 3 arms/torso; knee 4 legs (both proposed) | **HAVE-base** (UPDATED in 20-image audit — kit-set said NEED) + HAVE-2D all 13; NEED-3D | 3DAssets.dev Knee and Elbow Pad Set (544 tris, free GLB, hard-shell knee + smaller elbow pad, straps modelled); Sketchfab CC BY "Claude Knee and Elbow Pad" by foxyjiji | Retexture black → team colours; Stars: white pad, hot-pink trim (ref #4). Elbow refs 11/18; knee refs 13/18. Knee brace = same set + hinge strap (ref #5, low priority). |
| 11 | Wrist tape | 3 arms/torso (proposed) — wrist bone | **NEED-make** (no source file; not named in repo) + HAVE-2D (wrist tape/wristbands in accessories sets) | Texture band + short cylinder mesh on wrist bone; finger tape = small bands on finger bones | Cheapest, highest-visibility fix — refs 12/18, white tape both wrists. Finger tape refs 3/18. |
| 12 | Arm sleeves | 3 arms/torso | **NEED-make** (no source file) + HAVE-2D (Stars, Florida, others) | Tube mesh on the arm; Kenney CC0 sleeve base; team name down it in the team font (model: "ATLANTA" sleeve, ref #8) | Refs 3/18. Stars version = white/teal sleeve, "SAN ANTONIO" in Stars wordmark script (NOT Sansita Swashed). |
| 13 | Eye black | 0 head / 10 decals (face texture) | **NEED-make** (face-texture decal, no model) + HAVE-2D some teams | Black stripes under the eyes as a face texture; pink-lipstick variant = second face texture (refs #4/#8) | Refs 9/18. No mesh needed. |
| 14 | Mouthguard | 1 mask (proposed) — no repo slot | **NEED-make** (tiny mesh, no source file) | Small coloured gum-shield mesh on the jaw; red (ref #12) / green (ref #18) | Refs 2/18. Very low priority, barely visible. Rides with the helmet. |
| 15 | Chin strap | Prop helmet (part of helmet) | **NEED-make as a separate piece; HAVE as part of helmet** | Strap mesh under the chin, team colour; build with the helmet retexture, not as a separate piece | Refs 6/18. Blue/red/white in refs. |
| 16 | Belts | ACCESSORIES, no repo slot (proposed waist/4) | **HAVE-2D** 10/13 teams; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all (no ready model) | Simple belt mesh + buckle (wolf / star / fang / raven / crown / hibiscus buckles per team, from the expanded-accessories flat lays) | Refs 0/18 — XXXSL-only, no LFL source. Stars kit-set listed belt as NEED. |
| 17 | Harnesses | ACCESSORIES, 9 armour (proposed) | **HAVE-2D** 10/13; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all | Strap meshes on the torso (chest / crossed / leather / chain variants per team) | Refs 0/18 — XXXSL-only. Marquis Dec 6 scope: allowed for all women. |
| 18 | Garters (incl. garter belt) | 4 legs (thigh) | **HAVE-2D** 10/13; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all (no source file) | Ruffle + ribbon band mesh on the thigh (white ruffle + team-colour ribbon/bow, refs #9/#11); garter belt = waist band + suspender straps | Refs 5/18, nude shots only. Nude-layer accessory; do not put it on the game kit. |
| 19 | Leg straps | 4 legs | **HAVE-2D** 10/13; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all | Strap meshes on the thigh/calf (per-team: emerald for Stars, black for Cutters, etc.) | Thin straps fade/ghost in alphas — keep the .webp originals as the reference. |
| 20 | Arm straps | 3 arms/torso | **HAVE-2D** 10/13; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all | Strap meshes on the upper arm / forearm | Same alpha caveat as leg straps. |
| 21 | Lingerie | 8 undershirt (bralette) / 4 legs (bottoms) | **HAVE-2D** 10/13; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all | Lace bralette + bottoms from the expanded-accessories flat lays; build on the Sports Bra base (Virtual Pandora CC BY) + lace texture | Refs 0/18 as lingerie — XXXSL-only. Marquis Dec 6 scope: allowed for all women. |
| 22 | BDSM / goth / wrestling parts | Per piece: harness 9, sleeves/straps 3/4, choker 7, fishnet 3/4 (all proposed) | **HAVE-2D** goth teams (Cutters leather + studded fang choker, Portland fishnet + raven choker, Salem lace + crescent choker, Jersey devil, Bunnies chain harness); **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all | Leather / studded / fishnet / chain pieces from the expanded-accessories flat lays; no ready 3D source — build as strap/mesh variants of harness/garter/jewelry | Marquis Dec 6 scope explicitly includes BDSM/goth/wrestling parts for all women. No LFL reference — XXXSL-only. |
| 23 | Jewelry | 7 necklace; earrings/watch = props; bracelet 5 (proposed) | **HAVE-2D** 10/13; **NEED-2D** HellHounds, Mythics, Florida; **NEED-3D** all (no ready model) | Choker/necklace = torus mesh on the neck; earrings = small prop meshes; bracelet = band mesh; pendants per team (sphinx, star, fang, raven, crescent, devil, crown, hibiscus, wolf) | Refs 0/18 — XXXSL-only. ACCESSORIES system lists jewellery, no piece produced. Choker also appears as a nude-layer accessory (ref #11). |
| 24 | Hair | 2 hair | **HAVE-system** + HAVE-base | Hair system exists (slot 2); Quaternius Universal Base Characters CC0 — 20 hairstyles; headband = band mesh on the head (teal + yellow star for Stars) | Long loose hair under the helmet is the norm (refs 14/18). NEED: physics check — Wiggle 2 / Jiggle Physics so hair does not clip the pads (Wiggle 2 `bake()` has a Blender 4.0 fault — fix first). |
| 25 | Tattoos | 10 decals (body texture) | **NEED-make** (proposal only in earlier research; no named piece) | Texture decal on the body (back/shoulder, refs #5/#9/#16) | Refs 3/18. Low priority. No mesh. |
| 26 | Numbers / name decals | 10 decals | **NEED-make** — 0 produced league-wide | Decal on the pad texture, bottom texture, and jersey texture: name + number per girl, per team font (Stars: tall ornate embroidered swash script from the S.T.A.R.S. wordmark — do NOT use Sansita Swashed; Florida: Playball) | Refs: numbers on pads 8/18, on bottoms 6/18, painted on skin 4/18. Jerseys still carry placeholder "LEONARD 2". This is how players are told apart. |
| 27 | Team badge decals | 10 decals | **NEED-make** — no league-badge piece; logos HAVE-2D as images, not as slot-10 decals | Star / wolf / sphinx / hibiscus / raven / crescent badge decal on the pad texture (LFL shield equivalent, refs 6/18) + on the jersey | Logo sets exist for Stars, Beach Queens, Bunnies, Cairo Sphinxes, Florida (see `logos-generated/`); the decal pass turns them into slot-10 pieces. |

**Parts 28–29 (counted in the brief as separate rows — folded into the table above
rather than invented as new pieces):** garter belts are row 18 (with garters);
wristbands are row 11 (with wrist tape — same wrist, tape vs band swap, see (h1)).
No other part types are added — the brief's list is exactly rows 1–27 above,
with garter belts and wristbands as the two named sub-types inside rows 18 and 11.

### HAVE vs NEED — totals (league-wide, all 13 teams)
- **HAVE-base (free 3D file to retexture/fit):** helmet/visor, shoulder pads, sports bra /
  bikini top, bikini bottoms/boy-shorts, cleats/boots, gloves, elbow/knee pads — **7 parts**.
- **HAVE-2D only (design image, no 3D asset):** jersey/crop top/tank, shorts, belts,
  harnesses, garters, leg straps, arm straps, lingerie, BDSM/goth/wrestling parts,
  jewelry — **10 parts** (plus numbers/badges as 2D text on jerseys, not as decals).
- **NEED-make (no ready file; build it):** knee-high socks, wrist tape, arm sleeves,
  eye black, mouthguard, chin strap (with helmet), tattoos, numbers/name decals,
  team badge decals — **9 parts**.
- **NEED-3D (no .glb / .tscn yet):** every part above — **all 27 rows**. No 3D asset
  exists for any of the 13 kits yet. Prove on ONE girl first (Jill Valentine, Stars),
  then Match 1 cast, then per-team — do not put all ~200 girls in at once.
- **NEED-2D (no design image yet either):** expanded accessories for HellHounds,
  Sleepy Hollow Mythics, Florida Fighters (belts/harness/garter/lingerie/jewelry rows);
  tank top for 12 teams (Stars only); football-cut jersey for 12 teams (Stars only);
  warm-up jacket for all 13 teams; casual clothes for all 13 teams.
- **HAVE-system (slot exists, piece does not):** hair (slot 2) — the system is there,
  the per-team styles are a fit/physics job, not a new slot.

---

## 4. Build order (from the audits, unchanged — variants do not change the order)

1. **Knee-high socks** — tube mesh + texture, one mesh, 13 textures. Most-visible missing piece.
2. **Wrist tape + finger tape** — texture band + cylinder meshes. Cheapest, highest-visibility fix.
3. **Numbers / name decals + team badge decals** — decal pass on pads, bottoms, jerseys (slot 10).
4. **Gloves + elbow/knee pads** — pull 3DAssets.dev Stadium Kit / pad set, retexture per team.
5. **Helmet + shoulder pads retexture** — Saidrax helmet + Daniel Louis pads, per team.
6. **Arm sleeves** — tube mesh, team name down it in the team font.
7. **Eye black** — face-texture decal.
8. **Tank-top variant** — Quaternius/Kenney sleeveless base, team name across the back.
9. **Warm-up jacket (f3 / g6)** — Quaternius jacket base, per team. Stars first (5th variant owed).
10. **Accessories 3D pass (b)/(c)/(h1)** — belt, harness, garter, leg/arm straps, lingerie,
    jewelry, BDSM/goth/wrestling parts: build as simple meshes from the expanded-accessories
    2D flat lays, starting with the 10 teams that have them; generate the missing 2D for
    HellHounds, Mythics, Florida first.
11. **Casual clothes (e)/(h4)** — Quaternius/Kenney CC0 bases, per-team colourways, 2D first.
12. **Clothed options (f)** — long-sleeve + full-pants masters, recolour per team (Carolina first — it already has the 2D, and clothed is her default, §0A).
13. Mouthguard, chin strap, knee brace, towel, tattoos, ankle socks — lowest priority,
    ride with the helmet / pad / sock passes.

## 5. What this file does NOT do
- No new slots invented: where the repo gives no slot, the slot is marked "proposed".
- No 3D assets built, no files downloaded, nothing written to GitHub.
- No casual-clothes, warm-up-jacket, tank-top (12 teams), football-cut (12 teams), or
  expanded-accessories (HellHounds / Mythics / Florida) 2D images generated in this job —
  those are listed as NEED-2D above for the next image pass.
- Carolina exception is flagged, not smoothed over: Carolina defaults WITH clothes,
  secondaries are with bikinis, bare bodies for Carolina are LATER (not now) — §0A.
  The previous version's "Carolina never uses the bikini/nude rows" is corrected here.
- The Stars "EST. 1997" and WNBA-mark flaws from the locked jersey are not copied into
  any variant here — decals carry only team name, number, and team badge.
