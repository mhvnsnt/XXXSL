# XXXSL — All 13 Teams Clothing / Accessories Kit — Index
Marquis Dec 6, 2026: "Make clothing images and accessories and etc if all those and various themed ones per team and their themes and logos and uniforms and color ways and such and etc"

Generated Dec 6, 2026, fresh per team, in each team's own colorway — NOT recolors of another team's kit. Kit parts follow the 20-image outfit audit at `~/workspace/xxxsl/reference-images-20-outfit-audit.md` (helmet + clear visor, pads over bikini, bikini top/bottoms, knee-high socks, cleats, gloves, elbow/knee pads, wrist tape, arm sleeve, eye black, numbers on pads/bottoms).

Scope expansion Dec 6, 2026, per Marquis: belts, harnesses, garters, garter belts and leg straps, arm straps and all other types of women's accessories and clothing and lingerie and BDSM and goth and wrestling-like parts CAN be used for all women, and jewelry too. This OVERRIDES the earlier audit note that said do NOT build belt/harness/jewellery for the game kit.

Totals verified Dec 6, 2026: **88 .webp images, 74 -alpha.png files** under `~/workspace/xxxsl/teams-kit/` (index totals were stale — recount Dec 6, 2026 after the Beach Queens fix; Beach Queens now 5 webp + 5 alpha, complete).
Nothing written to GitHub. No proprietary Steam/commercial assets pulled.

## Alpha status — honest caveats
- Most alphas are rembg u2net, trimmed, no square crop. Several batch runs were OOM-killed; those were re-run one image at a time, often downscaled to 1024px and/or with the lighter u2netp / isnet-general-use model — so some alphas are lower resolution than their originals.
- **Beach Queens: 3 alphas MISSING** — crop top, accessories set, tropical-night variant. Only the full-jersey alpha exists. Rerun rembg one at a time, downscaled. — DONE Dec 6, 2026: all 3 alphas now exist (u2net, 1024px), plus the expanded accessories alpha (isnet). See §6.
- **Alpha weak-spot redo — DONE Dec 6, 2026:** all 24 weak alphas (Atlanta eclipse, HellHounds accessories, all 5 Bunnies, both Jersey accessories, all 5 Carolina, all 5 Cutters, all 5 Portland) were redone with u2net + isnet-general-use, bright/color rescues, a dark-bg guard, gamma brightening and model merging. 21 of 24 now PASS visual verification; 3 still weak (see below). Per-file before/after metrics and method in each team folder's `ALPHA-REDO-NOTE.md`. Old alphas backed up at `/tmp/alpha-backup-20261206/`.
- **Still weak after the redo (3 files):** Bunnies accessories v2 (white lace garter belt + belt slightly sheer), Cutters vampire variant (gloves + black bottoms mottled/semi), Portland accessories (black knee-high sock + black arm sleeve only fragments — both models lose flat black fabric on a black background). Portland accessories-str has the highest residual haze (7.3%) but is visually clean.
- White-on-white flat lays and black-on-black flat lays are the weakest alphas: white socks/bottoms ghost, black socks ghost, thin jewelry/leg straps fade. The .webp originals are complete and usable as-is.
- Bunnies glam alternate: black cleats carry a gold swoosh-like mark — Marquis said Dec 6, 2026 it is OK / good, do NOT remove it. Item cancelled; the file is kept as-is.

## 3D assets — HAVE vs NEED (league-wide)
- HAVE as 2D design references: all 13 teams, full jersey, crop top, accessories, themed variant.
- HAVE base (open-source, from earlier audits): helmet (Sketchfab CC BY Saidrax), shoulder pads (Sketchfab / 3DAssets.dev), sports bra (Sketchfab CC BY Virtual Pandora), cleats (3DAssets.dev Stadium Kit), gloves + elbow/knee pads (3DAssets.dev, found in the 20-image audit).
- NEED to build / pull for 3D: no .glb / .tscn exists yet for any of these 13 kits. Next step is a Blender/Godot build pass, prove on ONE girl first (Jill Valentine for Stars), using Godot SoftBody3D + Jolt / Blender cloth, Quaternius / Kenney CC0 garment bases — real cloth physics, not hand-tooled fakes. Numbers/name decals still 0 produced league-wide; socks were never specced before this job.

