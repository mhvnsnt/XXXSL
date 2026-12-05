# BODY TYPES — the variance system behind every built nude body

Boss's order, 2026-12-04 21:56: every girl whose source has **no nude body** gets one
built for her (MP-Female/component route) — and **no two built bodies are the same.**
Each girl gets a body type plus her own individual measurements, drawn from real-life
data on how women's bodies actually vary. Types are anchors on a continuous spread,
not boxes: most girls sit between two anchors (her "lean"), and her exact dial values
are hers alone.

Machine data: `builds/siren_league_game/league/data/body_variance.json`
(91 girls: the 90 confirmed NO in OUTFIT_AUDIT.md, plus Petra Kovacs. When the
verdict job's NUDE_STATUS_VERDICTS.md lands more confirmed-NO girls, they append to
that file the same way.) Dial values use the canonical roles in
`league/data/morph_roles.json`, so the creation editor's presets and packs can still
adjust any built girl afterwards. When a build lands, her morph profile registers
those dials as `source: "built"` (via `league/tools/build_standard_dials.py`).

---

## 1. The research — what real bodies actually look like, in numbers

All figures below are from published anthropometric surveys. Statistics only —
no real person's body or likeness is used anywhere in this system.

**Shape prevalence — SizeUSA / FFIT (Lee, Istook, Nam & Park, NC State; 3D body
scans of 6,310 US women).** The seven-category split of the female population:

| Shape | Share of women |
|---|---|
| Rectangle (straight) | ~46% |
| Triangle / pear | ~14% |
| Inverted triangle | ~14% |
| Spoon | ~8% |
| Hourglass (true) | ~8% |
| Bottom hourglass | ~6% |
| Top hourglass | ~3% |

(The popular five-shape version merges spoon into pear (~20%) and apple/round
appears at ~14% under waist-based definitions. Manchester 2021 showed up to 40%
of women change category if the tape moves an inch — which is exactly why this
system treats types as anchors on a spread, not boxes.)

**Measurement spread — SizeUSA (women 18–25, inches, mean ± SD):**
height 64.0 ± 2.8 · bust 38.6 ± 4.6 · waist 32.0 ± 4.7 · hips 41.1 ± 4.4.
Ages 18–35 percentiles: waist median 80.6 cm (5th 67.9, 95th 110.2); hips median
104.0 cm (5th 91.8, 95th 130.6); BMI median 23.9 (5th 18.6, 95th 38.3).

**Height — NHANES 2021–2023 (CDC):** US women 20+ average 161.3 cm; middle half
156.5–166.1 cm; 5th percentile 149.6 cm, 95th 172.5 cm.

**Waist-to-hip ratio:** US women's median WHR is 0.83 (NHANES 2017–2020); the
WHO's elevated-risk marker is 0.85. Defined-waist shapes run 0.60–0.75.

**Population group means (SizeUSA, 18–35, bust/waist/hip in inches):** White
39.1/32.6/41.8 · Black 41.2/34.3/44.0 · Hispanic 40.3/33.7/41.8 — real spreads
differ by background, one more reason no single "standard body" exists.

**Asymmetry is normal:** studies find most women's breasts differ by ~5–8% in
size, about a quarter by half a cup or more. Built bodies keep a small natural
left/right difference for the same reason no two girls match.

## 2. How a dial becomes a measurement

Each canonical dial is a 0–1 position across the realistic population range:

| Dial (canonical role) | 0.0 ≈ | 1.0 ≈ |
|---|---|---|
| breast_size | bust ~74 cm | bust ~116 cm |
| waist_width | waist ~62 cm | waist ~112 cm |
| hip_width | hips ~84 cm | hips ~128 cm |
| belly_size | flat stomach | full round belly |
| body_mass | lightest frames | heaviest frames |
| body_tone | no visible muscle | bodybuilder definition |
| butt_size / thigh_size / arm_size / shoulder_width / calf_size / neck_size | smallest in population | largest in population |
| breast_sag | none | full natural droop (rises with size + mass, falls with tone) |
| breast_shape / butt_shape | one end of the shape family (e.g. teardrop) | other end (e.g. round/high) |

## 3. The type table — named anchors + the unnamed in-between

Dial ranges are the anchor's home ground; a girl's "lean" pulls her part-way
toward a second anchor, and her seeded individual draw picks her exact point.
That is where the unnamed in-between bodies come from — a pear-leaning rectangle
and a rectangle-leaning pear are different bodies with no name, and both exist here.

