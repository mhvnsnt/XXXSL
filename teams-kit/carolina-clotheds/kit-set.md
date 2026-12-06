# Carolina Clothed's — Clothing Kit (XXXSL team 4 of 13)

**Date:** Dec 6, 2026
**Team:** Carolina Clothed's — clothed team, stock GTA girls only, NO layer swaps / NO bikini layer, jersey-only by rule.
**Colors (PROPOSED):** Carolina blue #4B9CD3 (main), white (trim), navy #13294B (numbers).
**Theme:** Carolina / Magnolia Dome, clothed / classic.
**Kit parts reference:** `~/workspace/xxxsl/reference-images-20-outfit-audit.md` — helmet, shoulder pads, knee-high socks, cleats, gloves, elbow/knee pads, wrist tape/wristbands, headband (audit parts used; the bikini-top layer from the audit was NOT used — Carolina stays fully clothed).

## Images (all fresh generations, Carolina blue/white/navy only, not recolors)

| # | File | What it is |
|---|---|---|
| (a) | `carolina-clotheds-full-jersey-front.webp` | Full jersey / uniform front — CAROLINA, navy 4, Carolina blue jersey + pants, white socks/cleats, blue helmet with magnolia decal |
| (b) | `carolina-clotheds-long-sleeve-alternate.webp` | Clothed long-sleeve alternate — CAROLINA, navy 7, navy pants, white helmet/blue facemask, white arm sleeves, magnolia on sleeve |
| (c) | `carolina-clotheds-accessories-set.webp` | Accessories set — helmet, pads, gloves, wristbands, wrist tape, knee-high socks, cleats, headband, elbow/knee pads |
| (c2) | `carolina-clotheds-accessories-set-expanded.webp` | **Expanded accessories set (scope expansion, Marquis Dec 6, 2026)** — everything in (c) PLUS belt, crossed harness straps, garter belt, lace garters, leg straps, arm straps, jewelry (necklaces, earrings, bracelet), lace lingerie-style pieces (bra + panties). Flat lay, no person. These are accessories, not game-kit pieces — the game kit stays clothed. |
| (d) | `carolina-clotheds-magnolia-themed-variant.webp` | Magnolia / Carolina classic themed alternate — white jersey, CAROLINA in blue, navy 12, big magnolia emblem, blue pants with magnolia side trim, magnolia socks + helmet decal |

Text check (visually verified): CAROLINA spelled correctly on (a) 4, (b) 7, (d) 12. No invented dates, no other team names, no real league marks. No text on the accessories images.

## Scope note (Marquis, Dec 6, 2026)

Belts, harnesses, garters, garter belts and leg straps, arm straps and all other types of women's accessories and clothing and lingerie and BDSM and goth and wrestling-like parts CAN be used, and jewelry too. This OVERRIDES the earlier 20-reference audit note that said "do NOT build belt/harness/jewellery for the game kit" — they are included as accessories in (c2). Carolina's game kit itself remains clothed / jersey-only.

## Alpha versions (`<name>-alpha.png`, trimmed, no square crop)

| Alpha file | Size | Status |
|---|---|---|
| `carolina-clotheds-full-jersey-front-alpha.png` | 650×1897 | Clean (u2net) |
| `carolina-clotheds-long-sleeve-alternate-alpha.png` | 718×2236 | Clean (u2net) |
| `carolina-clotheds-accessories-set-alpha.png` | 1808×1191 | Best effort — see note below |
| `carolina-clotheds-accessories-set-expanded-alpha.png` | 1649×1253 | Best effort — see note below |
| `carolina-clotheds-magnolia-themed-variant-alpha.png` | 348×1024 | Clean, but downscaled by rembg (source 1120×2240) |

**Alpha note — flat lays:** the standard u2net pass failed on the two white-on-white flat lays (white items on a white background: the original accessories alpha lost most items to near-invisible ghosts; the expanded u2net alpha lost the garter belt / bra / garters entirely and left a grey haze). The saved `-alpha.png` files for both accessories images were therefore redone with `isnet-general-use` + an alpha ramp (<30 → 0, 30–110 → 0–255) run one image per process. Result: all items present, background clean, but some white fabric stays partly translucent on a dark background — worst on the socks (expanded) and one sock + two knee-pad centers + one cleat patch (original). Lace pieces are sheer by nature. The full-colour `.webp` originals are unaffected and are the clean reference. A future re-shoot on a non-white background would fix the flat-lay alphas completely.

**Process note:** the first batch alpha run OOM-killed the VM process after 2 of 4 images (6 GB shared memory); the remaining alphas were run one image per fresh process, which worked.

## Not done / not written

- Nothing written to GitHub. No proprietary Steam / commercial assets pulled — all images are fresh generations.
- No 3D assets in this round (2D kit images + alphas only).