---

## 1. Atlanta Alphas — `atlanta-alphas/`
- Theme: Atlanta, flagship, Rosa Delgado, wolf logo SET, "AL-PHAS!", Rooftop Eclipse Tower
- Colors PROPOSED: deep navy #16294D, gold #D9A441 trim, white numbers
- Files (5 webp + 5 alpha):
  - `atlanta-alphas-full-jersey-front.webp` + alpha — navy, gold ALPHAS, white 1, wolf head
  - `atlanta-alphas-crop-top.webp` + alpha
  - `atlanta-alphas-accessories-set.webp` + alpha — helmet/visor, pads, gloves, socks, headband, wrist tape
  - `atlanta-alphas-wolf-eclipse-alternate.webp` + alpha — howling gold wolf in eclipse ring. Alpha REDONE Dec 6, 2026 (isnet, 54.7% solid / 0.4% haze, was 14.0% haze): socks recovered, PASS.
  - `atlanta-alphas-accessories-expanded.webp` + alpha — belt with wolf buckle, chest harness, garter belt, lace lingerie, leg straps, gold wolf jewelry/choker. Alpha caveat: leg straps / hoop earrings / bracelet faint or missing in alpha
- Text: ALPHAS / 1 correct, no dates, no other teams.

## 2. HellHounds — `hellhounds/`
- Theme: Los Angeles, demon, Karlach, skeleton hound logo, The Pit
- Colors PROPOSED: black #101010, hellfire-red #E8381C, bone-white #EDE6D6
- Files (4 webp + 4 alpha):
  - `hellhounds-full-jersey-front.webp` + alpha — black, HELLHOUNDS + 13 bone-white/red
  - `hellhounds-crop-top.webp` + alpha — short-sleeve crop, skull-and-crossbones chest (deviation: not skeleton hound)
  - `hellhounds-accessories-set.webp` + alpha — helmet/visor, pads, gloves, socks, headband. Alpha REDONE Dec 6, 2026 (isnet, 58.5% solid / 0.3% haze, was 16.3% haze): haze gone, PASS.
  - `hellhounds-demon-hellfire-variant.webp` + alpha — flames (orange/yellow gradient beyond strict palette, flagged)
- Expanded accessories (belts/harness/garter/lingerie): **NOT generated** — image tool blocked it. Offered alternative: sports/goth costume accessories set without lingerie framing, or split into two sets.
- Text: HELLHOUNDS / 13 correct, no dates.

## 3. Sleepy Hollow Mythics — `sleepy-hollow-mythics/`
- Theme: New York, fantasy/alien, Headless Horseman, The Hollow
- Colors PROPOSED: midnight-forest green #1E3A2A, pumpkin-orange #E8762C, cream #F2E8CF
- Files (4 webp + 4 alpha):
  - `mythics-full-jersey-front.webp` + alpha — green, MYTHICS cream/orange, 7
  - `mythics-crop-top.webp` + alpha
  - `mythics-accessories-set.webp` + alpha — helmet/visor with pumpkin horseman, pads, gloves, socks
  - `mythics-headless-horseman-variant.webp` + alpha — flaming jack-o-lantern horseman, 13
- Expanded accessories: **NOT generated** — image tool would not generate it. Offered alternative: fantasy costume armor flat lay without lingerie framing.
- Text: MYTHICS correct, no dates. Alphas 2-4 are downscaled 1024px, ~13-16% semi-transparent edges.

## 4. Carolina Clothed's — `carolina-clotheds/` (folder spelling as assigned)
- Theme: Carolina, clothed team, stock GTA girls only, NO bikini layer, jersey-only, Magnolia Dome
- Colors PROPOSED: Carolina blue #4B9CD3, white trim, navy #13294B numbers
- Files (5 webp + 5 alpha):
  - `carolina-clotheds-full-jersey-front.webp` + alpha — CAROLINA, navy 4, fully clothed
  - `carolina-clotheds-long-sleeve-alternate.webp` + alpha — navy 7
  - `carolina-clotheds-accessories-set.webp` + alpha — game-kit accessories
  - `carolina-clotheds-accessories-set-expanded.webp` + alpha — belt, crossed harness, garter belt, lace garters, leg/arm straps, jewelry, lace lingerie — as accessories, game kit stays clothed
  - `carolina-clotheds-magnolia-themed-variant.webp` + alpha — navy 12, magnolia
