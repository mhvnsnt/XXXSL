# Alpha-Cut Log — League Logos

Standing rule (boss, 2026-12-03): **all logos and decals are clean alpha cutouts** —
transparent background, edges removed properly, never a square crop with a background box.

Method (same as the approved skeleton-dog cut): sample the corner/background color,
flood-fill from the image borders through background-colored pixels only (edge-connected,
so whites and colors enclosed by the art survive), light Gaussian feather (σ 1.2) on the
alpha edge. **Originals are untouched** — every alpha file is a new file.

Verification per logo: all four corners alpha = 0, center alpha = 255, transparent % in a
sane range for the design, opaque bounding box compared against the art, and a visual
spot-check of all 8 composited on magenta (magenta = transparent) — art intact, edges clean.

## Results — 8 of 8 DONE, 0 flagged

| # | Source file | Alpha file | Background removed | Transparent | Result |
|---|---|---|---|---|---|
| 1 | media-generation-logo-carolina-primary-0-0e534526-f1d9-4612-8c58-70a176878dd8.webp | `carolina_primary_alpha.png` | white (255,255,255) | 25.3% | DONE — full circular badge; interior white is enclosed badge art and correctly kept |
| 2 | media-generation-logo-cutters-0-218b5569-95c5-4f38-ab46-4240df246ae0.webp | `cutters_alpha.png` | white (255,255,255) | 58.8% | DONE — shield + detached CUTTERS wordmark both preserved |
| 3 | media-generation-logo-hellhounds-0-3b00f975-9ba8-4818-9e28-8bf18d2a5987.webp | `hellhounds_cartoon_alpha.png` | white (255,255,255) | 62.9% | DONE — horned shield (Legends-era mark) + HELLHOUNDS wordmark |
| 4 | media-generation-logo-hellhounds-throwback-0-1018abda-d05f-41dc-9190-edcd680ad387.webp | `hellhounds_throwback_alpha.png` | near-white (253,253,252) | 22.4% | DONE — full-bleed circular 70s badge; the disc is the art itself, edge clean |
| 5 | media-generation-logo-jersey-cheerleaders-0-d7a40305-ee59-4af3-9124-5188573f6635.webp | `jersey_cheerleaders_alpha.png` | white (255,255,255) | 55.1% | DONE — pink devil shield + banner wordmark |
| 6 | media-generation-logo-mythics-primary-0-2988c8a1-d0fc-41fe-881d-29ea356716b5.webp | `mythics_primary_alpha.png` | white (255,255,255) | 25.1% | DONE — full circular horseman badge; dark interior kept |
| 7 | media-generation-logo-portland-goths-0-fc93420a-03cb-4907-86bb-ece68973537e.webp | `portland_goths_alpha.png` | white (255,255,255) | 51.4% | DONE — circular badge + PORTLAND GOTHS wordmark |
| 8 | media-generation-logo-salem-primary-0-2954db8f-2486-454e-9743-f73644b6ca9f.webp | `salem_primary_alpha.png` | white (255,255,255) | 34.5% | DONE — tall black shield reaches top/bottom edges by design; cut clean |

## Already done before this pass
- `hellhounds_skeleton_logo_alpha.png` — the HellHounds MAIN skeleton-dog logo, cut earlier
  at the boss's direction (source: media-generation-logo-hellhounds-skeleton-0-60c691fb-….webp).

## NEEDS-OTHER-METHOD
- None. Every logo in `logos/` sat on a clean near-uniform white field, so the
  flood-fill method cut all of them properly. (The `.json` sidecar files in this folder
  are generation metadata, not images; kit-concept art lives in `concept_art/`, not here.)
