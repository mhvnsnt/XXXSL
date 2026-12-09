# KITS & LOGOS REPORT — 2026-12-08

Boss's call: kits and logos should be done throughout the league, not
sitting at 40%. Verdict after a full evidence inventory: **he was half
right.** More existed than the audit credited (home kit texture sets for
12 of 13 teams, full logo sets for 6 teams, concept piece art for all 13),
but real holes were hiding underneath: **7 of 13 primary logos had no
image file anywhere in the repo**, there were **zero away kit sets**,
**zero decal sheets**, and the Bunnies had **no kit at all**. All of that
is now built and on main.

League contact sheet (every team's logo + home/away kit + decals):
[kits-logos-contact-sheet.png](sandbox://workspace/xxxsl-wiring/kits-logos-contact-sheet.png)
(also in repo: `kits-logos/league_contact_sheet.png`)

---

## 1. INVENTORY — what actually existed before this pass

### Logos
| State | Teams |
|---|---|
| Full logo set on file in `logos-generated/` (primary alpha PNG + alternates/retro) | Beach Queens, Cairo Sphinxes, Florida Fighters, San Antonio Stars, The Cutters, Beverly Hills Bunnies (A1 main) — **6 of 13** |
| Logo designed + generated, but **image files never landed in the repo** — only generation-metadata JSONs in `logos/` and cut records in `logos/ALPHA_LOG.md` survive | Atlanta Alphas, Carolina Clothed's, HellHounds (incl. the skeleton-dog main mark), Jersey Cheerleaders, Sleepy Hollow Mythics, Portland Goths, Salem Witches — **7 of 13** |

The ALPHA_LOG documents clean alpha cuts for those 7, so the work was
done by an earlier lane — the files just never got pushed. That is the
same held-hostage pattern as the models, in miniature.

### Kits
| Asset | State before |
|---|---|
| FiveM home-kit texture sets (`builds/kits/`, .ytd, basketball cut, colour pass on the owned white master) | **12 of 13 teams** (the 4 renamed teams sit under their old folder names: overwatch/doa/residentevil/fighting) — Bunnies missing |
| Jersey art on those sets | Still the master pack's placeholder wordmark/name — team decal pass never done |
| Away / alternate / throwback / colour-rush / special texture sets | **None produced** (all 6 roles × 2 sports specced in UNIFORMS_FULL.md = 156 designs for 13 teams) |
| Concept piece art (`teams-kit/`: jersey fronts, crop tops, accessory sets, per-girl loadouts) | All 13 teams — reference art, not game textures |
| Number/name decal sheets | **None** |
| Layered piece library (per-piece textures the attire system composes) | **None** — kits existed only as fused full-kit textures + concept art |
| Hard gear (helmet/pad models) | None — no owned source (ASSET_GAPS.md, unchanged) |

### Verified percentage before
Against the league's own full bar (UNIFORMS_FULL: 6 roles × 2 sports × 13
teams + 5 emblem variants × 13 + decal sheets): roughly **25–30%** of
designs existed in any form. Against the narrower "every team has a logo
file + a home kit" bar: logos 6/13 (46%), home kits 12/13 (92%). The
audit's flat 40% averaged these into a number that hid both the real
strength (home kits) and the real hole (missing logo files).

---

## 2. WHAT WAS BUILT — all 13 teams, landed per team on main

Canonical folder: `kits-logos/<slug>/` in mhvnsnt/XXXSL. Per team:
- **logo_primary.png** — transparent PNG. Adopted from `logos-generated/`
  where a real set existed (6 teams); for the 7 teams with no file, a
  clean vector-style shield emblem was generated in team colours
  (monogram + star + name banner) with an **SVG source file**
  (`logo_primary.svg`) so the mark is editable, not a dead raster.
- **logo_secondary_monogram.png** — symbol-only ring mark (shorts leg /
  helmet decal use), generated for all 13.
- **Home + away layered kit pieces** — 7 separate piece textures per
  colourway (jersey standard, tied, crop, longsleeve, pads top, shorts,
  short tights) at 1024×1024 with the team's wordmark, number block and
  primary logo composited on the chest — a piece library the attire
  system's per-player variation composes from, not one fused outfit.
- **decals_home.png / decals_away.png** — number/name decal sheets:
  digits 0–9 (number colour, trim outline), wordmark strip, A–Z name
  letters, nameplate strip.
- **kit.json** — colours (fabric/trim/numbers, home+away+accent), the
  TEAM_IDENTITY fonts, logo provenance, piece list.
- **preview.png** — per-team sheet: logo + home kit + away kit + decals.

| Team | Logo | Commit |
|---|---|---|
| Atlanta Alphas | GENERATED (no file existed) | fc479ee |
| The HellHounds | GENERATED (skeleton art never landed) | c48ebfc |
| Sleepy Hollow Mythics | GENERATED (file missing) | a1b4106 |
| Carolina Clothed's | GENERATED (file missing) | ca4f45a |
| The Cutters | adopted | dc1b8b2 |
| Portland Goths | GENERATED (file missing) | 461c8ce |
| Salem Witches | GENERATED (file missing) | 35b1c21 |
| Jersey Cheerleaders | GENERATED (file missing) | ec84ad5 |
| Cairo Sphinxes | adopted | 597282a |
| Beach Queens | adopted | 7866ac3 |
| San Antonio Stars | adopted | f586e58 |
| Florida Fighters | adopted | 3712896 |
| Beverly Hills Bunnies | adopted (A1) | ed52787 |
| Manifest + contact sheet | | 5800302 |

## 3. VERIFIED PERCENTAGE AFTER
Against this pass's completion bar (every team: usable primary logo file
+ secondary mark + home & away layered piece sets + decal sheets):
**13 of 13 teams — 100% of the bar.**
Against the league's full UNIFORMS_FULL bar (156 kit designs + all
emblem variants): the home/away piece library now covers the two primary
roles in a composable form for every team; alternate / throwback /
colour-rush / special colourways and football-cut sets remain unbuilt —
honest full-bar estimate **~55%**, up from ~25–30%. The remaining gap is
named in §5, not papered over.