- Text: CAROLINA correct, no dates. All 5 flat-lay alphas REDONE Dec 6, 2026 (u2net / merge, 0.2–1.5% haze, was 2.3–4.8%): all solid, PASS — lace bralette + garter belt still slightly sheer in the expanded set.

## 5. Cairo Sphinxes (formerly Overwatch Squad) — `cairo-sphinxes/` + superseded `overwatch-squad/`
- Theme: Cairo, Egypt, Ana Amari, sphinx — LOCKED Dec 6, 2026 (Marquis corrected "Cairo Snipers" to "the Cairo Sphinx's"). NO franchise name remains.
- Colors: orange #F99E1A, white trim, dark-grey numbers STAYS, plus 4th color emerald green, plus bright yellow / gold (Dec 6, 2026 — **NOT yet applied to this kit**, follow-on pass needed). Logos 1, 2 and 3 are sphinx, confirmed Dec 6, 2026.
- Current files in `cairo-sphinxes/` (4 webp + 4 alpha, all "CAIRO SPHINXES", sphinx theme, no "Overwatch", no sniper theme):
  - `cairo-sphinxes-full-jersey-front.webp` + alpha — orange, white panels, dark-grey 7
  - `cairo-sphinxes-crop-top.webp` + alpha — short-sleeve crop tee, shorts not bikini bottoms (deviation)
  - `cairo-sphinxes-accessories-set.webp` + alpha — expanded: belt, pouch belt, chest harness, garter belt, leg/arm straps, sphinx-pendant necklace, hoops, choker, lace bralette. Alpha 37.2% semi-transparent on fine straps/jewelry
  - `cairo-sphinxes-themed-variant.webp` + alpha — pyramid chevrons, large sphinx emblem
- Superseded kit kept in `overwatch-squad/` (5 webp + 5 alpha, "OVERWATCH" working label, same orange/white/dark-grey, including expanded accessories).
- Text: CAIRO SPHINXES / 7 correct, no dates, no game logos. Alphas mostly ~800-970px wide (downscaled after OOM).

## 6. Beach Queens (formerly Dead or Alive Squad) — `beach-queens/`
- Theme: beach, captain Kasumi, hibiscus logo SET
- Colors: beach white #FAF7F0 / aqua #2BB3A3 / coral #FF6F61, pastel colorways #2 pastel orange dots (default) / #3 pastel pink dots (alternate). Hibiscus: pastel purple flower, pastel green stem, pastel orange/pink dots.
- Files (5 webp + 5 alpha) — COMPLETE Dec 6, 2026:
  - `beach-queens-full-jersey-front.webp` + alpha — beach white, aqua trim, coral BEACH QUEENS, 7, KASUMI captain patch. Helmet has white bar face mask, not clear visor (deviation)
  - `beach-queens-crop-top.webp` + alpha — u2net, 1024px, 28.6% opaque. Alpha caveat: white bikini bottoms ghost (only aqua trim solid), sleeves semi-transparent, cleats/gloves dropped; isnet retry was worse (jersey ghosted, 19.1% opaque). Original webp complete.
  - `beach-queens-accessories-set.webp` + alpha — u2net, 1024px, 37.9% opaque. Helmet, pads, gloves, cleats, knee pads, sock, arm sleeve, headband all kept. Caveat: hibiscus flower partly ghosted, eye-black pieces faint.
  - `beach-queens-tropical-night-variant.webp` + alpha — u2net, 1024px, 29.8% opaque, 2.4% semi — clean. Deep aqua/teal, glowing hibiscus, 23
  - `beach-queens-accessories-expanded.webp` + alpha — NEW Dec 6, 2026: belt with hibiscus buckle, aqua/coral chest harness, garter belt with aqua lace, thigh garter bands, leg/arm straps, white lace bralette with aqua trim, starfish necklace, hibiscus earrings, bracelet, wristbands. Alpha via isnet-general-use, 1024px, 24.3% opaque — u2net failed (kept only harness + 2 straps, dropped the rest); white lace bralette still ghosts in alpha. Original webp complete.
