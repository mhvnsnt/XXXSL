# FREE ALTERNATIVES — every money call resolved to the free route

**Decision (boss, 2026-12-04): ALL parked money calls resolve to the free
version or the free alternative. Nothing gets bought.** This file maps every
money call to the free route actually used. PAID_FINDS.md keeps the paid
records as the comparison record — they are closed as purchases, not pending.

Status key:
- **IN HAND** — the free alternative is on disk / built / running.
- **IN PROGRESS** — the free route is active (auto-run, claim, or build under way).
- **DOCUMENTED ROUTE** — the free equivalent is found and written down in the
  hunt files; it lands through the normal download/build runs.

---

## 1. Games and hosts

| Paid thing | Price | Free alternative we use | Status |
|---|---|---|---|
| Football Simulator (Refactor Games, Steam) — data-only host + tackle-feel reference (BASE_GAME_RESEARCH A2; FULL_BUILD_AUDIT 1.7) | $19.99 list, seen $11.99 | The free football engines we already run: **GameplayFootball** (Unlicense — built clean and a match plays, builds/gameplayfootball/) for the match brain, plus our own **FiveM league pack** and the **Godot siren_league_game** for American football. Its roster-as-data lesson is already in our roster.csv/json design | IN HAND |

## 2. Paid FiveM resources → our own built Lua

Checked 2026-12-03 (CHIMERA_BUILD.md): all three are paid store scripts, and a
full GitHub sweep found no genuinely free, license-carrying FiveM
basketball/soccer gameplay resource. Our own resources are the free route.

| Paid thing | Price | Free alternative we use | Status |
|---|---|---|---|
| 0R-Soccer (0resmon) — lobby, team-pick, jersey numbers, scoreboard, stats leaderboard | €60 open-source / ~$14–20 escrow | **league_core** (roster load, 12-team pick NUI in the teams' real colors/fonts, server-validated picks) + **league_routebattle** (scorekeeper, HUD) — built, tested, on the game disk | IN HAND |
| DC Basketball (DCCustomz) — saved teams, uniforms, leagues | €43.63 | Our Lua line: saved teams/uniforms already live in league_core's roster + kit system; the basketball 5v5 mode code is ours to write (FULL_BUILD_AUDIT 8.4 = BUILD, DC's public feature list is the pattern) | IN PROGRESS |
| HKN Football Club — cinematic intro, locker-room team talk, presentation | €30 escrow / €60 open-source | **league_core** team presentation + the league presentation app (artifact `league-team-presentation`: 12 teams, kit switching, scenes) built from HKN's public feature pattern | IN HAND |
| GTFAT FiveM fat-body system (PAID_FINDS) | €50 one-time (€99.99 list) | Free donor route **landed and verified 2026-12-04**: Aurora Mods Gymnastic MP Female Full Body Mod (GTA5-Mods, free) + PateModeler 4 "Fat" Peds pack — both on disk, SHA-256 filed, archive-tested (see the 2026-12-04 hunt section below). Our own physics donors (Bikerchic/Janet class) cover the league build. Honest gap stands: no free route matches GTFAT's weight slider + 902 adapted female outfits | IN HAND |

## 3. The big DAZ list

| Paid thing | Price | Free alternative we use | Status |
|---|---|---|---|
| 77 DAZ products (DAZ_PRICE_LIST.md) | $1,143.49 total (2026-12-02 prices) | The free-equivalents shelf: **FREE_VERSIONS_HUNT.md** (creator-free slices + legit equivalents per product), **FREE_EQUIVALENTS.md / FREE_EQUIVALENTS_2.md / FREE_EQUIVALENTS_BBW2.md**, **FREE_NUDE_MORPHS.md** (free cover for every morph area), the free morph packs (SY 200, kemel, Gymbo, ITF Dev Kit, dankedoo), and the **RenderHub daily freebies auto-run** (RENDERHUB_QUEUE.md — 5 free items/day, running; 57 left after the 2026-12-04 run). Honest limit, kept on record: 0 of the paid girls have an official free version — equivalents and the freebie run are the route | IN PROGRESS |

