# Women's Multi-Sports League — Project Repo (our plan files)

## The game: **XXXSL** (XXX Sports League) — *Sexy Sports Simulator*
An NSFW sexy Olympics of sports, combat, martial arts, boxing, and contact sports. Name decided 2026-12-04 — see [TITLE.md](TITLE.md). ("Siren League" was the retired working label.)
Owner idea: Mar5 — 2026-12-02
Written in plain words.

This folder is our repo for the IDEA and DESIGN only.
It does not hold GTA game files, and it is not a home for unofficial GTA 6 PC builds.

## What it is
A women's multi-sports league game/mod:
- Basketball and football
- Tackles allowed, fighting allowed — rough, extreme sports, not clean sports
- Adult / NSFW sexy sports version: swappable / removable clothing layers

## Current working version: GTA 5 on PC
Because GTA 5 is legally on PC, we can build and test now with GTA 5 models.
See GTA5_ROSTER.md for the full list.

Roster (all 11):
1. MP Female (main / Lucia spot) — mp_f_freemode_01
2. Fitness 01 — a_f_y_fitness_01
3. Fitness 02 — a_f_y_fitness_02
4. Bodybuilder — a_f_m_bodybuild_01
5. Beach 01 — a_f_y_beach_01
6. Beach 02 — a_f_y_beach_02
7. GenHot 01 — a_f_y_genhot_01
8. EastSA 03 — a_f_y_eastsa_03
9. SouCent 01 — a_f_y_soucent_01
10. SouCent 02 — a_f_y_soucent_02
11. SouCent 03 — a_f_y_soucent_03

These are already in GTA 5 on PC. Spawn them with Menyoo / Simple Trainer using those codes.

## Which models work fully with GTA physics + clothing layers
- MP Female: FULL — native GTA component ped. Run / tackle / fight / ragdoll physics all work.
  Clothes are separate slots (top, bottom, shoes, hair, helmet/hat, glasses, gear), so layers can be changed or removed.
  Adult base-body fan mods for her exist on GTA5-Mods (e.g. Nivinha: MP Female New Full Body, MP Female Thick, Fitness and Chubby — 18+).
- Native peds (Fitness, Beach, Bodybuild, GenHot, EastSA, SouCent): FULL GTA physics, SOME clothing changes.
- DAZ Genesis 8 / 9 Female: Higher detail, commercial / industry-standard look, but NOT GTA-ready by itself.
  A modder must rig/weight it to the GTA skeleton and build it as a GTA component/add-on ped first.
  After that rigging, its physics in-game is GTA's physics. Clothes are usually one fixed outfit unless built as components.
- Most Add-On Peds: Walk/fight with GTA physics, but clothes are baked on — not swappable layers.

## Clothing layers — build order (user design, 2026-12-02)
1. Base body first — no clothes, so body physics is not blocked by clothing
2. Bikini layer — swappable top / bottom
3. Helmet + pads layer
4. Sports layer — jersey / shorts / leggings
Each layer = a separate GTA component slot.

## GTA 6 — marked out clearly
See GTA6_AND_UNOFFICIAL_PROJECTS.md in this folder.
Short version:
- GTA 6 from Rockstar: released on PS5 / Xbox only (2026-11-19 in our earlier check). No official PC version yet.
- VIctory and Project Leonida: UNOFFICIAL PC versions/projects that popped up online. NOT from Rockstar.
  Reports / Take-Two's GitHub takedown (2026-12-01) said they were built from a leaked GTA 6 build, and a large fork network was removed.
  We are NOT using them, downloading them, hosting them, or building on them in this repo.
- Future tie-in: WHEN / IF Rockstar officially releases GTA 6 on PC, this league design (teams, rules, layers, roster roles for Lucia / Mandy / Nicki) will tie in then — using that official PC version, the same way we use GTA 5 on PC now.

Original GTA 6 roster names from the user: Lucia (main), Mandy, Nicki (spelling as user said it).

## SORTING RULE (user, 2026-12-02)
For the other 10: find a version LIKE her that can be nude / bikini / clothing swapped — that version is a PLAYER.
The stock version that can't do that is NOT a player — she's a fan / crowd member / NPC / pedestrian / clothed playable character.
Full rule + examples: SORTING_RULE.md

## LEAGUE ROSTER — OFFICIAL (user decision, 2026-12-02)
They all make the league immediately — bikini or nude layer = automatic entry:
MP Female, Beach 01, Beach 02, Bodybuilder, Topless 01 (NEW), Stripper 01 (NEW), Stripper 02 (NEW), StripperLite (NEW)
Full list + spawn codes: LEAGUE_ROSTER_OFFICIAL.md

## Files in this repo
- README.md — this summary, all of the above in one place
- PLAN.md — original league plan / open decisions
- GTA5_ROSTER.md — full GTA 5 roster, codes, pictures, layers, DAZ vs GTA notes
- GTA6_AND_UNOFFICIAL_PROJECTS.md — how GTA 6 and the unofficial projects popped up, marked as unofficial / not Rockstar
- THE_OTHER_10.md — the other 10 in full: Fitness 01/02, Beach 01/02, Bodybuild, GenHot, EastSA 03, SouCent 01/02/03 — codes, hashes, pictures, spawn list. Good GTA physics, some swapping.

## Exact layers by sport

### Basketball — sexy extreme version
1. Base body (MP Female adult full-body / thick base, no clothes first)
2. Bikini layer — top + bottom, team colour
3. Pads layer — knee pads, elbow pads (accessory / gear slots where possible)
4. Helmet layer — none for normal basketball, optional headband / hair slot instead of helmet
5. Top layer — cropped jersey / sports top, or no jersey in bikini mode
6. Bottom layer — shorts / leggings
7. Shoes — basketball shoes

### Football — sexy extreme version
1. Base body (same base as above, no clothes first)
2. Bikini layer — top + bottom, team colour
3. Pads layer — shoulder pads, knee pads (gear slots / add-on props)
4. Helmet layer — helmet (hat / prop slot)
5. Top layer — cropped jersey, or no jersey in bikini mode
6. Bottom layer — shorts / leggings / football pants
7. Shoes — cleats / sports shoes

Changing/removing a layer = changing that one component slot in Menyoo / Skin Control, not changing the whole model.

## Open decisions
Teams/names, basketball rules + game length, football rules + game length, when fighting is allowed, points only or last team standing, venues (court / field / street).