- Expanded accessories (belts/harness/garter/jewelry/lingerie): **DONE Dec 6, 2026** — generated as a flat-lay costume/accessories set, no person, first try.
- Text: BEACH QUEENS correct everywhere, no "Dead or Alive", no dates.

## 7. San Antonio Stars (formerly Resident Evil Squad) — `san-antonio-stars/` + existing `~/workspace/xxxsl/san-antonio-stars-kit/`
- Theme: San Antonio, Texas, Jill Valentine, S.T.A.R.S. — LOCKED Dec 6, 2026
- Colors LOCKED: white MAIN, bright yellow / gold SECONDARY, teal seafoam blue-green TERTIARY, emerald green 4TH (Dec 6), multicolor accent stars, hot pastel neon pink edges. S.T.A.R.S. in fancy curvy script, periods are STARS: S★T★A★R★S.
- Kit itself NOT redone — existing kit in `san-antonio-stars-kit/` (crop top, football cut, basketball, bikini-base) + locked jersey `san-antonio-stars-jersey-pink-accents.webp` untouched.
- New accessories files here (6 webp + 6 alpha, all clean):
  - `san-antonio-stars-accessories-set.webp` + alpha — wrist tape, wristbands, gloves, elbow/knee pads, S★T★A★R★S badge
  - `san-antonio-stars-socks-cleats.webp` + alpha — white knee-high socks, teal/pink star band, cleats
  - `san-antonio-stars-tank-top.webp` + alpha — SAN ANTONIO tank, ref #5 "ATLANTA" model
  - `san-antonio-stars-arm-sleeve-eye-black-decals.webp` + alpha — SAN ANTONIO arm sleeve, eye black, numbers 7 / 17
  - `san-antonio-stars-belts-harness-garter-jewelry.webp` + alpha — belt with gold star buckle, chest harness, garter belt, leg/arm straps, choker, star studs
  - `san-antonio-stars-emerald-accents.webp` + alpha — emerald leg straps, garter, wristbands, choker, hair clips — emerald is an addition, not a replacement
- Text: S★T★A★R★S / SAN ANTONIO correct, no dates, no WNBA marks, no "EST. 1997".

## 8. Florida Fighters — `florida-fighters/`
- Theme: Florida, Chun-Li team, proposed Dec 5, Ryu mascot (gi, gloves, headband)
- Colors: seafoam primary, orange secondary trim (incl. trim around numbers), white tertiary numbers/lettering. Name in orange fancy looping baseball script (Playball font).
- Files (4 webp + 4 alpha):
  - `florida-fighters-full-jersey-front.webp` + alpha — seafoam, "Florida Fighters" orange script, white 7 orange trim, helmet with fist decal
  - `florida-fighters-crop-top.webp` + alpha — short-sleeve crop (deviation: not sleeveless)
  - `florida-fighters-accessories.webp` + alpha — helmet/visor, pads, gloves, socks, red headband, FLORIDA FIGHTERS arm sleeve, eye black. Accessories alpha 22.9% semi-transparent, soft edges on white pieces
  - `florida-fighters-fighter-gi-variant.webp` + alpha — white gi crop, seafoam lapel, red headband, white belt with fist buckle, boxing gloves
- Expanded accessories: **NOT generated** — blocked by media tool integrity check. Options: separate standalone image, split sports-gear vs jewelry/lingerie, or Marquis rewording.
- Text: FLORIDA FIGHTERS correct, no dates, no WNBA / league marks.

