# LOGOS — The Generative Logo Plan

Built 2026-12-03, boss's order: we generate the team logos ourselves.

## The plan in one line
**One original badge per team, built from that team's name + colors +
mascot, generated with the image tool, saved flat and clean so it prints
sharp on a jersey.**

## How each logo gets made
1. **Brief from the team's own facts** — name, colors, mascot/symbol
   (all from TEAMS.md; nothing borrowed from real teams — original
   badges only, so they're ours to use anywhere).
2. **Generate with the image tool** — flat, vector-style badge design:
   bold simple shapes, the team's colors only, the mascot/symbol in the
   middle, team name in the badge. Flat style is not a taste choice —
   it's what prints clean at jersey size and reads from the stands.
3. **Save to `logos/`** — one folder per team, PNG with a clean
   background (and a no-text symbol-only version, for shorts and caps
   where the full badge is too busy).
4. **Use it everywhere the presentation needs it:** jersey chest decal,
   shorts mark, team select screen, roster/depth-chart headers, walkout
   graphics — all fed from the same file (see TEAM_PRESENTATION.md).

## Team briefs (ready to generate)
| Team | Colors | Symbol / mascot |
|---|---|---|
| Jersey Cheerleaders | Pastel pink / white / hot pink | Pink devil with black horns, Looney-Tunes cartoon style — mascot already set by the boss |
| Cutters | Black / red / white | Vampire / blood theme (city name still open — badge text waits on it) |
| Goths | Black / grey / pastel purple | Emo/goth theme, Portland side |
| Sleepy Hollow Mythics | OPEN | Headless horseman / folklore theme |
| Salem Witches | OPEN | Witch / pointed hat / spell theme |
| The HellHounds | Black / hellfire red / bone white | **Skeleton dog with horns breathing fire** — MAIN/DEFAULT primary (boss's ruling, 2026-12-03). Cartoon dog + 70s throwback dog are era alternates (see Logo status below) |
| Carolina Clothed's | OPEN | Carolina clothed theme |
| Atlanta Alphas | DONE — boss's spec (2026-12-03) | **Mean gray wolf, all-white eyes, foaming mouth, Greek letter Alpha underneath** — logos/media-generation-atlanta-alphas-primary-0-a7823d4b-0c12-484a-98cf-8485e770730d.webp |
| Overwatch / DOA / Resident Evil / Fighting squads | — | Franchise squads: an original league badge in the squad's spirit, NOT the game's real logo (we don't print other companies' marks on our jerseys) |

## Logo status — generated badges

### The HellHounds — DONE (boss's ruling, 2026-12-03)
- **MAIN / DEFAULT primary: the SKELETON dog** — a horned skeleton
  hound breathing fire; the dog in black & white, the fire in
  orange / yellow / red. File:
  `logos/media-generation-logo-hellhounds-skeleton-0-60c691fb-11d5-4c48-97a4-d34e05b0eae2.webp`.
  This is the mark the team's whole DEFAULT identity is built
  around — bone-and-spike attire, spiked pads, black leather and
  studs (full write-up in UNIFORMS_FULL.md §2).
- **Era alternate — the cartoon dog** (the first generated badge):
  `logos/media-generation-logo-hellhounds-0-3b00f975-9ba8-4818-9e28-8bf18d2a5987.webp`.
  In canon this is the **Lace Era mascot mark, 2011–2012** — the
  TV-era cartoon hound from the team's founding seasons. Worn on
  the Lace Era throwback kit (UNIFORMS_FULL.md §2; canon in
  LEAGUE_HISTORY.md §9).
- **Era alternate — the 70s throwback dog** (three-headed cartoon
  hellhound, vintage badge):
  `logos/media-generation-logo-hellhounds-throwback-0-1018abda-d05f-41dc-9190-edcd680ad387.webp`.
  In canon this is the **Barnstorm & Cheesecake Era carnival mark,
  1974–1989** — the banner of the Hell County Hellhounds, a
  traveling carnival football act whose three-headed dog the
  league's demon branding descends from. Worn on the Carnival
  Tribute throwback kit (UNIFORMS_FULL.md §2; canon in
  LEAGUE_HISTORY.md §§2, 9).
- The two alternates are era pieces only — they never replace the
  skeleton dog as the primary.

### Atlanta Alphas — APPROVED + LOCKED (user, 2026-12-03: "That works") (boss's spec, 2026-12-03)
- **Primary: the gray wolf** — a mean gray wolf with all-white eyes
  and a foaming mouth, the Greek letter Alpha underneath. The boss
  named the team (Atlanta Alphas) and specced this mark on
  2026-12-03; the team played Match 1 as the A-Team under the league
  badge, and the wolf takes the center-chest spot from the next kit
  on. File:
  `logos/media-generation-atlanta-alphas-primary-0-a7823d4b-0c12-484a-98cf-8485e770730d.webp`.
- Wolf gray joins the proposed navy/gold as the team's third/accent
  color (TEAM_IDENTITY.md §1).

## Order of work
1. **Jersey Cheerleaders first** — the only team whose mascot is fully
   described; her pink devil is the test case for the whole pipeline
   (generate → save → put on the cheer kit as a decal).
2. Cutters + Goths next (colors set; Cutters badge text lands when the
   boss picks the city).
3. The rest as their names/colors get picked — a logo is a quick job
   once a team's facts are set, so nothing else waits on it.

## Rules
- Original designs only — no real team, league, or game logos, ever.
- Flat vector style, team colors only, readable at small size.
- Every logo saved in `logos/<team>/` with the full badge + symbol-only
  versions, and logged here when done.