| Type | Bust | Butt | Waist dial | Hips | Belly | Mass | Tone | Height cm | In plain words |
|---|---|---|---|---|---|---|---|---|---|
| hourglass | .55–.85 | .55–.85 | .08–.28 | .55–.80 | .05–.25 | .35–.60 | .30–.60 | 158–175 | Bust and hips matched, waist pinched in |
| bottom_hourglass | .40–.65 | .60–.85 | .10–.30 | .60–.85 | .05–.25 | .35–.60 | .30–.60 | 155–173 | Like hourglass, hips a step ahead |
| top_hourglass | .60–.90 | .40–.65 | .10–.30 | .40–.65 | .05–.25 | .35–.60 | .30–.60 | 155–173 | Like hourglass, bust a step ahead |
| pear | .25–.50 | .60–.90 | .20–.40 | .60–.90 | .10–.35 | .40–.65 | .25–.55 | 152–172 | Small top, strong hips and thighs |
| spoon | .20–.45 | .65–.95 | .15–.35 | .65–.95 | .15–.40 | .40–.65 | .25–.50 | 152–172 | Pear with a high-hip shelf |
| rectangle | .30–.60 | .30–.60 | .35–.55 | .35–.60 | .15–.40 | .30–.55 | .30–.55 | 155–173 | Straight up and down, waist barely dips |
| inverted_triangle | .45–.75 | .20–.45 | .30–.50 | .25–.50 | .10–.30 | .35–.55 | .35–.60 | 158–176 | Shoulders and bust carry it, hips narrow |
| apple | .50–.80 | .35–.60 | .55–.80 | .40–.65 | .55–.85 | .55–.80 | .20–.45 | 152–170 | Full middle, slimmer legs |
| athletic_muscular | .25–.55 | .45–.75 | .25–.45 | .40–.65 | .00–.12 | .40–.65 | .65–.95 | 158–180 | Trained muscle: flat stomach, strong arms/legs/shoulders |
| petite | .20–.55 | .25–.60 | .15–.40 | .30–.60 | .05–.30 | .20–.45 | .30–.60 | 145–160 | Short, small-framed (shape comes from her lean) |
| tall_statuesque | .40–.75 | .45–.75 | .15–.40 | .45–.75 | .05–.25 | .40–.65 | .40–.70 | 172–185 | Tall with long proportions (shape from her lean) |
| heavy_bbw | .65–1.0 | .65–1.0 | .50–.80 | .70–1.0 | .45–.85 | .75–1.0 | .10–.30 | 152–175 | Big and soft everywhere: bust, belly, hips, thighs |

## 4. How the 91 girls were assigned — honest method

- **29 girls are hand-matched to the build her source/character already shows**
  (Brick the bodybuilder, She-Hulk, Wonder Woman, Petra the boxer, Jinx,
  Poppy, the DOA/ comic/ game girls, and so on). Her nude body matches her
  clothed form — a muscular girl's nude body is muscular. Her basis is written
  next to her name in the data file.
- **62 girls take a seeded spread**: types dealt out under caps, then her exact
  dials drawn inside the type's ranges from a seed made from her name (same
  table every re-run, no hand-waving). The caps keep any one type to at most
  12 of 91 — this is a cast of athletes and performers, not a census, so the
  spread deliberately uses the full range instead of cloning the population's
  46%-rectangle pile-up. Every dial still sits inside the realistic ranges
  from §1–§2, and the generator verified: **no two girls share the same dial
  set** (checked programmatically, 91 unique vectors).
- Type totals: rectangle 12 · athletic_muscular 11 · pear 10 · hourglass 9 ·
  petite 8 · apple 7 · inverted_triangle 7 · bottom_hourglass 6 · spoon 6 ·
  heavy_bbw 5 · tall_statuesque 5 · top_hourglass 5.
- One character exception: Poppy stands 142 cm — below the adult population
  range — because that is the character's stature. Noted, not hidden.

## 5. Build queue

Builds ride the wardrobe/export pipeline (MP-Female/component route, standard
dial set applied at build time) in batches of 12, serialized with the export
program — batch number is in each girl's data record. Proof standard is the
boss's: on-screen shots per batch before a girl counts as done. Status today:
**assignments and data landed; builds queued, none claimed as built yet.**

## 6. Per-girl assignments