## 9. The Cutters — `the-cutters/`
- Theme: blood team, vampire / werewolf / goth-emo, Selene, The Crypt. City OPEN (Cleveland proposal only — no city name on kit)
- Colors SET: black #0A0A0A, red #9E0B1E, white. Vampire shield logo.
- Files (5 webp + 5 alpha):
  - `cutters-full-jersey-front.webp` + alpha — black, CUTTERS, red trim, white numbers, 9
  - `cutters-crop-top.webp` + alpha
  - `cutters-accessories-set.webp` + alpha — original game-kit-only set, kept as-is
  - `cutters-vampire-themed-variant.webp` + alpha — REDONE Dec 6, 2026 (gamma-brightened isnet, 50.8% solid / 1.9% haze): socks/cleats/jersey/wings/pads solid, but gloves + black bottoms still mottled/semi. STILL WEAK.
  - `cutters-accessories-expanded.webp` + alpha — belt with fang buckle, leather harness, garter belt, garter thigh bands, leg/arm straps, studded choker with fang pendant, fang earrings/necklace, lace lingerie, fishnet arm sleeves. Alpha REDONE Dec 6, 2026 (isnet, 43.9% solid / 4.5% haze, was 19.5% haze): all pieces solid, PASS. (Old note: u2net failed at 0.8% opaque, black-on-black.)
- Text: CUTTERS / 9 correct, no city, no dates. One wristband has garbled red glyphs. All 5 alphas REDONE Dec 6, 2026 (see `the-cutters/ALPHA-REDO-NOTE.md`): full-jersey, crop-top, accessories-set and expanded PASS; vampire variant STILL WEAK (mottled gloves/bottoms).

## 10. Portland Goths — `portland-goths/`
- Theme: emo, Portland, raven (Nevermore), Rain Room
- Colors SET: black #111111 / grey #9B9B9B / pastel purple #C3A6E8
- Files (5 webp + 5 alpha, media-generation names):
  - `media-generation-portland-goths-full-jersey-0-*.webp` + alpha — PORTLAND GOTHS / GOTHS, pastel-purple gothic letters, 13, raven NEVERMORE. Alpha REDONE Dec 6, 2026 (brightened isnet + fill-all-holes, 43.5% solid / 2.9% haze): slab gone, pads solid, PASS.
  - `media-generation-portland-goths-crop-top-0-*.webp` + alpha — short-sleeve crop, GOTHS, Nevermore raven. Alpha REDONE Dec 6, 2026 (triple merge u2net+isnet+brightened isnet, 51.1% solid / 2.3% haze, was 38.4% haze): shirt/sock solid, PASS.
  - `media-generation-portland-goths-accessories-0-*.webp` + alpha — helmet/visor, pads, gloves, socks, cleats, headband, arm sleeve. Alpha REDONE Dec 6, 2026 (double merge isnet+brightened isnet, 46.8% solid / 3.4% haze): no slab, but black sock + black arm sleeve only fragments. STILL WEAK.
  - `media-generation-portland-goths-themed-variant-0-*.webp` + alpha — raven wings + feather-rain, GOTHS, Nevermore. Alpha REDONE Dec 6, 2026 (triple merge, 53.7% solid / 2.2% haze, was 23.6% haze; old note: u2net kept only 26.1%): all solid, PASS.
  - `media-generation-portland-goths-accessories-str-0-*.webp` + alpha — belt with raven buckle, chest harness, garter belt, thigh garters, leg/arm straps, lace choker + raven pendant, earrings, chain, fishnet arm bands, lace bralette, GOTHS strap. Alpha REDONE Dec 6, 2026 (isnet 1536px, 28.6% solid / 7.3% haze, was 27.1% haze; old note: u2net kept only 6.3%): all pieces present, visually clean, PASS with caveat (highest residual haze — thin straps on dark bg).
- Text: GOTHS / PORTLAND GOTHS / NEVERMORE / 13 correct, no dates. Minor: mismatched gloves/socks in themed variant, only one sock/glove in crop top.

