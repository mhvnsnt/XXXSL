# Kit Batches 1 + 2 — README (all 12 teams' home kits)

Real uniform textures for the league, built 2026-12-03 from owned files only.
Design spec for every team's full wardrobe: `../../UNIFORM_WARDROBE.md`. Full kit matrix: `../../UNIFORMS_FULL.md`. Gap audit: `../../ASSET_GAPS.md`.

## What's here

| Folder | Kit | Status |
|---|---|---|
| `ateam_home/` | Atlanta Alphas — HOME basketball set + bikini base layer (batch 1, slot a) | Textures produced + verified |
| `hellhounds_home/` | HellHounds — HOME basketball set + bikini base layer (batch 1, slot b) | Textures produced + verified |
| `mythics_home/` | Sleepy Hollow Mythics — HOME set + bikini base (batch 2, slot c) | Textures produced + verified |
| `carolina_home/` | Carolina Clothed's — HOME set, **jersey only** (batch 2, slot d) | Texture produced + verified |
| `cutters_home/` | The Cutters — HOME set + bikini base (batch 2, slot e) | Textures produced + verified |
| `goths_home/` | Portland Goths — HOME set + bikini base (batch 2, slot f) | Textures produced + verified |
| `salem_home/` | Salem Witches — HOME set + bikini base (batch 2, slot g) | Textures produced + verified |
| `jersey_home/` | Jersey Cheerleaders — HOME set + bikini base (batch 2, slot h) | Textures produced + verified |
| `overwatch_home/` | Overwatch — HOME set + bikini base (batch 2, slot i) | Textures produced + verified |
| `doa_home/` | DOA — HOME set + bikini base (batch 2, slot j) | Textures produced + verified |
| `residentevil_home/` | Resident Evil — HOME set + bikini base (batch 2, slot k) | Textures produced + verified |
| `fighting_home/` | Fighting-Game — HOME set + bikini base (batch 2, slot l) | Textures produced + verified |

Each kit folder has its own `KIT_README.md` with the file-by-file breakdown.

**Carolina Clothed's has NO bikini file — team rule** (full-coverage swim set + pajamas instead; no one-piece swim mesh exists in the owned packs, so that set is MISSING, recorded in ASSET_GAPS.md — never substituted with the bikini).

## Batch 2 method (2026-12-03, asset-completion job)

Same pipeline as batch 1, rebuilt as a scriptable RSC7 codec: the .ytd is a 16-byte header + a raw-deflate stream that decompresses to an 8,192-byte system segment + a 4,194,304-byte graphics segment. Batch 2 kept the **system segment byte-identical** to each master and re-encoded only the graphics segment (jersey BC3/DXT5 level-0 only, like the master; bikini BC1/DXT1 with the full 10-level mip chain regenerated + the master's 0xCD padding tail). The batch-1 files were used as the validation reference: decoding them with this codec reproduces their shipped previews (mean abs diff 2.68 jersey / 4.23 bikini — DXT noise only), and the batch-1 recolor mapping was reverse-engineered from master→output pixel pairs before any new team was produced.

**Batch 2 verification (every file):** re-decompress → system segment byte-identical → decode → mean abs diff vs the target recolor: jerseys 2.1–2.5; bikinis 2.9–9.4 (BC1 error scales with palette brightness on the high-frequency lace master; batch 1's dark navy was 4.23). Fabric and accent color samples land on each team's UNIFORM_WARDROBE colors. Mesh .ydd files are byte-identical copies of the pack meshes — SHA-256 matches batch 1 exactly (jersey mesh 0b337db7…, bikini mesh 836b54d9…).

**Decal mocks:** the 6 batch-2 teams that have an approved alpha logo (Mythics, Carolina, Cutters, Goths, Salem, Jersey) have a `preview_<team>_decal_placement.png` with the PRIMARY logo composited at the batch-1 placement (x 1360–1690, y 300–630). Overwatch, DOA, Resident Evil and Fighting-Game have **no logo yet** — recorded in ASSET_GAPS.md.

All 12 kit folders are also staged on the game disk: `builds/GAME_DISK/addons/kits/`.

## How they were made (pipeline)

- **Jerseys:** recolored from the owned Basketball Jersey Pack 1.1 **white master** (female variant `i`) — luminance-preserving segmentation: white fabric → team body color, dark lettering/numbers → team numbers color, saturated trim stripes → team trim color. Re-encoded as DXT5 at the original 2048×2048, same size, original RSC7 header preserved byte-for-byte. No mips — same as the source master.
- **Bikini base layers:** recolored from the owned MP Female Bikini Pack **gray floral master** (business set, variant `d`) — fabric → team color, brightest floral pattern → team accent (gold / bone). Re-encoded as DXT1 2048×2048 with the full mip chain regenerated.
- Everything was built on **copies**. The original downloads in `downloads/` are untouched.
- **Verification:** every produced `.ytd` re-opens as a valid RSC7, decompresses, and decodes back to the intended team colors (fabric/trim/number sample checks passed); every preview PNG opens in PIL and was eyeballed.

## Known placeholder (read before judging the look)

The jersey master ships with baked-in chest art (a script wordmark, a player name, and league/brand marks from the original NBA-style design). Batch 1 is the **color pass** — the art is still the master's placeholder and gets replaced by each team's own wordmark + badge in the decal/art pass. Placement for that pass is specified in each kit's README (HellHounds skeleton-dog placement is mocked up in `hellhounds_home/preview_hellhounds_decal_placement.png`).

## Install shape

Files sit in FiveM stream layout: `stream/<clothing folder>/<files>`. Drop a kit's `stream/` contents into the league clothing resource (or merge both kits — they use different texture slots, `_a` = Atlanta Alphas, `_b` = HellHounds, so they coexist in one DLC/resource). Clothing folder names are the game's own MP Female folders, unchanged from the source packs.

## Checksums (SHA-256, stream files)

```
0df630dc04a108de6375e82c665292d9e282eb374e81342796132510e265d4ce  ateam_home/.../mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_a_uni.ytd
0958826b0c2fd016899122b7e9de8d25866f78a30170227a1fde33ea0c1dece7  ateam_home/.../jbib_diff_000_a_uni.ytd
8805c4a45be729d5ccf1de4e2235980c2ac4cbfc69c6eafeb209a5578671d875  hellhounds_home/.../mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_b_uni.ytd
858905609c3de62c25b5161c32969b7a376c6fb635dc06e130b6fe760de01049  hellhounds_home/.../jbib_diff_000_b_uni.ytd
0b337db77008a34aebe7f9b9e6274cf6f0cb4a736c69edea3e70e8793859f9d7  both kits — jersey mesh .ydd (copy of the pack's mesh, '^' restored in the name)
836b54d97383b34d5fbc7939f014fb8b94b2dd777c312974c67f7e604ebcdbd2  both kits — bikini mesh .ydd (copy of the pack's mesh)
```
