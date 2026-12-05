# Salem Witches — Home Kit (Batch 2, 2026-12-03)

Slot: **g** in the league kit install order (batch 1: a = Atlanta Alphas, b = HellHounds).

## Files (install-shaped, FiveM stream layout)
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_g_uni.ytd` — home basketball jersey texture, recolored from the owned white master (female variant i of Basketball_Jersey_Pack_1.1). BC3/DXT5 2048×2048, 100659 bytes, SHA-256 9495ed636dc455ea2d66e7020ce7f216ee23a6eb2ff855111f72a72eb5826413. System segment byte-identical to the master; only the graphics segment was re-encoded. Round-trip verified in production run 1: decoded mean abs diff vs target recolor < 6.0 (DXT recompression noise only).
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_006_u.ydd` — the pack's own jersey mesh (copied unchanged). SHA-256 0b337db77008a34aebe7f9b9e6274cf6f0cb4a736c69edea3e70e8793859f9d7 (same mesh as batch 1).
- `stream/mp_f_freemode_01_female_freemode_business/jbib_diff_000_g_uni.ytd` — bikini base texture (layer b), recolored from the owned gray floral master (business jbib_000 variant d). BC1/DXT1 2048×2048 with a regenerated 10-level mip chain, 1203690 bytes, SHA-256 0bd6d18dc24039c7a63dfa9b7268f62df74850c889f70e13bc2991595f535abf. Round-trip verified in production run 1: decoded mean abs diff < 6.0 (BC1 recompression noise only).
- `stream/mp_f_freemode_01_female_freemode_business/jbib_000_u.ydd` — the pack's own bikini-top mesh (copied unchanged). SHA-256 836b54d97383b34d5fbc7939f014fb8b94b2dd777c312974c67f7e604ebcdbd2 (same mesh as batch 1).

## Colors (from UNIFORM_WARDROBE.md)
- Jersey body: `#0D0D0D` — fabric sample after build (RGB): [8.0, 11.4, 8.0]
- Numbers/letters: `#EDE6D6` · Trim: `#6E2FA0`
- Bikini body: `#0D0D0D` · Bikini accent (floral highlights): `#6E2FA0` — accent sample after build (RGB): [98.0, 40.0, 140.1]

## Previews
- `preview_salem_home_jersey.png` — the decoded home jersey texture.
- `preview_salem_home_bikini_base.png` — the decoded bikini base texture.

## Decal placement
- `preview_salem_home_decal_placement.png` — mock showing the team's approved PRIMARY alpha logo (`logos/salem_primary_alpha.png`, clean alpha cutout per logos/ALPHA_LOG.md) composited at the batch-1 placement: texture x 1360–1690, **y 300–630** (front chest, clears the wordmark). The final decal pass composites it into the .ytd the same way.

## Honest caveats (same as batch 1)
- The master texture's baked placeholder art (Clippers-style "Los Angeles" script, player name "LEONARD", number 2, Nike/NBA marks) is still in the texture. The decal/art pass replaces it with the team wordmark + per-girl names/numbers. Per-girl names/numbers wait on the boss's stats decisions.
- Away / Alternate / Throwback / Color Rush / Special variants (UNIFORMS_FULL.md — 144 designs league-wide) are BUILDABLE from these same masters with this same pipeline — not yet produced; recorded in ASSET_GAPS.md.
- Football-cut kits: the owned master is a basketball-cut jersey. Football variants are spec-only until a football master texture is sourced (ASSET_GAPS.md).