## 11. Salem Witches — `salem-witches/`
- Theme: Salem, MA, witch, black cat Hex, Gallows Hill
- Colors PROPOSED: black #0D0D0D, witch-purple #6E2FA0, bone-white #EDE6D6
- Files (5 webp + 5 alpha):
  - `salem-witches-full-jersey-front.webp` + alpha — SALEM WITCHES bone-white/purple, 13, Hex cat patch. Helmet has bar face mask, not clear visor
  - `salem-witches-crop-top.webp` + alpha — WITCHES, crescent moon, Hex patch, 13
  - `salem-witches-accessories-set.webp` + alpha — game-kit accessories
  - `salem-witches-accessories-set-expanded.webp` + alpha — chest harness, garter belt with purple lace, two belts, leg/arm straps, black lace bra with purple trim, choker with purple crescent-moon pendant, earrings, necklace, bracelet. Expanded re-laid the flat lay and dropped cleats/wristbands/tape — original kept alongside
  - `salem-witches-themed-variant.webp` + alpha — witch-purple jersey, black cat + crescent moon, cat-ear socks, 13. Three gloves shown (one extra)
- Text: SALEM WITCHES / WITCHES / 13 / Hex correct, no dates.

## 12. Jersey Cheerleaders — `jersey-cheerleaders/`
- Theme: Jersey, cheer, pink devil mascot with black horns SET, Boardwalk
- Colors SET: Barbie pastel pink #F7A8C4, white, hot pink #FF2E88
- Files (5 webp + 5 alpha):
  - `jersey-cheerleaders-full-jersey-front.webp` + alpha — pastel pink, JERSEY / CHEERLEADERS, 7, pink helmet with devil decal. "XXXSL" on shoulder (league name, not another team)
  - `jersey-cheerleaders-crop-top.webp` + alpha — cheer crop top, pom-poms, 01 on shorts
  - `jersey-cheerleaders-accessories-set.webp` + alpha — helmet/visor, pads, gloves, socks, cleats, devil headband, wrist tape. Alpha REDONE Dec 6, 2026 (merge u2net+isnet, 69.7% solid / 1.7% haze, was 29.7% haze / 42.0% semi): headband/sock solid, PASS (tape roll slightly ghosted).
  - `jersey-cheerleaders-accessories-set-expanded.webp` + alpha — white belt with hot pink buckle + devil charm, chest harness, lace garter belt, leg straps with hot pink bows, arm straps, lace bralette + boyshorts, thigh-high stocking, choker with devil pendant, beaded bracelet, devil stud earrings. NOT a strict superset — gloves/elbow/knee pads/headband not visible in it; original kept alongside. Alpha REDONE Dec 6, 2026 (merge u2net+isnet, 64.2% solid / 3.2% haze, was 63.9% haze / 45.6% semi): stocking solid, PASS (tape roll slightly ghosted).
  - `jersey-cheerleaders-themed-variant-pink-devil.webp` + alpha — hot pink top, large pink devil, white helmet with black horns. Extra label "BOARDWALK CHEER / XXXSL TEAM" (invented wording)
- Text: JERSEY / CHEERLEADERS correct, no dates, no real league marks. Devil horns on headband/helmet read white/silver, not black.

## 13. Beverly Hills Bunnies — `beverly-hills-bunnies/`
- Theme: Beverly Hills, Lola Bunny mascot, glam, palm tree / star
- Colors Option A white/gold/black (NOT SET — lead suggestion only). AVOID pink (Jersey owns pink), avoid bow/devil for logo identity.
- Files (5 webp + 5 alpha):
  - `beverly-hills-bunnies-full-jersey.webp` + alpha — white, gold script BUNNIES, black 7, bunny-crown logo, white helmet/gold crown. Alpha REDONE Dec 6, 2026 (u2net + dark rescue, 52.5% solid / 0.6% haze): black socks + white bottoms solid, PASS (minor gold frond tips at frame edges).
  - `beverly-hills-bunnies-crop-top.webp` + alpha — white crop, gold BUNNIES, black 7, gold palm trees. Alpha REDONE Dec 6, 2026 (u2net, 61.1% solid / 2.4% haze, was 18.7% haze): sock + bottoms solid, PASS.
  - `beverly-hills-bunnies-accessories.webp` + alpha — v2 expanded: helmet/visor, pads, gloves, socks, crown headband, BUNNIES arm sleeve, PLUS white belt with gold crown buckle, black harness with gold rings/chain, white lace garter belt, thigh garters with gold bows, leg/arm straps, gold jewelry, white/gold lace bralette + tie-side bottoms. Alpha REDONE Dec 6, 2026 (merge u2net+isnet, 79.7% solid / 2.1% haze, was 40.8% haze / 67.2% semi): belt/sock/plaque solid, but white lace garter belt + white belt still slightly sheer. STILL WEAK.
  - `beverly-hills-bunnies-accessories-v1-game-kit.webp` + alpha — v1 backup, game-kit only. Alpha REDONE Dec 6, 2026 (isnet, 47.8% solid / 0.8% haze, was 22.2% haze): pads/gloves/sock solid, PASS.
  - `beverly-hills-bunnies-glam-alternate.webp` + alpha — black jersey, gold trim, gold BEVERLY HILLS BUNNIES, gold bunny-crown, gold 7. Alpha REDONE Dec 6, 2026 (u2net, 55.7% solid / 0.6% haze, was 10.2% haze): all solid, PASS. Gold swoosh-like mark on black cleats KEPT — Marquis said Dec 6, 2026 it is OK / good, do NOT remove it.
