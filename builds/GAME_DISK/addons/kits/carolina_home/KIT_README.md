# Carolina Clothed's — Home Kit (Batch 2, 2026-12-03)

Slot: **d** in the league kit install order (batch 1: a = Atlanta Alphas, b = HellHounds).

## Files (install-shaped, FiveM stream layout)
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_d_uni.ytd` — home basketball jersey texture, recolored from the owned white master (female variant i of Basketball_Jersey_Pack_1.1). BC3/DXT5 2048×2048, 600202 bytes, SHA-256 5719adaee58496d84fd6f7dede3ff9d1cd08ac7c04b15840925dfeeaf5dd0204. System segment byte-identical to the master; only the graphics segment was re-encoded. Round-trip verified in production run 1: decoded mean abs diff vs target recolor < 6.0 (DXT recompression noise only).
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_006_u.ydd` — the pack's own jersey mesh (copied unchanged). SHA-256 0b337db77008a34aebe7f9b9e6274cf6f0cb4a736c69edea3e70e8793859f9d7 (same mesh as batch 1).
- **No bikini file — Carolina Clothed's team rule:** the (b) layer is a full-coverage swim set + team pajamas, NO nude/bikini layer (UNIFORM_WARDROBE.md). No one-piece/full-coverage swimsuit mesh exists in the owned bikini pack (tops + accessories only), so the full-coverage swim set is recorded MISSING in ASSET_GAPS.md — not substituted with the bikini.

## Colors (from UNIFORM_WARDROBE.md)
- Jersey body: `#4B9CD3` — fabric sample after build (RGB): [71.9, 153.7, 206.2]
- Numbers/letters: `#FFFFFF` · Trim: `#13294B`

## Previews
- `preview_carolina_home_jersey.png` — the decoded home jersey texture.

## Decal placement
- `preview_carolina_home_decal_placement.png` — mock showing the team's approved PRIMARY alpha logo (`logos/carolina_primary_alpha.png`, clean alpha cutout per logos/ALPHA_LOG.md) composited at the batch-1 placement: texture x 1360–1690, **y 300–630** (front chest, clears the wordmark). The final decal pass composites it into the .ytd the same way.

## Honest caveats (same as batch 1)
- The master texture's baked placeholder art (Clippers-style "Los Angeles" script, player name "LEONARD", number 2, Nike/NBA marks) is still in the texture. The decal/art pass replaces it with the team wordmark + per-girl names/numbers. Per-girl names/numbers wait on the boss's stats decisions.
- Away / Alternate / Throwback / Color Rush / Special variants (UNIFORMS_FULL.md — 144 designs league-wide) are BUILDABLE from these same masters with this same pipeline — not yet produced; recorded in ASSET_GAPS.md.
- Football-cut kits: the owned master is a basketball-cut jersey. Football variants are spec-only until a football master texture is sourced (ASSET_GAPS.md).
