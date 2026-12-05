# UNKNOWN AUDIT — the 34 girls whose nude status was UNKNOWN, settled from the files

Audit date: 2026-12-03. Method: every girl's own archive in `downloads/` was
opened READ-ONLY (originals untouched; all work on extracted copies in a
scratch folder). For each GTA ped, the .ytd texture dictionary was decoded
and the actual diffuse textures were viewed: component inventories
(uppr/lowr/head drawable counts), the uppr/lowr outfit atlases, and — the
decisive check — the head-slot texture, because these Nivinha remeshes store
the whole body's skin in one atlas.

## The key discovery

Most of these remeshes are built on the maker's **nude body**: her
`head_diff_000` texture is not a face texture — it is a full nude-body skin
atlas (bare torso with nipples, navel, pubic detail, legs, with the face
painted in one corner), verified at full resolution on SCDressy, Cop 01 and
Business 03, and in full-size single-texture views for Baywatch, Beach 01
(a_f_y_beach_01), BevHills 03 and Vinewood 03. A girl whose own .ytd carries
that atlas has a nude body in her own files — her outfits (uniforms, dresses,
corsets in the uppr/lowr slots) are separate pieces layered over it.
**Verdict rule applied:** nude body atlas or a nude/topless texture in her
own files = YES; full ped set with only garment textures and a real
face-only head texture = BUILD (nude after the MP Female / component build,
per the project rule — so NO stays 0).

## Result — new totals

- **YES: 63 → 89** (+26)
- **BUILD: 40 → 47** (+7)
- **NO: 0** (unchanged)
- **UNKNOWN: 34 → 1** (only the Brazilian Mestizo Girl remains)
- Total owned unchanged: **137**

## Per-girl verdicts (34)

### DAZ — 1
| Girl | Verdict | Evidence (one line) |
|---|---|---|
| Clemence | BUILD | Her own readme in Clemence-Versatile-Base-G9.zip: a "Versatile Base" morph layer applied to another character — no figure/skin of her own; she takes the nude state of the owned G9 girl she is applied to (Yasmin/Victoria/Chloe G9 are YES). |

### Nivinha modded stock peds — 13
| Girl | Verdict | Evidence (one line) |
|---|---|---|
| Amanda (Wonderful Amanda) | YES | Her uppr component textures (000/001/006) paint a bare torso with nipples — the component set is built on a nude body; lowr_000 is skin + a red thong. |
| Hooker 02 | YES (topless) | uppr_diff_002 is a bare-chest texture with nipples (top pulled down); lowr variants stay clothed, so full nude still uses the build for the lower body. |
| Hooker 03 | YES | Her head_diff_000 is the maker's nude body atlas (bare torso, dark-skin variant); her uppr/lowr garment atlases sit on top of it. |
| SCDressy | YES | head_diff_000 verified at full size: bare torso with nipples + navel in her own .ytd; flag/leopard outfits are separate uppr pieces. |
| Bartender 01 | BUILD | Head texture is a real face-only texture and her only uppr is a black lace top (lowr variants are bare legs) — no nude body texture in her files. |
| Maid (s_f_m_maid_01) | YES | Her lowr_000 atlas (all 3 colour variants) is a full nude-body atlas — bare chest with nipples, face and skin regions — with the maid uniform as uppr components on top. |
| Georgina Cheng | YES | head_diff_000 clearly shows the nude body atlas (bare torso + legs); her 4 uppr variants are all garments over it. |
| Maryann | YES | Her 4096×4096 head_diff_000 is the nude body atlas (torso + legs layout); the "PROlaps" sports kit is a separate outfit atlas. |
| Bride (ig_bride + csb_bride) | YES | Both bride sets carry the nude body atlas in the head slot (4096×4096); the wedding dress is the uppr piece over it. |
| Miranda | YES | head_diff_000 carries the nude body atlas layout; jeans/jacket are separate outfit atlases. |
| Cop 01 | YES | head_diff_000 verified at full size: bare torso with nipples under the police uniform pieces. |
| Ranger 01 | YES | head_diff_000 carries the nude body atlas layout; the ranger uniform is a separate uppr atlas. |
| Tourist 02 | BUILD | Head texture is a real face/eye/teeth atlas (no body atlas); uppr/lowr are outfit atlases (jeans set, black top, frilled top) over bare-leg lowr variants — no nude torso texture. |

### Batch 7 — 1
| Girl | Verdict | Evidence (one line) |
|---|---|---|
| Brazilian Mestizo Girl | **UNKNOWN (stays)** | Her zip holds only a texture set (a_f_y_tourist_01.ytd: head/hair/uppr — Brazil tee + shorts outfit atlases, no nude texture) and no mesh of her own; MODEL NEEDED.txt says she rides on an external base ped ("Mai Shiranui Custom"). What settles it: identifying that base ped and checking ITS files — her status follows the base. |