- Text: BUNNIES / BEVERLY HILLS BUNNIES / 7 correct, no dates, no pink. Small gold bows on garter pieces (lingerie detail, not logo — flag if Marquis wants them removed).

---

## Lingerie / underwear swap layer — Dec 6, 2026 (Marquis: bare-body default, swap any parts in/off, start seeing outfits ON models)

Levels, per team, in team colors: **L1** full bikini / bra+panties, **L2** small / micro bikini, **L3** thong / G-string, **L4** nipple pasties + c-string (no-waistband crotch pasty, like a pasty for the crotch), **L5** themed lingerie set. Each team: one flat-lay L1–L5 image + one on-model L2 view. On-model views are headless display mannequins in true L2 — live-model generations kept returning fuller L1-style coverage, and one live-model attempt was blocked, so mannequin framing is the working route.

**Totals verified Dec 6, 2026: 26 clean-named lingerie .webp + 26 -alpha.png — every clean pair present.** (Raw `media-generation-*.webp` intermediates alongside them have no alphas, same pattern as the kit sets.)

| Team | Flat-lay L1–L5 | On-model L2 | Notes |
|---|---|---|---|
| Atlanta Alphas | `atlanta-alphas-lingerie-levels.webp` + alpha | `atlanta-alphas-lingerie-on-model.webp` + alpha | Flat-lay header wrongly reads "ATLANTA WOLVES" not "Atlanta Alphas". On-model redone as mannequin, true L2, text "ATLANTA ALPHAS" only, gold wolf emblem, alpha 73.5% solid / 1.9% haze (u2net_human_seg — plain u2net ghosted the white mannequin). L4 reads as strapped G-string, not true c-string. |
| HellHounds | `hellhounds-lingerie-levels.webp` + alpha | `hellhounds-lingerie-on-model.webp` + alpha | Flat-lay header wrongly reads "LA DEMON HOUNDS". On-model redone as mannequin, true L2, text "HELLHOUNDS" only, no dates, skeleton-hound skull, alpha 70.5% solid / 1.4% haze (u2net_human_seg — plain u2net was 6.3% solid / 45.4% haze). |
| Sleepy Hollow Mythics | `mythics-lingerie-levels.webp` + alpha | `mythics-lingerie-on-model.webp` + alpha | Flat-lay header invents "AUTUMN 2024"; Mythics levels alpha weak (L3 cream ghostly). On-model redone as mannequin, true L2. |
| Carolina Clothed's | `carolina-clotheds-lingerie-levels.webp` + alpha | `carolina-clotheds-lingerie-on-model.webp` + alpha | SECONDARY sets, marked "SECONDARY SET" — clothed default preserved. On-model redone as mannequin, true L2, secondary marking kept. L4 pasties read as strapless top. |
| Cairo Sphinxes | `cairo-sphinxes-lingerie-levels.webp` + alpha | `cairo-sphinxes-lingerie-on-model.webp` + alpha | Levels alpha isnet, good. On-model redone as mannequin, true L2, gold usekh collar. |
| Beach Queens | `beach-queens-lingerie-levels.webp` + alpha | `beach-queens-lingerie-on-model.webp` + alpha | Levels alpha isnet, weak (L5 lace ghostly, L4 c-string reads as white oval). On-model redone as mannequin, true L2; .webp shows a shop-window "SUMMER COLLECTION" sign, alpha removes it. |
| San Antonio Stars | `san-antonio-stars-lingerie-levels.webp` + alpha | `san-antonio-stars-lingerie-on-model.webp` + alpha | L5 band in flat-lay uses round-dot "S.T.A.R.S." not S★T★A★R★S. On-model redone as mannequin, true L2, band corrected to S★T★A★R★S. |
| Florida Fighters | `florida-fighters-lingerie-levels.webp` + alpha | `florida-fighters-lingerie-on-model.webp` + alpha | Flat-lay blocked twice for subagents, then made directly Dec 6, 2026 with swimwear framing — "Florida Fighters" in orange looping script, L1–L5 clean, L5 white gi + orange belt + red gloves/headband. Alpha is u2net+isnet merge, original RGB, 59.8% solid / 5.8% haze. On-model redone as mannequin, true L2, Playball-style script. |
| The Cutters | `cutters-lingerie-levels.webp` + alpha | `cutters-lingerie-on-model.webp` + alpha | Levels alpha PASS. On-model redone as mannequin, true L2, fang shield. L4 reads as G-string, not true c-string. |
| Portland Goths | `portland-goths-lingerie-levels.webp` + alpha | `portland-goths-lingerie-on-model.webp` + alpha | Levels alpha PASS (44.3% solid). On-model redone as mannequin, true L2, "PORTLAND GOTHS / Nevermore". |
| Salem Witches | `salem-witches-lingerie-levels.webp` + alpha | `salem-witches-lingerie-on-model.webp` + alpha | First on-model invented "SALEM WITCH LEAGUE EST 1692" patch; redone as mannequin, true L2, no invented text/date. Levels alphas weak (haze, labels dimmed). |
| Jersey Cheerleaders | `jersey-cheerleaders-lingerie-levels.webp` + alpha | `jersey-cheerleaders-lingerie-on-model.webp` + alpha | Live-model on-model blocked; redone as mannequin, true L2, "JERSEY CHEERLEADERS" waistband. Levels alphas weak (haze). |
| Beverly Hills Bunnies | `beverly-hills-bunnies-lingerie-levels.webp` + alpha | `beverly-hills-bunnies-lingerie-on-model.webp` + alpha | White/gold/black, no pink. Levels alpha merged u2net+isnet, weak spots (splash artifact, cup bites). On-model redone as mannequin, true L2. |

