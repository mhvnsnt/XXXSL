# XXXSL — HAVE vs NEED, corrected after the repo hunt (Dec 6, 2026)

Updates §5 of `../parts-assets-hunt.md` ("Per-part HAVE vs NEED") with what the repo hunt
under the 2K26 / WWE 2k / Tekken 6 / 7 labels actually found, file by file.
Full inventory + evidence: `repo-hunt-gaps.md` (same folder).
Parallel pass built on here: `../repo-hunt-gap-parts-2026-12-06.md`.

Status key: HAVE = a real usable file in Marquis's repos. HAVE-PARTIAL = a real file that
substitutes or covers only part of the part (needs rework / retexture / refit).
HAVE-OS = covered by the open-source pull (parts-assets-hunt.md §3), not by repos.
NEED = nothing usable anywhere in the repos; hand-build or open-source pull.

## Corrected HAVE vs NEED (league-wide, all 13 teams)

### HAVE — usable file in Marquis's repos (was already credited in the first hunt)

- **Gloves:** AshLane boxing / MMA / opera / street, 8 GLBs, owner-made
  (`western-heart/customization/parts/ashlane/gloves/`), + Batgirl gauntlets + Megami
  gauntlets-black. No football receiver glove, but real glove files exist.
- **Boots (one style):** AshLane wrestling boots L/R + theory boots + sneakers, owner-made.
  No cleats.
- **Masks / headwear:** AshLane 7 masks + 2 hoods, owner-made; superhero domino mask /
  cowl / eye lenses, original geometry.
- **Wristbands:** AshLane pad / sweatband / wrap L/R, 6 GLBs, owner-made (wrist-tape
  substitute, not tape itself).
- **Jewelry — chains:** AshLane 4 rigged chains (`chain_bannon_piece`, `chain_diamond_ice`,
  `chain_gold_ashlane`, `chain_wizard_gang`), owner-made, skinned to Neck/Spine2.
- **Hair:** AshLane 5 GLBs + Quaternius CC0 8 styles + Megami flora / angel-afro /
  angel-straight hair. (Slot 2; physics/clip check still owed.)
- **Face paint:** Bannon `assets/customizer/facepaint/`, 12 PNGs — the eye-black route
  (texture, not a decal mesh).
- **Wrestling ring (venue):** Bannon `assets/ring/bannon_ring.glb` (817,952 B) + mat PNGs.
- **Bannon originals (whole-body, separation owed):** `Bannon/assets/models/`, 136 GLBs +
  28 Tripo originals — ~30 baked attire variants (corset, street, suit, tights, trunks,
  gear/ring/snakeskin, attire2/3). Clothing is baked in, not separate parts.

### HAVE — NEWLY closed by this repo hunt (were NEED / HAVE-2D-only in §5)

- **Knee-high socks — HAVE (was NEED-make, "most-visible gap").** Megami
  `roses-bows-stockings.glb` (15,813,048 B), owner-held SmutBase commission (Parvati
  source). Real stocking mesh — shorten to knee-high + retexture per team. Licence:
  commission, NOT CC0 — record honestly in credits.
- **Garter / garter belt — HAVE (was HAVE-2D only).** Megami
  `roses-bows-garter-belt.glb` (14,450,468 B), same commission.
- **Belt — HAVE (was HAVE-2D only).** Cape Jones `CJ_A2_Belt` + 4 pouches in
  `cape-jones/3d-assets/attire2-pieces/cj_attire2_pieces.blend` (owner-built blank).
  Refit + reskin for women. (Baek belt-band/tips PNGs do NOT count — Tekken-derived
  texture strips, not a belt mesh.)
- **Jewelry: choker — HAVE (was "beyond the 4 chains: nothing").** Megami
  `sugar-choker.glb` (4,089,292 B), same commission. Earrings / rings / watch: still NEED.
- **Lingerie / bikini bottom — HAVE-PARTIAL (was HAVE-2D only).** Megami
  `roses-bows-pantie.glb` (5,285,784 B), same commission — full-coverage pantie pattern.
  Rework to micro-bikini for L2; thong still NEED.
- **Arm pieces — HAVE-PARTIAL.** Megami `gauntlets-black.glb` (2,187,804 B) + Batgirl
  gauntlets — forearm covering. NOT arm sleeves (still NEED).
- **Helmet — HAVE-PARTIAL (was NEED).** KayKit `knight-helmet.glb` (3,225,996 B, CC0-1.0)
  — a real helmet, medieval full helm. Rework needed for a football helmet. No football
  helmet in any repo.
- **Jersey / tops — HAVE-PARTIAL (was HAVE-2D only).** KayKit 4 tops, CC0 (barbarian
  wrap, knight armor, mage robe, rogue tunic) — fantasy pattern/fallback only, not a
  sports jersey.
- **Shorts / pants — HAVE-PARTIAL (was HAVE-2D only).** KayKit 4 bottoms, CC0 + Megami
  pantie. No sports shorts mesh in repos.