### Ped Collection 2022 Part 01 — 9
| Girl | Verdict | Evidence (one line) |
|---|---|---|
| Business 03 | YES | head_diff_000 verified at full size: bare torso with nipples + navel in her own .ytd; business outfits are separate atlases. |
| Business 04 | YES | head_diff_000 carries the nude body atlas layout (torso + detail regions + face inset); suits/shirts are separate pieces. |
| Hipster 03 | YES | head_diff_000 carries the nude body atlas layout; lace/yellow/white garments are separate atlases. |
| Kerry McIntosh | YES | head_diff_000 carries the nude body atlas layout; red dress/floral pieces are separate atlases. |
| Tonya | BUILD | Head texture is a face/teeth atlas with no body layout; her atlases are denim shorts + skin legs — no nude torso texture. |
| FemBarber | YES | head_diff_000 carries the nude body atlas layout; jeans/tees are separate atlases. |
| Hooker 01 | YES | head_diff_000 carries the nude body atlas layout; corset/denim/pink outfits are separate uppr pieces. |
| Biker Chic | YES | head_diff_000 carries the nude body atlas layout (incl. her spider tattoo); leather outfit is a separate atlas. |
| Poppy Mich (2 sets, 1 girl) | YES | Both sets' head_diff_000 carry the nude body atlas layout; the black/purple outfits are separate pieces. |

### Ped Collection 2021 — 10
The 2021 archive's 12 sets: Topless 01 (= Tara Vale, §3 of the count,
already YES), the 2 named UNKNOWNs, 1 BevHills girl already counted BUILD,
and 8 unnamed UNKNOWNs — now named from the archive's own folder names.
| Girl (archive set name) | Verdict | Evidence (one line) |
|---|---|---|
| Tourist 01 | BUILD | No body atlas in her .ytd (big textures are outfit atlases only: floral top, denim skirt/shorts, plaid corset); lowr is skin legs — no nude torso texture. |
| Baywatch | YES | head_diff_000 (2048×2048) viewed full-size is a complete nude body atlas — bare torso with nipples, legs, anatomy, face; the red swimsuit is a separate uppr piece. |
| Beach 01 (AFM-Beach01, a_f_m_beach_01) | YES | Her lowr atlas is the nude body layout (bare torso with nipple, navel); denim shorts are the uppr piece. |
| BevHills (AFM-Bevhills01, a_f_m_bevhills_01) | YES | Her lowr atlas is the same nude body layout; jeans/palm-print pieces are separate atlases. |
| Beach 01 (AFY-Beach01, a_f_y_beach_01) | YES | head_diff_000 (2048×4096) viewed full-size is the full nude body atlas (bare torso, anatomy detail, face, watch/jewellery). NOTE: a second set of Summer Brooks' ped — she is counted as a collection girl here per the count file's frame, not merged into §3. |
| BevHills 01 (AFY-Bevhills01, a_f_y_bevhills_01) | YES | Her lowr atlas is the nude body layout (bare torso with nipple); leopard/zebra outfits are separate atlases. |
| Hipster 04 (AFY-Hipster04) | BUILD | No body atlas in her .ytd (only big texture is a hand texture); uppr/lowr are garment atlases (tropical pants, ornate fabric, chain jewellery). |
| Vinewood 03 (AFY-VineWood03) | YES | head_diff_000 (2048×4096) viewed full-size is the full nude body atlas, same family as BevHills 03. |
| Bartender set (SFY-Bartentder) | BUILD | Same ped as §4's Bartender 01 (s_f_y_bartender_01) in collection packaging: real face-only head texture, lace top only — no nude body texture. |
| Hooker 02 set (SFY-Hooker02) | YES (topless) | Same ped as §4's Hooker 02 (s_f_y_hooker_02): bare-chest uppr_diff_002 with nipples in her files. |

## Flags for the parent (NOT moved — outside the 34)

1. **The one BevHills girl already counted BUILD in §10** (exact set not
   recorded): all three BevHills sets in the 2021 archive (a_f_m_bevhills_01,
   a_f_y_bevhills_01, a_f_y_bevhills_03) carry the nude body atlas, so
   whichever set she is, her own files say YES. Reclassifying her would make
   the totals YES 90 / BUILD 46.
2. **The five named BUILD girls of Ped Collection 2022** (Business 01,
   Business 02, Hipster 01, Tennis 01, Vinewood 01): their head_diff_000
   textures show the same nude body atlas layout as the girls moved to YES
   above. They were already counted BUILD before this audit, so they were
   left in place — but the same evidence standard would move them too.
3. **Count-frame note:** the 2021 archive's SFY-Bartentder / SFY-Hooker02
   sets are the same peds as §4's Bartender 01 / Hooker 02 in collection
   packaging. The count file's existing frame counts them inside the 2021
   collection's 11 girls (and §4 separately), so they were kept in both
   places to keep the total at 137; the parent may want to merge them the
   way the 2022 SCDressy/Hooker 03 duplicates were handled.
