# Portland Goths — Home Kit (Batch 2, 2026-12-03)

Slot: **f** in the league kit install order (batch 1: a = Atlanta Alphas, b = HellHounds).

## Files (install-shaped, FiveM stream layout)
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_f_uni.ytd` — home basketball jersey texture, recolored from the owned white master (female variant i of Basketball_Jersey_Pack_1.1). BC3/DXT5 2048×2048, 98252 bytes, SHA-256 66b144caab1072912774cf0c8323edb4593cb48cafdc07ca7fd324c8a2fcddea. System segment byte-identical to the master; only the graphics segment was re-encoded. Round-trip verified in production run 1: decoded mean abs diff vs target recolor < 6.0 (DXT recompression noise only).
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_006_u.ydd` — the pack's own jersey mesh (copied unchanged). SHA-256 0b337db77008a34aebe7f9b9e6274cf6f0cb4a736c69edea3e70e8793859f9d7 (same mesh as batch 1).
- `stream/mp_f_freemode_01_female_freemode_business/jbib_diff_000_f_uni.ytd` — bikini base texture (layer b), recolored from the owned gray floral master (business jbib_000 variant d). BC1/DXT1 2048×2048 with a regenerated 10-level mip chain, 1272339 bytes, SHA-256 821240418ce9032b5932a0e747604660d5ede40a25d0de3294151ab3b21302b7. Round-trip verified in production run 1: decoded mean abs diff < 6.0 (BC1 recompression noise only).
- `stream/mp_f_freemode_01_female_freemode_business/jbib_000_u.ydd` — the pack's own bikini-top mesh (copied unchanged). SHA-256 836b54d97383b34d5fbc7939f014fb8b94b2dd777c312974c67f7e604ebcdbd2 (same mesh as batch 1).

## Colors (from UNIFORM_WARDROBE.md)
- Jersey body: `#111111` — fabric sample after build (RGB): [14.8, 15.4, 14.8]
- Numbers/letters: `#C3A6E8` · Trim: `#9B9B9B`
- Bikini body: `#111111` · Bikini accent (floral highlights): `#C3A6E8` — accent sample after build (RGB): [172.9, 149.6, 206.3]

## Previews
- `preview_goths_home_jersey.png` — the decoded home jersey texture.
- `preview_goths_home_bikini_base.png` — the decoded bikini base texture.

## Decal placement
- `preview_goths_home_decal_placement.png` — mock showing the team's approved PRIMARY alpha logo (`logos/portland_goths_alpha.png`, clean alpha cutout per logos/ALPHA_LOG.md) composited at the batch-1 placement: texture x 1360–1690, **y 300–630** (front chest, clears the wordmark). The final decal pass composites it into the .ytd the same way.

## Honest caveats (same as batch 1)
- The master texture's baked placeholder art (Clippers-style "Los Angeles" script, player name "LEONARD", number 2, Nike/NBA marks) is still in the texture. The decal/art pass replaces it with the team wordmark + per-girl names/numbers. Per-girl names/numbers wait on the boss's stats decisions.
- Away / Alternate / Throwback / Color Rush / Special variants (UNIFORMS_FULL.md — 144 designs league-wide) are BUILDABLE from these same masters with this same pipeline — not yet produced; recorded in ASSET_GAPS.md.
- Football-cut kits: the owned master is a basketball-cut jersey. Football variants are spec-only until a football master texture is sourced (ASSET_GAPS.md).
