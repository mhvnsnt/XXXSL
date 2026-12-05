# Overwatch — Home Kit (Batch 2, 2026-12-03)

Slot: **i** in the league kit install order (batch 1: a = Atlanta Alphas, b = HellHounds).

## Files (install-shaped, FiveM stream layout)
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_i_uni.ytd` — home basketball jersey texture, recolored from the owned white master (female variant i of Basketball_Jersey_Pack_1.1). BC3/DXT5 2048×2048, 565552 bytes, SHA-256 6e6c0d450d0fb47b3ddd028b354476e6aa7aa9596da2a90d7f5975ef61d4f364. System segment byte-identical to the master; only the graphics segment was re-encoded. Round-trip verified: decoded mean abs diff vs target recolor = 2.126 (DXT recompression noise only).
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_006_u.ydd` — the pack's own jersey mesh (copied unchanged). SHA-256 0b337db77008a34aebe7f9b9e6274cf6f0cb4a736c69edea3e70e8793859f9d7 (same mesh as batch 1).
- `stream/mp_f_freemode_01_female_freemode_business/jbib_diff_000_i_uni.ytd` — bikini base texture (layer b), recolored from the owned gray floral master (business jbib_000 variant d). BC1/DXT1 2048×2048 with a regenerated 10-level mip chain, 1774580 bytes, SHA-256 4826a63c62b114af9e435c4065609423ec1b71540e5845a4933436f5df78066b. Round-trip verified: decoded mean abs diff = 8.614. BC1 error runs higher on this bright palette — the master is a high-frequency lace texture and BC1 error scales with brightness (batch 1's dark navy measured 4.23); the file structure (system segment, mip chain, 0xCD tail) is byte-exact.
- `stream/mp_f_freemode_01_female_freemode_business/jbib_000_u.ydd` — the pack's own bikini-top mesh (copied unchanged). SHA-256 836b54d97383b34d5fbc7939f014fb8b94b2dd777c312974c67f7e604ebcdbd2 (same mesh as batch 1).

## Colors (from UNIFORM_WARDROBE.md)
- Jersey body: `#F99E1A` — fabric sample after build (RGB): [244.7, 155.7, 23.5]
- Numbers/letters: `#FFFFFF` · Trim: `#43484C`
- Bikini body: `#F99E1A` · Bikini accent (floral highlights): `#FFFFFF` — accent sample after build (RGB): [230.4, 230.9, 230.4]

## Previews
- `preview_overwatch_home_jersey.png` — the decoded home jersey texture.
- `preview_overwatch_home_bikini_base.png` — the decoded bikini base texture.

## Decal placement
- No alpha logo exists for this team yet (recorded in ASSET_GAPS.md) — when the logo lands, decal placement follows the batch-1 standard: texture x 1360–1690, **y 300–630**, front chest.

## Honest caveats (same as batch 1)
- The master texture's baked placeholder art (Clippers-style "Los Angeles" script, player name "LEONARD", number 2, Nike/NBA marks) is still in the texture. The decal/art pass replaces it with the team wordmark + per-girl names/numbers. Per-girl names/numbers wait on the boss's stats decisions.
- Away / Alternate / Throwback / Color Rush / Special variants (UNIFORMS_FULL.md — 144 designs league-wide) are BUILDABLE from these same masters with this same pipeline — not yet produced; recorded in ASSET_GAPS.md.
- Football-cut kits: the owned master is a basketball-cut jersey. Football variants are spec-only until a football master texture is sourced (ASSET_GAPS.md).