## 4. PAID_FINDS item groups (per-item detail stays in PAID_FINDS.md + FREE_VERSIONS_HUNT.md)

| Paid group | Free alternative we use | Status |
|---|---|---|
| BBW / fat / SSBBW characters + morphs (Vore Queen 2 $4.77 → arcmodels Fat Woman $25.00, etc.) | Documented per-item equivalents: dankedoo's free DeviantArt stack (Obese / Beach Ball Belly / Big Thigh), Hippy Girl for G9 (free, in the RenderHub queue), CGI Female Plus G9 (free), the maker's own free Sonsy Helpers slices for the Sonsy-built girls | DOCUMENTED ROUTE |
| Muscle (Muscle Mommy Morph $5.99, MM3D Heroine $26.99, Axonia bundle $21.99, khaloui $39.00) | Free-equivalents shelf (FREE_VERSIONS_HUNT muscle section) + free morph packs dialled to muscle builds | DOCUMENTED ROUTE |
| Diversity lanes (Hoku $7.80, Emery $15.00, Tezza $9.60, albino/vitiligo lines, SH Ama/Zuri/Adama, etc.) | Lanes already filled free stay filled: vitiligo → GD G8 Skin Patches (free), albino → Morwenna // The Pale Widow (free). Afro-Latina lane: hunt #2's visual sweep found NO legit free equivalent — the slot is covered by owned roster girls, and the paid originals stay list-only records | DOCUMENTED ROUTE |
| Bimbo / petite (Amy The Doll $7.20, Blow Up Doll Body ~$5.99, Celeste $4.80, AGD Marina/Lyra) | Free-equivalents shelf (FREE_VERSIONS_HUNT bimbo/petite sections) + free morph packs | DOCUMENTED ROUTE |
| Roles — referee/coach (Jisoo $5.10 character-only, Sexy Football Outfit $9.99, T-Pose WNBA Referee $18–72) | No legit free equivalent found (hunt #2). Free route = our own builds: referee/coach kits built as layers on owned girls (the kit pipeline that produced all 12 teams' kits) | DOCUMENTED ROUTE |
| HellHounds / demon lane (Trish $19.99, "pork sexy" $15, La Catrina bodysuit $30.00) | Trish: HeliosAl's free DMC5 Trish XPS port + Kory's free Steam Workshop playermodel (found, hunt #2). La Catrina: Day of the Dead Baker (free rigged GLB) — already on disk and exported into the game. "pork sexy": no free equivalent — Female Dark Esau holds the brute slot | IN PROGRESS |
| Jiggle Wiggle DAZ tool ($7.50) | The free Blender jiggle shelf already pulled (EXea Jiggle, JiggleArmature, blender-jiggle-physics — downloads/tools/) + AC Freebie Breast Animation (RenderHub $0, queued). Its only floating copy is a pirate repost — not taken | IN HAND |
| Nude-morph paid gaps (rendorgal nipple sets $6.40/$9.60, Art Theory Face Morphs $6.90, G9 Starter Essentials Expansion $26.99, Meipe grafts, Breastacular, Small Glutes) | FREE_NUDE_MORPHS.md free cover: ITF Dev Kit (nipple presets + G9 gens geograft), HevieState3D free displacement maps, G9 Starter Essentials free base, kemel/Gymbo/dankedoo dial sets | IN PROGRESS |

## 5. Surfing lane + paid CC0 animation tiers

| Paid thing | Price | Free alternative we use | Status |
|---|---|---|---|
| Flipping Surf (CodeCanyon) | $5.00 | No free version and no open/free surfing game exists (wave-3 lane search). The lane stays a documented gap; if surfing is built, it is built ours — nothing bought | DOCUMENTED ROUTE |
| Surf Rush (CodeCanyon) | $39.00 | Same lane, same route as Flipping Surf | DOCUMENTED ROUTE |
| Quaternius Universal Animation Library 1 — Pro / Source tiers | $9.99+ / $14.99+ | The FREE **Standard tier (CC0)** — downloaded, checksummed, and load-verified in the Godot project with 46 animations (downloads/animations-cc0/). The paid tiers only add engine-ready exports / .blend source we don't need | IN HAND |
| Quaternius Universal Animation Library 2 — Source tier | $14.99+ | The free **Standard tier (CC0)** — claim route documented in SPORTS_SYSTEMS_PULL.md (itch $0 claim needs the boss's email tap) | IN PROGRESS |
| KayKit Character Animations — Source Files tier | $7.49+ | The free **"Free 1.1" tier (CC0)** — same documented itch $0 claim route; wires into anim_shelf/ once claimed | IN PROGRESS |

---

## Free-equivalents hunt — 2026-12-04 (get-them pass)

The mapping above was audited item by item against what is actually on
disk. Everything fetchable without a signed-in browser session was
fetched in earlier runs; the rest sits behind account gates, itemized
below so the browser runs can clear them in order.

**Moved to IN HAND this pass (verified on disk 2026-12-04):**
- **GTFAT free donor route** — `Gymnastic_MP_Female_Aurora.rar`
  (3,704,666 B, sha256 309b9501…) + `Fat_Peds_Pack_PateModeler.zip`
  (14,241,489 B, sha256 fb19a674…, archive test OK) — both in
  downloads/, SHA-256 filed in CHECKSUMS_SHA256.md and listed in
  DOWNLOAD_MANIFEST.md. The clothing-swap gap vs GTFAT itself stands.

**Still gated — every remaining DOCUMENTED ROUTE / IN PROGRESS item,
with its exact gate:**
- **RenderHub queue items** (Thelma, kemel 3 Morphs, Hippy Girl, VFox
  Hikari, ITF Dev Kit Vol. 1, Gymbo Fitness Body Morph + Female
  Bodybuilder Morph, Clothed Chest Morphs, Genesis 9 Mouth Adjusters):
  IN PROGRESS by design — the daily freebie auto-run works the queue
  5/day (57 left after 2026-12-04). No separate fetch needed.
- **DeviantArt freebies** (dankedoo Obese / Beach Ball Belly / Big Thigh
  / Bubble Butt / Gigantic Ass, SY 200 G8 + G9 editions, Mia Sand body
  morph, MA G8F Torso Morphs 02, Sonsy Hip and Shoulder Helpers,
  HeliosAl Trish XPS port, GD G8 Skin Patches, ColorGaleria Female Plus
  bundle): maker's own free posts, but downloads need a signed-in
  DeviantArt session — account never completed; the route is the live
  browser "Sign in with Google" run. Browser-gated.
- **Renderosity FreeStuff** (CGI Female Plus G9, EA Free Faces #2/#3,
  African Face Morphs 01–05, Asian Face 01, European Face 01, Older/
  Younger faces, Alyssa, Anya, Diva Karli, N-RArts Pointed Breasts,
  Cayman Torso UVs): free items, but the account is blocked on the
  email-confirmation link. Browser/account-gated.
- **Amy AiMei Morphs (3DShards, maker's own store)** — $0.00 price
  re-verified on the product page 2026-12-04; delivery is a store
  checkout, so it is browser-gated like the others.
- **CGTrader free rigged fat-female basemesh** — login gated (Google
  code route). **Sketchfab Morwenna** — same gate. **Kory's DMC Trish
  playermodel** — Steam Workshop, needs the Steam client route.
  **SY Big Booty G9 (ShareCG)** — login/host issues; the DeviantArt
  SY route covers the family.

**Honest empty lanes (no free equivalent exists — unchanged):**
Sonsy 2023's full 185-morph system, Yuki Kamiya's creator version,
Grimm's own morph packs (pirate copies only — not taken), the
Afro-Latina character lane, referee/coach characters as products
(our own kit builds are the route), "pork sexy", and the whole
surfing lane.

## Summary

19 mapped money calls: **6 IN HAND · 6 IN PROGRESS · 7 DOCUMENTED ROUTE.**
0 purchases. Every paid record remains in PAID_FINDS.md, marked
**FREE ROUTE — boss, 2026-12-04**.