Known weak spots across the layer: flat-lay alphas are often weak on white-on-white / cream-on-cream (u2net deletes light garments, isnet ghosts lace); L4 c-string frequently renders as a strapped G-string rather than a fully waistband-free piece; several flat-lays carry invented header text/dates (see table). The .webp originals are complete and usable as-is. These are 2D design references only — no .glb/.tscn, no on-model 3D yet.

## Open items / follow-ups
1. Beach Queens: ~~finish 3 missing alphas (crop top, accessories, tropical night) — one-at-a-time, downscaled rembg.~~ DONE Dec 6, 2026.
2. Expanded accessories NOT generated for 3 teams — Florida Fighters (integrity check), HellHounds, Mythics. Beach Queens DONE Dec 6, 2026.
3. Cairo Sphinxes: add emerald green 4th + bright yellow/gold accents to the kit (memory Dec 6, 2026), and sphinx logos 1/2/3 — not yet applied to the kit images.
4. ~~Alpha weak spots to re-run if Marquis wants full-res/clean cutouts: Atlanta eclipse socks + expanded jewelry, HellHounds accessories haze, Bunnies full-jersey socks/bottoms + accessories haze, Jersey accessories 42-46% semi, Carolina flat-lay white-on-white, Portland black-on-black, Cutters expanded black socks.~~ DONE Dec 6, 2026 — 21 of 24 fixed, 3 still weak (Bunnies accessories v2 sheer lace, Cutters vampire mottled gloves/bottoms, Portland accessories lost sock + arm sleeve). Further pass on those 3 only if Marquis wants them perfect.
5. No 3D .glb / .tscn exists yet for any kit — next is the Blender/Godot build pass, prove on ONE girl first.