Full dial sets live in `body_variance.json`; the headline dials:

| Girl | Type | Lean | Ht cm | Bust/Waist/Hip cm | WHR | Breast | Butt | Belly | Waist dial | Mass | Tone |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A2 | rectangle | athletic | 158 | 90/84/106 | 0.79 | 0.38 | 0.546 | 0.111 | 0.428 | 0.345 | 0.6 |
| Adriana Voss | bottom_hourglass | soft | 172 | 94/72/116 | 0.62 | 0.472 | 0.735 | 0.171 | 0.17 | 0.598 | 0.401 |
| Adult Clementine | rectangle | slim | 168 | 89/83/101 | 0.82 | 0.36 | 0.368 | 0.381 | 0.367 | 0.34 | 0.513 |
| Ahri | hourglass | soft | 167 | 102/68/108 | 0.63 | 0.66 | 0.847 | 0.198 | 0.089 | 0.471 | 0.38 |
| Akali | athletic_muscular | slim | 164 | 89/77/113 | 0.68 | 0.36 | 0.498 | 0.074 | 0.295 | 0.44 | 0.74 |
| Alana Prescott | hourglass | curvy | 170 | 104/70/116 | 0.6 | 0.703 | 0.649 | 0.13 | 0.146 | 0.553 | 0.541 |
| Amber Sloane | pear | soft | 171 | 87/81/116 | 0.7 | 0.304 | 0.87 | 0.316 | 0.334 | 0.465 | 0.216 |
| Ashley Reed | inverted_triangle | none | 173 | 105/85/97 | 0.88 | 0.746 | 0.44 | 0.232 | 0.431 | 0.535 | 0.426 |
| Bambi Sorrel | athletic_muscular | none | 163 | 96/84/110 | 0.76 | 0.525 | 0.619 | 0.11 | 0.435 | 0.431 | 0.762 |
| Bianca Serrano | apple | none | 163 | 102/102/110 | 0.93 | 0.658 | 0.387 | 0.589 | 0.735 | 0.571 | 0.401 |
| Billie Sandoval | heavy_bbw | none | 171 | 109/104/118 | 0.88 | 0.836 | 0.692 | 0.451 | 0.783 | 0.878 | 0.253 |
| Black Cat | hourglass | none | 164 | 106/76/109 | 0.7 | 0.76 | 0.62 | 0.129 | 0.274 | 0.532 | 0.342 |
| Black Widow | hourglass | athletic | 160 | 99/66/110 | 0.6 | 0.6 | 0.58 | 0.061 | 0.081 | 0.491 | 0.62 |
| Brenda 'Brick' Mason | athletic_muscular | bodybuilder | 159 | 88/84/109 | 0.77 | 0.34 | 0.717 | 0.093 | 0.419 | 0.514 | 0.93 |
| Britta Sorensen | pear | curvy | 163 | 91/76/118 | 0.64 | 0.396 | 0.737 | 0.14 | 0.271 | 0.525 | 0.375 |
| Candy Rourke | spoon | none | 157 | 83/80/120 | 0.67 | 0.21 | 0.87 | 0.274 | 0.33 | 0.588 | 0.335 |
| Catwoman | rectangle | athletic | 159 | 92/81/105 | 0.77 | 0.44 | 0.395 | 0.223 | 0.36 | 0.393 | 0.64 |
| Cindy Aurum | rectangle | slim | 162 | 93/89/107 | 0.83 | 0.46 | 0.373 | 0.294 | 0.498 | 0.36 | 0.426 |
| Dana Whitaker | pear | curvy | 167 | 93/79/120 | 0.66 | 0.453 | 0.824 | 0.312 | 0.303 | 0.525 | 0.498 |
| Debbie Kowalski | pear | soft | 168 | 95/82/121 | 0.68 | 0.497 | 0.804 | 0.177 | 0.381 | 0.631 | 0.372 |
| Destiny Starr | top_hourglass | none | 164 | 102/72/108 | 0.67 | 0.672 | 0.473 | 0.163 | 0.189 | 0.492 | 0.318 |
| Ebony Slater | bottom_hourglass | none | 169 | 95/69/117 | 0.59 | 0.503 | 0.66 | 0.064 | 0.125 | 0.369 | 0.37 |
| Estella Romano | petite | athletic | 150 | 93/71/106 | 0.67 | 0.46 | 0.543 | 0.146 | 0.157 | 0.347 | 0.691 |
| Evelynn | tall_statuesque | hourglass | 175 | 107/73/109 | 0.67 | 0.78 | 0.59 | 0.247 | 0.2 | 0.537 | 0.45 |
| Felicity Grant | spoon | none | 164 | 92/73/124 | 0.59 | 0.437 | 0.769 | 0.397 | 0.168 | 0.538 | 0.436 |
| Frankie Russo | inverted_triangle | slim | 161 | 95/88/95 | 0.93 | 0.511 | 0.331 | 0.264 | 0.484 | 0.328 | 0.562 |
| Georgina Cheng | apple | none | 170 | 96/97/103 | 0.94 | 0.527 | 0.443 | 0.71 | 0.605 | 0.619 | 0.347 |
| Ginger Malloy | rectangle | soft | 166 | 94/85/102 | 0.83 | 0.471 | 0.399 | 0.442 | 0.416 | 0.303 | 0.284 |
| Greta Lindqvist | pear | athletic | 164 | 93/77/112 | 0.69 | 0.46 | 0.703 | 0.125 | 0.293 | 0.456 | 0.587 |
| Harley Quinn | petite | rectangle | 157 | 91/74/103 | 0.72 | 0.4 | 0.346 | 0.281 | 0.216 | 0.242 | 0.55 |
| Heather Blythe | bottom_hourglass | slim | 156 | 95/77/118 | 0.65 | 0.499 | 0.756 | 0.123 | 0.285 | 0.312 | 0.581 |
| Heidi Brunner | heavy_bbw | curvy | 164 | 111/97/123 | 0.79 | 0.876 | 1.0 | 0.758 | 0.616 | 0.755 | 0.138 |
| Hitomi | hourglass | soft | 174 | 108/77/110 | 0.7 | 0.8 | 0.66 | 0.199 | 0.267 | 0.521 | 0.34 |
| Huntress | athletic_muscular | none | 160 | 90/76/104 | 0.73 | 0.382 | 0.622 | 0.024 | 0.285 | 0.433 | 0.72 |
| Ines Duarte | spoon | soft | 171 | 89/79/122 | 0.65 | 0.369 | 0.763 | 0.282 | 0.31 | 0.438 | 0.255 |
| Janet Pruitt | apple | soft | 167 | 99/105/111 | 0.95 | 0.589 | 0.412 | 0.812 | 0.756 | 0.616 | 0.204 |
| Jinx | petite | rectangle | 155 | 81/84/106 | 0.79 | 0.16 | 0.3 | 0.227 | 0.415 | 0.22 | 0.498 |
| Jiyingying | rectangle | none | 167 | 89/88/107 | 0.82 | 0.349 | 0.368 | 0.396 | 0.468 | 0.346 | 0.367 |
| Joanie Krell | top_hourglass | none | 171 | 110/70/107 | 0.65 | 0.857 | 0.428 | 0.107 | 0.153 | 0.483 | 0.528 |
| Julie | pear | curvy | 155 | 93/83/117 | 0.71 | 0.46 | 0.872 | 0.218 | 0.392 | 0.589 | 0.494 |
| Juno Park | spoon | athletic | 153 | 91/74/124 | 0.6 | 0.41 | 0.776 | 0.312 | 0.194 | 0.594 | 0.594 |
| Kai'Sa | athletic_muscular | none | 160 | 94/80/107 | 0.75 | 0.48 | 0.568 | 0.023 | 0.35 | 0.476 | 0.7 |
| Kayla Frost | petite | athletic | 150 | 86/76/109 | 0.7 | 0.293 | 0.257 | 0.211 | 0.254 | 0.33 | 0.691 |
| Keisha Freeman | petite | curvy | 150 | 90/83/109 | 0.76 | 0.371 | 0.426 | 0.164 | 0.399 | 0.358 | 0.361 |
| Kelsey Ward | bottom_hourglass | soft | 170 | 101/74/111 | 0.67 | 0.638 | 0.841 | 0.121 | 0.222 | 0.531 | 0.448 |
| Kerry McIntosh | athletic_muscular | none | 165 | 87/76/104 | 0.73 | 0.311 | 0.577 | 0.062 | 0.264 | 0.418 | 0.738 |
| Kira Volkov | pear | athletic | 172 | 90/78/123 | 0.63 | 0.373 | 0.643 | 0.234 | 0.288 | 0.64 | 0.487 |
| Latonya Pierce | pear | none | 155 | 94/82/113 | 0.73 | 0.485 | 0.813 | 0.241 | 0.362 | 0.531 | 0.321 |
| Lilith (Borderlands) | top_hourglass | none | 172 | 103/75/112 | 0.67 | 0.68 | 0.462 | 0.109 | 0.24 | 0.41 | 0.48 |
| Liz Marano | rectangle | soft | 156 | 92/87/106 | 0.82 | 0.439 | 0.542 | 0.226 | 0.467 | 0.336 | 0.425 |
| Marla Eddings | rectangle | soft | 162 | 91/84/109 | 0.77 | 0.393 | 0.537 | 0.214 | 0.41 | 0.457 | 0.252 |
| Maude Ellery | inverted_triangle | slim | 160 | 97/88/101 | 0.87 | 0.543 | 0.393 | 0.186 | 0.492 | 0.363 | 0.431 |
| Megan Doyle | inverted_triangle | curvy | 160 | 97/86/96 | 0.9 | 0.541 | 0.4 | 0.17 | 0.46 | 0.495 | 0.452 |
| Mercedes Kane | heavy_bbw | curvy | 155 | 106/90/121 | 0.74 | 0.751 | 1.0 | 0.457 | 0.501 | 0.921 | 0.124 |
| Miranda | apple | curvy | 162 | 104/95/104 | 0.91 | 0.726 | 0.472 | 0.591 | 0.581 | 0.694 | 0.437 |
| Monica Hale | petite | slim | 158 | 90/71/105 | 0.68 | 0.39 | 0.509 | 0.114 | 0.173 | 0.154 | 0.453 |
| Nadia Petrova | inverted_triangle | none | 171 | 97/79/99 | 0.8 | 0.548 | 0.378 | 0.237 | 0.316 | 0.456 | 0.374 |
| Natasha Ferro | heavy_bbw | athletic | 172 | 106/104/122 | 0.85 | 0.765 | 0.666 | 0.446 | 0.786 | 0.851 | 0.295 |
| Paloma Duarte (Day of the Dead Baker) | rectangle | soft | 163 | 92/87/100 | 0.87 | 0.44 | 0.42 | 0.309 | 0.461 | 0.3 | 0.264 |
| Petra Kovacs | athletic_muscular | boxer | 175 | 91/78/104 | 0.75 | 0.4 | 0.539 | 0.068 | 0.311 | 0.574 | 0.8 |
| Pippa Novak | spoon | athletic | 168 | 85/80/122 | 0.66 | 0.263 | 0.863 | 0.242 | 0.336 | 0.641 | 0.39 |
| Poison Ivy | hourglass | soft | 158 | 103/76/119 | 0.64 | 0.7 | 0.588 | 0.218 | 0.255 | 0.474 | 0.36 |
| Poppy Mich | petite | pear | 142 | 97/73/112 | 0.65 | 0.537 | 0.55 | 0.085 | 0.205 | 0.42 | 0.339 |
| Priya Raman | apple | none | 165 | 96/97/103 | 0.94 | 0.52 | 0.359 | 0.644 | 0.621 | 0.56 | 0.362 |
| Psylocke | athletic_muscular | curvy | 160 | 98/76/108 | 0.7 | 0.58 | 0.62 | 0.059 | 0.275 | 0.523 | 0.74 |
| Raven (itch) | rectangle | slim | 162 | 92/89/104 | 0.86 | 0.42 | 0.478 | 0.276 | 0.506 | 0.34 | 0.356 |
| Rochelle Vance | tall_statuesque | soft | 178 | 103/75/110 | 0.68 | 0.699 | 0.734 | 0.181 | 0.235 | 0.522 | 0.404 |
| Romy Castellano | pear | athletic | 160 | 88/79/123 | 0.64 | 0.323 | 0.707 | 0.193 | 0.31 | 0.426 | 0.407 |
| Ronin | athletic_muscular | none | 162 | 85/80/103 | 0.78 | 0.267 | 0.459 | 0.092 | 0.346 | 0.58 | 0.68 |
| Sadie Larkin | athletic_muscular | athletic | 158 | 93/78/109 | 0.72 | 0.452 | 0.574 | 0.003 | 0.326 | 0.582 | 0.808 |
| Sana Iqbal | hourglass | athletic | 161 | 106/68/108 | 0.63 | 0.771 | 0.779 | 0.08 | 0.112 | 0.464 | 0.553 |
| Scarlett Vane | apple | curvy | 154 | 109/106/113 | 0.94 | 0.822 | 0.431 | 0.692 | 0.794 | 0.798 | 0.356 |
| Seori | bottom_hourglass | slim | 171 | 93/71/119 | 0.6 | 0.455 | 0.65 | 0.203 | 0.146 | 0.45 | 0.533 |
| Seraphine | petite | rectangle | 158 | 88/79/104 | 0.76 | 0.34 | 0.59 | 0.152 | 0.329 | 0.3 | 0.324 |
| Shanice Boyd | hourglass | slim | 170 | 107/73/114 | 0.64 | 0.791 | 0.718 | 0.242 | 0.2 | 0.485 | 0.577 |
| She-Hulk | tall_statuesque | muscular | 185 | 100/71/105 | 0.68 | 0.62 | 0.66 | 0.195 | 0.16 | 0.72 | 0.88 |
| Sofia Herrera | inverted_triangle | curvy | 176 | 100/88/97 | 0.91 | 0.621 | 0.352 | 0.225 | 0.484 | 0.384 | 0.599 |
| Sophia Lin | top_hourglass | athletic | 156 | 104/71/108 | 0.66 | 0.724 | 0.469 | 0.16 | 0.163 | 0.546 | 0.697 |
| Storm | tall_statuesque | hourglass | 180 | 97/74/114 | 0.65 | 0.55 | 0.538 | 0.137 | 0.22 | 0.512 | 0.55 |
| Summer Brooks | rectangle | athletic | 161 | 95/83/107 | 0.78 | 0.5 | 0.493 | 0.136 | 0.407 | 0.421 | 0.58 |
| Tanya Whitfield | apple | slim | 155 | 101/98/102 | 0.96 | 0.652 | 0.488 | 0.639 | 0.645 | 0.669 | 0.28 |
| Tasha Greer | rectangle | soft | 158 | 97/90/110 | 0.82 | 0.554 | 0.389 | 0.438 | 0.509 | 0.468 | 0.249 |
| Tiffany Cross | top_hourglass | slim | 162 | 110/70/102 | 0.69 | 0.85 | 0.588 | 0.178 | 0.145 | 0.405 | 0.348 |
| Tonya Reese | inverted_triangle | athletic | 175 | 102/88/101 | 0.87 | 0.661 | 0.431 | 0.156 | 0.499 | 0.41 | 0.525 |
| Vanessa Cruz | heavy_bbw | curvy | 166 | 116/99/116 | 0.85 | 1.0 | 1.0 | 0.642 | 0.662 | 0.837 | 0.229 |
| Vivienne Ashford | spoon | curvy | 158 | 90/72/118 | 0.61 | 0.387 | 0.947 | 0.312 | 0.166 | 0.544 | 0.316 |
| Winnie Callahan | pear | slim | 160 | 89/75/119 | 0.63 | 0.367 | 0.754 | 0.235 | 0.23 | 0.425 | 0.35 |
| Wonder Woman | tall_statuesque | hourglass | 178 | 101/71/111 | 0.64 | 0.64 | 0.62 | 0.233 | 0.16 | 0.454 | 0.72 |
| Wren Halloway | athletic_muscular | athletic | 175 | 95/80/110 | 0.73 | 0.506 | 0.619 | 0.047 | 0.348 | 0.562 | 0.943 |
| Yor Forger | hourglass | soft | 161 | 105/73/112 | 0.65 | 0.74 | 0.64 | 0.123 | 0.201 | 0.489 | 0.42 |
| Zoe Lindgren | bottom_hourglass | curvy | 165 | 102/71/112 | 0.63 | 0.66 | 0.893 | 0.159 | 0.156 | 0.513 | 0.392 |

Sources: SizeUSA national sizing survey ([TC]2, 6,310 women, 2003) and the FFIT body-shape analysis of it (Lee, Istook, Nam & Park, NC State University, 2007); NHANES anthropometric releases (CDC/NCHS, 2017-2020 and Aug 2021-Aug 2023); WHO waist-circumference/WHR technical report (2008); Parker, Hayes, Brownbridge & Gill, University of Manchester (2021) on shape-classification stability. Measurement figures quoted from those studies as published; dial mapping in section 2 is this project's conversion of their ranges onto the canonical 0-1 dial roles.