## 4. COLOUR / IDENTITY CHOICES MADE (for boss review)
- All documented colours/fonts were taken straight from TEAM_IDENTITY.md
  (locked sets honoured: Cutters black/red/white, Goths black/grey/pastel
  purple, Jersey pinks, Cairo/Beach/SAS/Florida Dec-6 locks).
- **Beverly Hills Bunnies — colours were never SET.** Used Option A from
  the logo-set doc (white / gold / black, matching their generated A1
  logo): home white/gold/black numbers, away black/gold/white. Flagged
  for the boss to confirm or change.
- **San Antonio Stars away** uses the identity doc's olive-drab proposal,
  which predates the Dec-6 colour lock (white/gold/teal/emerald). Home
  follows the lock. Flagged.
- **Carolina Clothed's**: home set in Carolina blue/white/navy per doc;
  their team rule (kits = warm-up/sideline sets over stock outfits) is
  recorded in kit.json — the piece textures exist so the attire system
  can compose them the same way, the rule governs how they're worn.
- **Generated emblems for the 7 file-less teams** are clean monogram
  shields in team colours — deliberately consistent and editable (SVG).
  They are placeholders with good manners: the documented original art
  (HellHounds skeleton dog, Jersey pink devil, Mythics horseman, Salem
  shield, Goths badge, Carolina badge, Atlanta mark) should replace them
  the moment those image files are re-landed; the designs and colours
  are all on record in TEAM_IDENTITY.md / logos/ALPHA_LOG.md.
- Fonts: TEAM_IDENTITY's Google-font pairs are recorded in each kit.json;
  the rendered textures use the system's bold sans (DejaVu Sans Bold) —
  swapping in the named display fonts is a re-render, not a rebuild.

## 5. STILL OPEN (named next actions)
1. Alternate / throwback / colour-rush / special colourways per team
   (specced in UNIFORMS_FULL.md) — same piece library, new colourways.
2. Football-cut texture sets — blocked on a football-cut jersey master
   texture, which does not exist in the repo (FiveM sets are basketball
   cut). Named missing source in ASSET_GAPS.md.
3. Re-land the 7 missing generated logo artworks from wherever the
   generating lane left them; replace the generated shields.
4. Hard gear (helmets, pads) — no owned source models yet; hunt or FiveM
   gear packs, per ASSET_GAPS.md.
5. Team wordmark/number art pass on the FiveM `builds/kits/` .ytd sets
   (they still carry the master placeholder art) — the new decal sheets
   in `kits-logos/` are the source art for that pass.

## 6. RANKED NEXT STEPS
1. **Boss review of the contact sheet + the two flagged colour calls**
   (Bunnies Option A, Stars away) — five minutes that locks identity for
   every downstream attire fit.
2. **Decal/art pass on the FiveM home sets** using the new decal sheets —
   turns the 12 existing .ytd sets from colour-pass to team-true.
3. **Colourway expansion** (alternate first — it's the most-worn
   non-home role) across the piece library.
4. **Football master texture hunt** — unblocks 13 football sets at once.
