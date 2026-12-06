# Dream Girl — Team Logo Set (built from the SHOW identity, Dec 6, 2026)

**Status: TEAM built from SHOW identity — NOT yet decided as a 14th XXXSL team.**
Marquis Dec 6, 2026 asked for Dream Girl team logos based on the Dream Girl
show logos and colorways. Earlier hunt (Dec 5, 2026) found NO Dream Girl
sports team in XXXSL or in mhvnsnt/dream-girl — the logo/colors existed only
as SHOW identity. This set builds a team from that show identity.
**Marquis must decide: is Dream Girl now a 14th team, or does it stay show-only?**
Do NOT count it as a 14th team until he says so. If it becomes a team:
13 teams + Dream Girl = 14 teams, 14 x 18 = 252 full-team slots.

## Source — verified in mhvnsnt/dream-girl, designs/logo/
- `logo-lockup-v1-pink.png` (also `logo-lockup-v1-black.png`) — main wordmark
  lockup v1: "DREAM GIRL" in the hand-lettered diary font, TWO DOTS over the
  i in GIRL, big ドリームガール underneath. Per LOGO-ALT-2-NOTES.md:
  "do not restyle without the owner".
- `mark-a-ring.png` — THE MARK (owner's pick 2026-11-10): A — BUNNY + HEART,
  in a clean thick ring (ring outer 55 / stroke 13, both Fibonacci;
  bunny + heart cheek inside; no @ tail, no side stem).
- Also in that folder: `mark-a.png`, `mark-b.png`, `mark-c.png`,
  `mark-a-ring-sheet.png`, `mark-a-ring-white-paintbrush.png`,
  `logo-alt-2-akafuyu-wordmark.png` (alternate 2, white/black horror/manga
  wordmark from the Akafuyu anime sheet — NOT used here, it is a show
  alternate, not the team mark).
- Palette (show): pink #FFF0F6 / #FADCE0 / #F8BEC5 / #EA9AAA,
  royal blue #203F7C, ink #151617.
- Energy: pink/ribbons, Sailor Moon x Hello Kitty.
- No XXXSL team colors were used for this team. No new pink logo was
  invented from scratch — all four images are based on the show lockup/mark.

## 1. MAIN LOGO
File: media-generation-dream-girl-team-main-logo-0-5fa4e8ee-0751-4485-b301-63f548b194b4.webp
Alpha: media-generation-dream-girl-team-main-logo-0-5fa4e8ee-0751-4485-b301-63f548b194b4-alpha.png
Design: circular badge, pink bunny with bow and heart cheek above
"DREAM GIRL" (two dots over i in GIRL), ドリームガール underneath in
royal blue, ribbons, stars, moons, pink/royal-blue ring.
Visually checked Dec 6, 2026: text reads "DREAM GIRL" correctly, two dots
over i present, Japanese underneath present.

## 2. ALTERNATE LOGO
File: media-generation-dream-girl-team-alternate-logo-0-ea04faa5-b97c-4ee4-a1ef-19bf4b5273d5.webp
Alpha: media-generation-dream-girl-team-alternate-logo-0-ea04faa5-b97c-4ee4-a1ef-19bf4b5273d5-alpha.png
Design: white bunny with heart cheek in a thick royal-blue ring (the
mark-A ring), sailor collar with pink bow, "DREAM GIRL" hand-lettered
below, two blue dots over i in GIRL, ribbons/sparkles.
Visually checked: text correct, two dots present.
Caveat: pale-pink full-bleed background — alpha may keep some pink wash;
check the alpha PNG before use on a dark kit.

## 3. RETRO / ALTERNATE LOGO
File: media-generation-dream-girl-team-retro-logo-0-50842063-b0ea-4de6-84d5-c18c35099ff6.webp
Alpha: media-generation-dream-girl-team-retro-logo-0-50842063-b0ea-4de6-84d5-c18c35099ff6-alpha.png
Design: embroidered-patch style circular badge, bunny holding a heart,
moon and stars, pink ribbons wrapping the badge, "DREAM GIRL" in royal
blue on a ribbon banner, two dots over i in GIRL.
Visually checked: text correct, two dots present.
Caveat: fabric-texture background — alpha is best-effort, check before use.

## 4. TEAM JERSEY FRONT
File: media-generation-dream-girl-team-jersey-front-0-28d1aba5-1338-4cf2-91da-7fddf2123028.webp
Alpha: media-generation-dream-girl-team-jersey-front-0-28d1aba5-1338-4cf2-91da-7fddf2123028-alpha.png
Design: soft pink jersey #F8BEC5, royal blue #203F7C collar/trim/side
panels, "DREAM GIRL" in royal-blue hand-lettered script across the
chest (two dots over i in GIRL), bunny+heart circular patch on the
chest, pink ribbon bows on the shoulders, sparkles.
Visually checked: text correct, two dots present, bunny patch correct.

## Alpha versions
All four DONE with rembg u2net (venv ~/workspace/.venv-rembg,
script /tmp/alpha_batch.py), trimmed, no square crop:
- Main: 73.6% opaque, 1210x1170
- Alternate: 69.3% opaque, 616x583 (downscaled to 800px for memory)
- Retro: 71.7% opaque, 713x768 (downscaled to 800px for memory)
- Jersey: 64.1% opaque, 806x553 (downscaled to 800px for memory)
Note: first alpha batch run failed — rembg's default model had changed
to bria-rmbg-2.0 (1.02 GB download) and the run was OOM-killed. Redone
one at a time with u2net explicitly, 800px max, single thread.
See per-image caveats above for the alternate (pink wash) and retro
(fabric background).

Nothing written to GitHub.
