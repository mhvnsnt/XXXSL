# Alpha redo — Dec 6, 2026

All 5 alphas in this folder were redone and REPLACED (old alphas backed up at `/tmp/alpha-backup-20261206/`).

- `media-generation-portland-goths-full-jersey-0-*-alpha.png` — gamma-brightened isnet (gamma 0.45) + fill-all-enclosed-holes, 737x679, 43.5% solid / 2.9% haze (was 9.2% haze). Black slab gone; shoulder pads + all 4 knee pads solid; jersey/helmet/socks/cleats/gloves solid. PASS.
- `media-generation-portland-goths-crop-top-0-*-alpha.png` — triple merge (u2net + isnet + brightened isnet), 928x652, 51.1% solid / 2.3% haze (was 38.4% haze). Shirt, bottoms, sock, cleats, gloves, pads solid. Minor: left sleeve speckles, glove fingers slightly mottled. PASS.
- `media-generation-portland-goths-accessories-0-*-alpha.png` — double merge (isnet + brightened isnet, NO u2net — u2net reintroduces the black slab), 972x667, 46.8% solid / 3.4% haze (was 9.2% haze). No slab; helmet/pads/gloves/cleats/knee pads solid. Black knee-high sock + black arm sleeve are only fragments (their prints remain) — both models lose flat black fabric on a black background. STILL WEAK — needs a further pass if Marquis wants it perfect.
- `media-generation-portland-goths-accessories-str-0-*-alpha.png` — isnet at 1536px, 1536x1024, 28.6% solid / 7.3% haze (was 27.1% haze). Harness, bralette, lace collar, garter belt, choker, belts all solid; thin straps present. Highest residual haze of the set (thin straps/jewelry on dark bg) but visually clean. PASS with caveat.
- `media-generation-portland-goths-themed-variant-0-*-alpha.png` — triple merge (u2net + isnet + brightened isnet), 1004x649, 53.7% solid / 2.2% haze (was 23.6% haze). Jersey with raven wings, pads, gloves, cleats, bottoms, sock, arm sleeve all solid. PASS.

Black-on-black needed the dark-bg local-field guard, gamma brightening for pieces the models rate ~0, fill-all-enclosed-holes for flat black pad interiors, and merging (u2net slabs, isnet loses black fabric — the combination recovers both). All verified on magenta checkerboard. Nothing written to GitHub.

## Hand-masked pass — Dec 6, 2026 (morning)
- `media-generation-portland-goths-accessories-0-*-alpha.png` — hand polygons (feathered) for the black knee-high sock, black arm sleeve, black headband and grey GOTHS wristband, anchored on the items' own purple prints in the alpha's RGB (stripe + raven). Solid 46.8% -> 55.7%. All four items were entirely missing from the alpha and now read as solid kit on magenta checkerboard. Original pre-handmask alpha backed up at `workspace/xxxsl/teams-kit/alpha-backup-20261206-handmask/`. Pre-existing black-slab remnants around the helmet, gloves and cleats were not touched.