- **Decal system — HAVE (mechanism; content still NEED).** Western Heart
  `customization/decal-library/pantera/` — working owner-built decal mechanism with
  parameterized placement (pixel rect + UV rect + scale/rotation, MANIFEST.json).
  League numbers / names / badge decal CONTENT: still 0 produced.
- **Tattoos — HAVE-PARTIAL (was NEED, "0 entries").** No Mercy tattoo textures exist on
  disk: `western-heart/teardown/wwf-no-mercy/textures/rom/tattoo/Tattoo_2B18.png` etc.
  (40 shown, 120–951 B each) — tiny, commercial AKI ROM-derived. Reference / pattern
  only, not clean.

### HAVE-OS — covered by the open-source pull, NOT by repos (unchanged from §5)

- Helmet / visor (Vinish CC BY 4.0 / Saidrax CC BY), shoulder pads (3DAssets),
  sports bra / bikini top (Virtual Pandora CC BY), bikini bottoms / boy-shorts,
  cleats (Evan Schimming CC BY), elbow / knee pads (3DAssets pad set), mouthguard,
  chin strap (Vinish helmet node), belts / harnesses / garters (DeepDown — licence
  check owed, not downloadable), lingerie (Atraxium CC BY), jewelry (Atraxium /
  Vinish CC BY). See parts-assets-hunt.md §3 for links + licence flags.
- Still no verified free source for: arm sleeves, eye black, tattoos, numbers/name
  decals, team badge decals (build in-house as textures), football gloves, wrestling
  singlet. (Tattoos now have the tiny No Mercy PNGs as pattern reference — see above.)

### NEED — still genuinely nothing in any repo (the true hand-build / pull list)

- **Arm sleeves** — no sleeve mesh anywhere; T6 names: 0 sleeve mentions. Hand-build tube stands.
- **Numbers / name decals** — 0 produced league-wide, 0 mentions in repos. In-house PNGs stand.
- **Team badge decals (content)** — decal system proven (above); no league badge files in repos.
- **Shoulder pads, plain + spiked (HellHounds)** — no file anywhere. WMXIX catalog: 0
  "shoulder" hits. (KayKit spike-shield is a shield, not a pad — theme reference only.)
- **Visor / football facemask** — 0 hits. No visor or facemask mesh in any repo.
- **Chin strap** — 0 hits. **Mouthguard** — 0 hits anywhere in all 176 repos.
- **Football-cut jersey master** — no football-cut jersey mesh/texture in any repo.
- **Harness** — 0 hits; T6 names: 0 harness mentions.
- **Leg straps / arm straps** — no strap mesh. (Garter + stockings are the base to build from.)
- **Bra / bikini top (mesh)** — no separate top mesh. (No Mercy "bra" 7 labels are a
  commercial AKI rip — do not count.)
- **Thong / G-string** — no thong mesh. **Pasties / c-string** — 0 hits anywhere.
- **Cleats** — 0 hits for "cleat" anywhere. (Wrestling boots are not cleats.)
- **Elbow pads / knee pads (usable)** — WMXIX woman's elbow (5 styles) + knee (6 styles)
  exist ONLY as raw commercial `.ymg` GameCube files, `blocked_ymg_decode`, `glb: null`.
  NOT usable as-is. Open-source pad set covers them instead.
- **Uniform / casual clothes (separate meshes)** — no separate meshes. Bannon whole-body
  GLBs are baked in (separation owed); WMXIX upper/lower are commercial `.ymg`.
- **Jewelry: earrings / rings / watch** — NOT FOUND. (Choker + chains now HAVE.)
- **Carolina one-piece swim mesh** — still NEED. **Football gloves** — still NEED as a
  specific mesh (AshLane boxing/MMA are substitutes).
- **Eye black (as a decal mesh)** — still NEED; face-paint texture route stands.
- **Wrist tape (as tape)** — still NEED as a mesh; AshLane wraps are the substitute.

### Corrections to §5's "Still MISSING in Marquis's repos" paragraph

§5 said: "helmets … shoulder pads … league boots/cleats beyond one wrestling-boot style,
football-cut jersey master texture, Carolina full-coverage one-piece swim mesh, belts /
harnesses / garters / leg straps / arm straps / jewelry beyond the 4 chains, wrestling-ring
model" — update to: helmets now HAVE-PARTIAL (KayKit knight helmet); belts now HAVE
(Cape Jones belt); garters now HAVE (Megami garter belt); jewelry now HAVE choker in
addition to the 4 chains; wrestling-ring model was already HAVE (Bannon ring GLB — §5's
"missing" was wrong on that one; the ring exists, it is a venue asset). Still missing as
written: shoulder pads (both), football-cut jersey master, Carolina one-piece, harnesses,
leg/arm straps, cleats beyond wrestling boots.

### Corrections to other §5 claims

- **Physics donors:** XXXSL `builds/gta_batch_1/physics_donors/` — BikerChic v1.0 `Model/`
  and `yed/` contain ONLY placeholder `New Text Document.txt` files; Janet `YEDs/` holds
  only two `.rpf` dirs. **No model files in the repo.** The real donor files live in
  `downloads/` / the game disk. Do not count BikerChic/Janet as in-repo cloth assets.
