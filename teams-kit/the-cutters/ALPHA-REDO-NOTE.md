# Alpha redo — Dec 6, 2026

All 5 alphas in this folder were redone and REPLACED (old alphas backed up at `/tmp/alpha-backup-20261206/`).

- `cutters-full-jersey-front-alpha.png` — u2net + dark-bg guard, 775x652, 66.0% solid / 1.1% haze (was 5.5% haze). Black-slab background gone from the middle band; all kit solid. Two soft grey cast-shadow remnants (behind gloves/tape rolls right side; under left shoulder pad). PASS.
- `cutters-crop-top-alpha.png` — u2net, 790x621, 44.8% solid / 1.5% haze (was 18.0% haze). No slab; small semi patches on left sleeve/shoulder. PASS.
- `cutters-accessories-set-alpha.png` — merge of u2net + isnet, 945x655, 48.9% solid / 1.9% haze (was 23.2% haze). Pads solid (merge filled them). PASS.
- `cutters-accessories-expanded-alpha.png` — isnet, 986x673, 43.9% solid / 4.5% haze (was 19.5% haze). Helmet, pads, gloves, harness, lace pieces, bralette, bottoms, fishnet sleeves all solid. PASS.
- `cutters-vampire-themed-variant-alpha.png` — gamma-brightened isnet (gamma 0.45), 880x663, 50.8% solid / 1.9% haze (was 6.2% haze). Socks/cleats/jersey/wings/pads recovered. Gloves and black bottoms still mottled/semi. STILL WEAK — needs a further pass if Marquis wants it perfect.

Black-on-black needed the dark-bg local-field guard (models hallucinate the dark backdrop as foreground) and gamma brightening for pieces the models rate ~0. All verified on magenta checkerboard. Nothing written to GitHub.

## Hand-masked pass — Dec 6, 2026 (morning)
- `cutters-vampire-themed-variant-alpha.png` — region fill (5x5 close x3 + fill-holes) on the black bottoms and both gloves, plus a hand polygon for the right sock's lower half. Solid 50.8% -> 53.5%. Bottoms now read as a solid black triangle; right sock now solid down to the cleats. Original pre-handmask alpha backed up at `workspace/xxxsl/teams-kit/alpha-backup-20261206-handmask/`. Still not perfect: glove fingertips still speckled, and the pre-existing black slab around the cleats (bottom-right) was not touched.