- **XXXSL kit textures:** unchanged — 12 teams' HOME jersey + bikini `.ytd` recolors exist
  per `builds/kits/KIT_README.md` checksums but no `.ytd`/`.ydd` file is in the repo.
- **NEED-3D — all 27 rows:** still true that no `.glb`/`.tscn` exists for any of the 13
  kits yet. The usable files above are generic parts (socks, garter, helmet, tops…),
  not per-team kit GLBs. Fitting + retexturing per team is still owed for every one of them.
- **NEED-2D:** unchanged — tank top for 12 teams (Stars only), football-cut jersey for
  12 teams (Stars only), warm-up jacket for all 13 (Stars 5th variant owed), casual
  clothes for all 13; expanded-accessories 2D still NEED for HellHounds, Mythics,
  Florida Fighters.

## What changed, in one table (old §5 verdict → corrected verdict)

| Part | §5 verdict | Corrected verdict | Why |
|---|---|---|---|
| Knee-high socks | NEED-make | HAVE | Megami stockings GLB (commission) |
| Garter / garter belt | HAVE-2D only | HAVE | Megami garter-belt GLB (commission) |
| Belt | HAVE-2D only | HAVE | Cape Jones CJ_A2_Belt (.blend, owner-built) |
| Choker / jewelry | HAVE-2D only (chains only) | HAVE (choker + chains) | Megami sugar-choker GLB (commission) |
| Lingerie / bikini bottom | HAVE-2D only | HAVE-PARTIAL | Megami pantie GLB (commission) |
| Helmet | NEED (in repos) | HAVE-PARTIAL | KayKit knight helmet (CC0, medieval) |
| Jersey / tops | HAVE-2D only | HAVE-PARTIAL | KayKit 4 tops (CC0, fantasy) |
| Shorts / pants | HAVE-2D only | HAVE-PARTIAL | KayKit 4 bottoms (CC0) |
| Decals | NEED (0 produced) | HAVE system / NEED content | Pantera decal library proves the mechanism |
| Tattoos | NEED (0 entries) | HAVE-PARTIAL | No Mercy tattoo PNGs (tiny, commercial-derived) |
| Wrist tape | NEED-make | HAVE-PARTIAL (substitute) | AshLane wrist wraps (already known, newly mapped) |
| Eye black | NEED-make | HAVE-PARTIAL (substitute) | Bannon facepaint eye-band (already known, newly mapped) |
| Wrestling ring | Listed as MISSING | HAVE (venue) | Bannon `assets/ring/bannon_ring.glb` already existed |
| Physics donors (BikerChic/Janet) | "Donor packs" | NOT in repo | Placeholder txt files only; real files in downloads/game disk |
| Elbow / knee pads | NEED (in repos) | NEED (confirmed) | WMXIX `.ymg` only — commercial, undecoded, `glb: null` |
| Arm sleeves | NEED-make | NEED (confirmed) | 0 sleeve meshes; T6 names 0 mentions |
| Shoulder pads | NEED | NEED (confirmed) | 0 files; WMXIX catalog 0 "shoulder" hits |
| Harness / leg+arm straps | HAVE-2D only | NEED (mesh) | No strap/harness mesh in any repo |
| Bra / bikini top, thong, pasties, cleats, visor, facemask, chin strap, mouthguard, numbers/names | NEED | NEED (confirmed) | 0 hits / 0 files across all 176 repos |

## Priority pull order — updated (Stars first, then Cairo, then the rest)

Same order as §6, with the repo files swapped in where they now exist:

1. **Knee-high socks** — Megami stockings GLB: shorten to knee-high, retexture white with
   teal/pink star band (Stars). One mesh, 13 textures after the Stars proof.
2. **Garter belt** — Megami garter-belt GLB, retexture per team (Stars first).
3. **Wrist tape** — AshLane wrist wraps as the interim; tape mesh still hand-build (cheapest fix).
4. **Numbers / name / badge decals** — build in-house PNGs using the proven Pantera decal
   mechanism (MANIFEST placement pattern: pixel rect + UV rect); Stars #2 swash font,
   S★T★A★R★S. No repo file helps here.
5. **Helmet** — open-source Vinish/Saidrax football helmet (repos have only the medieval
   KayKit helm — do not force it into a football kit).
6. **Shoulder pads** — open-source 3DAssets pad set (repos have nothing, not even a name).
7. **Gloves + elbow/knee pads** — AshLane gloves now; pads from the open-source pad set.
8. **Belt** — Cape Jones CJ_A2_Belt, refit + reskin per team.
9. **Choker** — Megami sugar-choker, retexture per team.
10. **Arm sleeves, harness, leg/arm straps, thong, pasties, bra top, cleats, visor,
    facemask, chin strap, mouthguard, football-cut jersey** — still hand-build /
    open-source pull; nothing in the repos helps.
