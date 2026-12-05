# OUTFIT AUDIT — how many girls ship multiple attires in their source packages

Audited 2026-12-04. Question from the boss: of the ~198 girls in the library, how many
ship MULTIPLE distinct outfits in their source files (like Laura Matsuda: green
fighting kit + bikini + beach + sport + alternative sets + a nude body)?

## Headline numbers (197 library entries audited)

- **2+ distinct attires: 53 girls**
- **Exactly 1 attire: 128 girls**
- **0 attires in the package: 16 girls** (14 DAZ morph packs — nude-body
  characters with no clothing in the pack; Fernanda Alves — textures only, no mesh;
  Female Dark Esau — no clothing set evidenced in her converted file)
- **Nude body included: 96 girls** (61 from the first pass + 35 resolved 2026-12-04 — see NUDE_STATUS_VERDICTS.md; every former 'Not evidenced' / 'Not verified' row now carries a verdict)

## How this was counted (plain words)

- A 'distinct attire' = a separate wearable set in the maker's own package (its own
  meshes). Color/texture variants of the same set are noted but NOT counted as sets.
- Best evidence first: 90 Blender source files were opened and their outfit
  collections / clothing meshes read directly. Where a file was too big for this
  machine (Ayane, Eve, Karlach, Sindel blends) were first counted from the
  package's texture/file list; all such rows, and every 'Not evidenced' row,
  were resolved on 2026-12-04 by header parse / full-stream scan of the source
  files — see NUDE_STATUS_VERDICTS.md.
- GTA-format girls ship as fixed peds: 1 outfit each, except where the maker's own
  pack includes a nude version (strippers, Beach 02, MP Female's wardrobe).
- DAZ girls (RenderHub) are morph + skin packs: 0 outfits in the pack, and the nude
  body is the Genesis base figure the morph rides on.

## Girls with 2+ attires

| Girl | Attires | Attire sets (maker's own names) | Nude body in package? |
|---|---|---|---|
| Rosa Delgado | Many | MP Female component wardrobe: Bikini, Casual x7 variants, Dress, Lingerie, Swimsuit + MP DLC component sets (counts as many) | Yes — mpnaked / realnakedbody add-ons in her pack |
| Tifa Lockhart | 11 | FF Default, Pink Dress, Casual A, Casual B, Casual C, Bikini A, Swimsuit, Lingerie A, Lingerie B, Lingerie C, Christmas Dress (+ Extras straps suit) | Yes |
| Lara Croft | 9 | Desert Tanktop, Leather Jacket, Sinchi Chiqa Battle Dress, Sacra Umbra, Remnant Jacket, Expedition Jacket, Reimagined Antarctica, Shadow Runner, TR Misc (Rise texture part 2 source-missing) | Yes — G8F build: GP_Torso/GP_Torso_Back materials, gens torso textures (NUDE_STATUS_VERDICTS.md) |
| NiCo | 9 | Default, Deluxe, Dress, Lingerie, SciFi, Shirt, Sport, Training, Attack on Titan | Yes |
| Pharah | 9 | Zero Suit, Bodysuit, Bathing Suit, Bunnysuit, Elegant Dress, Gym, Office, Bikini, Lingerie (+ combat/sports/workout shorts variants) | Yes — GENS---vagina/labia/rectum/torso materials (NUDE_STATUS_VERDICTS.md) |
| Sombra | 9 | Default + 8 clothing-switch sets (8Bit, RD, AS, TM, SG, MF, ZHU, NS) | Yes — G9 gens: PP_Vagina morphs + GoldenPalaceG9 GP_Torso shells (NUDE_STATUS_VERDICTS.md) |
| Tina Armstrong | 9 | Default, Deluxe, School, Lingerie, Bikini, Nurse, Pirate, SciFi, Stardust | Yes |
| Aerith Gainsborough | 8 | Pink Dress, Sexy Dress, Lingerie, Leather Lingerie, Lingerie 2, Bikini, GymWear, HachiGirl | Yes |
| Jessie Rasberry | 8 | FF Default, Casual, Swimsuit, Bikini, Lingerie A, Lingerie B, Pajamas, Sport | Yes |
| Mila | 8 | Default, Deluxe, School, Lingerie, Ninja, Nurse, Pirate, Punk Rock, Swimsuit (Bunny + Witch collections present but marked Not Implemented) | Yes |
| Nina Williams | 8 | Battlesuit, Biker Suit, Casual, Gym, Intelligence Outfit, Lingerie, Swimsuit, T8 Swimsuit | Yes |
| Aloy | 7 | Zero Dawn Main, Casual, Nurse, Sport, Harem, Extras Short Dress, Extras Swimsuit | Yes |
| Honoka | 7 | Default, School, Shinovi Swimsuit, Bikini, Deluxe, Hip Hop, Ninja, SciFi (8 named groups; counted conservatively) | Yes |
| Symmetra | 7 | Default, Pink Lotus, Art Deco, Infernal Witch, Magician, Cobra Queen, Bikini | Yes — G9 gens morphs (PP_Vagina set) + Genitalia (NUDE_STATUS_VERDICTS.md) |
| Cassie Cage | 6 | MK11 Suits A/B/C + Uniform, Bodysuit, Bikini (3 variants), Cowgirl, DC set, Harley set | Yes — Gens_D/Gens_N images, CAS_SKIN_G set, body meshes (NUDE_STATUS_VERDICTS.md) |
| Christie | 6 | Gym, Gym 2, Rider, Ivy Armor, Skimpy Armor, Lingerie | Yes — body object 'Christie' with 'gens' material, gens.png (NUDE_STATUS_VERDICTS.md) |
| Millie | 6 | Default, Alt Jeans, Cowgirl, Nun, Witch, Winter (+ Comfy underwear) | Yes — MlillieGensFem material, GENS_Nipple_CM.png, G9 body (NUDE_STATUS_VERDICTS.md) |
| Sojourn | 6 | Chase, Commando, Formalwear, Cozy, Vigilante, OW2 (+ sports underwear) | Yes — explicit 'Sojourn_Nude_Body' mesh |
| Tsukushi | 6 | Sweatshirt set, Cute Casual, Bikini, Lingerie A, Lingerie B, Lingerie C (+ Be Ambitious, Nyao Bodysuit) | Yes |
| Ashley Graham | 5 | College/Default, Bikini, Lingerie A, Lingerie B, Pornstar B&W Bikini | Yes |
| Illari | 5 | Base Outfit, Pajama, Fearless, Poolside, Rocker | Yes — separate body meshes |
| Jade | 5 | MK11 set, Blush Bikini, Sporty Lingerie, Strip Outfit, Sport sets (CMB/SSS01) | Yes — G8F base body (Jade 8 MK11 Mesh), GP_Torso-1 (NUDE_STATUS_VERDICTS.md) |
| Jill Valentine | 5 | Classic, Original, RE1, Bunny, Bikini/Swimsuit extras | Yes |
| Kasumi | 5 | Default, School, Lingerie, Bikini, Extras Dress | Yes |
| Laura Matsuda | 5 | Original (green fighting kit), Bikini, Beach, Sport, Alternative (+ Extras pieces) | Yes — separate nude Body mesh |
| Mei | 5 | Default, Gym, Micro Bikini, Pajamas, Sexy Dress | Yes |
| Reina | 5 | P1 Default, Casual, Uniform/Gi, Swimsuit, Devil Armor | Yes |
| Android 18 | 4 | Outfit, Dress, Suit, Underwear | Yes |
| Chun-Li | 4 | Outfit Main, Lingerie, Lingerie 2, Swim Suit | Yes — G9 body, GP_Torso/GP_Torso_Back materials (NUDE_STATUS_VERDICTS.md) |
| Claire Redfield | 4 | Classic, Casual, Bikini, Lingerie (CK Undies) | Yes |
| Jacqui Briggs | 4 | HS Armor (default), Cruise Bikini, Hot Dress, Workout/Gym | Yes — JAC_SKIN_G gens set + body maps, nipple hooks (NUDE_STATUS_VERDICTS.md) |
| Master Raven | 4 | Main Outfit, Suit Outfit, Futuristic Outfit, Bikini Outfit | No — Tekken 7 rip; body only as outfit-integrated parts, no gens/nude material, mesh or texture in full inventory (NUDE_STATUS_VERDICTS.md) |
| Mercy | 4 | Classic Outfit, Ziegler Outfit, Lingerie, Swimsuit (numbered = color variants) | Yes |
| Nani Pelekai | 4+ | Mix-and-match pieces: 4+ tops (Pink Shirt, Blue Shirt, Tanktop, Croptop, bras) x bottoms (Pants, Shorts, Panties) | Yes — manifest notes NSFW version, nude YES |
| Brigitte | 3 | Armor set, Lesserafim Armor set, Bikini (+ hot shorts/bra pieces) | Yes |
| Cammy | 3 | Default Costume, Classic Costume, Extra Clothes (incl. Micro Bikini) | Yes |
| Eve | 3+ | Costume_14, Inner Suit, Sexy Bikini (texture sets; more costumes likely) | Yes — G8F: Golden Palace Gens Mesh + GoldenPalace_Genitalia_v2 (NUDE_STATUS_VERDICTS.md) |
| Mai Shiranui | 3 | Classic SNK dress (000), 'King' bartender set (001), Korean Style Custom (second ped) | Yes — bikini/nude layers underneath per build notes |
| Momiji | 3 | Default Bodysuit, Dark Prison A/B, Rise and Shine Blouse | Yes — G8F: Futalicious Genitalia + GoldenPalace GP_Torso shell (NUDE_STATUS_VERDICTS.md) |
| Shadowheart | 3 | BG Camp Outfit, Underwear, Lingerie | Yes |
| Sindel | 3 | Dress, Elexis Bikini, Suit (texture sets) | Yes — 'sindelnude' meshes + 'sindel_gens' material (NUDE_STATUS_VERDICTS.md) |
| Thrud | 3 | Cage Dress, Coquette Outfit, Sunny Bikini | Yes — Genitalia-1 material + GensMap set (NUDE_STATUS_VERDICTS.md) |
| Widowmaker | 3 | Widow Suit (3 color variants), Lingerie, Swimsuit | Yes |
| Ada Wong | 2 | Default Outfits, RE6 x Jill Outfit (per 'OUTFIT OPTIONS' sheet in pack) | Yes — Genesis 8 Female Mesh body, GP_Torso-1.001 (NUDE_STATUS_VERDICTS.md) |
| Gemma | 2 | Clothes 1, Clothes 2 | Yes — Genesis 9 Mesh body + Golden Growler G9 GP set (NUDE_STATUS_VERDICTS.md) |
| Marisa | 2 | Costume 1, Costume 2 | Yes |
| Menat | 2 | Outfit 1 (Cloth 01), Outfit 2 / Suit | Yes — Genitalia-1 material + GensMap set (NUDE_STATUS_VERDICTS.md) |
| Mythra | 2 | Default, Swimsuit | No — XC2 game model; body merged into outfit meshes, no body/gens entry in full inventory (NUDE_STATUS_VERDICTS.md) |
| Rachel | 2 | Angelic Bikini, GN Bodysuit | Yes — Rachel Mesh body (G8), GP_Torso material (NUDE_STATUS_VERDICTS.md) |
| Ronin | 2 | Vanilla Outfit, Custom Casual | No |
| Tanya | 2 | MK1 Default, Funkeira | Yes — Genitalia-1 material + GensMap set (NUDE_STATUS_VERDICTS.md) |
| Tzarina Katarin | 2 | Ice Outfit, Sexy Outfit | Yes — 'body_only' meshes + new_gens_V8 Genitalia material (NUDE_STATUS_VERDICTS.md) |
| Zarya | 2 | Armor Outfit, Leotard | Yes — separate 'Zarya Body' object, Genitalia material (NUDE_STATUS_VERDICTS.md) |

## Girls with exactly 1 attire

| Girl | Attire | Nude body in package? |
|---|---|---|
| 2B | Her dress (second file 2b_nude.blend is the nude version) | Yes — separate nude .blend in package |
| A2 | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Adriana Voss | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Adult Clementine | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Ahri | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Akali | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Alana Prescott | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Amanda | Her component ped outfit | Yes — component set on a nude body (manifest note) |
| Amber Sloane | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Ana Amari | OW2 Outfit | Yes |
| Ashley Reed | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Assumi | Single integrated outfit (separate collar/pads/stockings pieces) | Yes — Assumi_Gens / HumanF_Gens materials + gens textures (NUDE_STATUS_VERDICTS.md) |
| Ayane | Her default costume | Yes — 'Aya body base' + maker's Nude & Clean Bodies sets (NUDE_STATUS_VERDICTS.md) |
| Bambi Sorrel | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Bayonetta | Her suit | Yes — Genesis 8 Female Mesh body, GP_Torso-1 (NUDE_STATUS_VERDICTS.md) |
| Bianca Serrano | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Billie Sandoval | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Black Cat | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Black Widow | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Brenda 'Brick' Mason | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Britta Sorensen | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Caldreth | Her outfit (top/skirt/boots/panties, exposed variants) | Yes — separate nude DAZ body mesh in file |
| Candy Rourke | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Catwoman | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Cindy Aurum | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Cipher | Her outfit (bra + pants pieces) | No — VRChat avatar; undetailed base, no gens/nude material or texture in full inventory (NUDE_STATUS_VERDICTS.md) |
| Coral Reyes | Beach 02 outfit (pack holds a ready full-nude version folder) | Yes — full-nude version inside her own pack |
| Dana Whitaker | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Debbie Kowalski | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Destiny Starr | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Diamond Cole | Stripper 01 outfit (pack also holds the ready 'CSB - Nude' version) | Yes — nude version inside her own pack |
| Ebony Slater | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Estella Romano | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Evelynn | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Felicity Grant | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| FemHawke | Armor set (ClothesON/OFF belt variants) | Yes — SFM pack: dedicated Genitals.vmt, body model separate from armor (NUDE_STATUS_VERDICTS.md) |
| Female Draenei | Her gold outfit set | Yes — separate body meshes |
| Frankie Russo | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Frieren | Her dress set | Yes |
| Georgina Cheng | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Ginger Malloy | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Greta Lindqvist | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Harley Quinn | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Heather Blythe | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Heidi Brunner | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Hitomi | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Hsien-Ko | Her outfit | Yes — SFM pack: Genitals.vmt + variants (NUDE_STATUS_VERDICTS.md) |
| Huntress | Her Lite outfit (baked) + weapons | No |
| Ines Duarte | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Ingrid | Her outfit (+ ribbons/accessories) | No — Fire Emblem game models; Body/Skin/Face/Hair materials only, no genitals material (NUDE_STATUS_VERDICTS.md) |
| Ivy Valentine | SCVI Suit (+ 'Suit oRIGINAL' variant) | Yes |
| Janet Pruitt | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Jinx | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Jiyingying | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Joanie Krell | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Julia Chang | Her default costume | Yes — 'Julia Body' meshes, Julia Genitals/Anus materials (NUDE_STATUS_VERDICTS.md) |
| Julie | Her outfit (RAW port) | No |
| Junker Queen | Her outfit | Yes — Genitalia-1.001 material + GensMap set (NUDE_STATUS_VERDICTS.md) |
| Juno Park | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Juri Han | Her outfit | Yes — Genesis 8 Female Mesh body, GP_Torso-1 (NUDE_STATUS_VERDICTS.md) |
| Kai'Sa | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Kainé | Dress (+ panty) | Yes — Genesis 8 Female Mesh body, GP_Torso-1 (NUDE_STATUS_VERDICTS.md) |
| Karlach | Barbarian set | Yes — DAZ Genesis 8 body build |
| Kayla Frost | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Keisha Freeman | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Kelsey Ward | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Kerry McIntosh | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Kira Volkov | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Lady Dimitrescu | Dress (+ bra) | Yes |
| Latonya Pierce | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Lena Fischer | Tourist outfit (face-only head texture in source) | No — recorded: no nude torso texture |
| Lexi Lane | StripperLite outfit (00Nude01/00Nude02 outfit entries in pack) | Yes — nude outfit entries in her pack |
| Lilith (Borderlands) | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Lilith (Diablo REWORK) | Her REWORK outfit (+ toe-claws add-on file) | Yes — BODY_FINAL mesh, Genitalia-1 material; archive holds G8F GensMap set (NUDE_STATUS_VERDICTS.md) |
| Lilith (Diablo v2.0) | Her gown/loincloth/top set | Yes |
| Liz Marano | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Malevola | Shorts + T-shirt set | Yes |
| Marla Eddings | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Maryann | Her ped outfit | Yes — 4096 nude body atlas in pack (manifest note) |
| Maude Ellery | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Megan Doyle | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Mercedes Kane | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Midna | Imp-form clothes set; Twili form clothes set (two forms in one package) | Yes — separate body meshes both forms |
| Mileena | Her MKX outfit | Yes — separate MileenaX_body mesh, MileenaX_torso material (NUDE_STATUS_VERDICTS.md) |
| Miranda | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Monica Hale | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Morrigan | Her collar/shirt set | Yes — Genesis 8 Female Mesh body, GP_Torso-1 (NUDE_STATUS_VERDICTS.md) |
| Nadia Petrova | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Natasha Ferro | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Nualia | Seduce skirt set (panties / bare variants) | Variant — 'bare' version of her set |
| Paloma Duarte (Day of the Dead Baker) | Day of the Dead dress (GLB) | No |
| Pippa Novak | Her low-poly outfit (baked into model) | No |
| Poison Ivy | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Poppy Mich | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Priya Raman | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Psylocke | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Raven (itch) | Soldier outfit (baked) | No |
| Rochelle Vance | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Romy Castellano | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Roxy Delane | Bartender outfit (face + lace top only in source) | No — recorded in source audit: no nude body texture |
| Ruby Hart | Stripper 02 outfit (pack holds full-nude + half-nude meshes) | Yes — nude meshes inside her own pack |
| Sadie Larkin | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Sana Iqbal | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Savera + Tamira (Gerudo Pack) | Gerudo outfit (armor parts) — pack holds 2 girls, 1 set each | No — Zelda NPC game rip; only body is Skin_Body__Mt_Skin under cloth; zero nude/gens hits in full scan (NUDE_STATUS_VERDICTS.md) |
| Scarlet | FF VII Standard dress set | Yes |
| Scarlett Vane | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Selene (Underworld) | Catsuit + corset set (gloves/holsters pieces) | No — rides on external V3 base figure, not in pack |
| Seori | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Seraphine | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Shanice Boyd | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| She-Hulk | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Sofia Herrera | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Sophia Lin | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Storm | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Summer Brooks | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Tanya Whitfield | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Tara Vale | Topless 01 stock outfit | Topless by design (stock ped) |
| Tasha Greer | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Tiffany Cross | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Tonya Reese | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Vanessa Cruz | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Vivienne Ashford | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Winnie Callahan | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Wonder Woman | Her ped outfit (a Blender-format copy also on disk) | No |
| Wren Halloway | Her outfit (single texture set) | No |
| Yennefer | 10+ outfit sets in the blend (Arenaria Lace, Bondage, Classic, DLC, Destiny, Elementa, Fire Mage, Lilac Lace, Luxury, Modesty, Mystique) | Yes — G8.1 body (Yen-Body materials) under the outfit sets (NUDE_STATUS_VERDICTS.md) |
| Yor Forger | Her single fixed ped outfit (texture color variants only, not separate sets) | No |
| Zoe Lindgren | Her single fixed ped outfit (texture color variants only, not separate sets) | No |

## Girls with 0 attires in the package

| Girl | What the package holds | Nude body? |
|---|---|---|
| Ayame | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Beatrice | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Chloe | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Clemence | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Donna Ricci | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Eliana | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Emmy Kessler | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Female Dark Esau (Shesau) | No clothing set evidenced in her converted blend (body + tail only) | Yes — SFM pack is an NSFW nude-body model ('Boinsfw' materials folder); no clothing in pack (NUDE_STATUS_VERDICTS.md) |
| Fernanda Alves | None — download is a texture set only, no mesh exists in it | n/a — no mesh |
| Laura Venn | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Luna | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Sarah | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Selene (HXD) | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Victoria | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Vixen | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |
| Yasmin | None in package — character morph + skin materials only (G8/G9 versions are format variants, not attires) | Yes — Genesis base figure body (pack is a nude-body character by design) |

## Notes and honest gaps

- Laura Matsuda's own count, from her source file: 5 sets (Original green kit,
  Bikini, Beach, Sport, Alternative) + a separate nude body mesh.
- Counts for the SmutBase/Mustard-style Blender girls come from the maker's own
  outfit collections inside each .blend — these are the strongest rows in the table.
- RESOLVED 2026-12-04: every row that said 'Not evidenced' or 'Not verified'
  now carries a YES/NO verdict with the proof named in NUDE_STATUS_VERDICTS.md
  (header parses and full-stream scans of the source files; Karlach via the
  chunk-reassembly method recorded in SOURCE_CHUNKS_MANIFEST.md).
- Mila's Bunny and Witch collections exist in her file but the maker marked them
  'Not Implemented' — not counted.
- The Gerudo Pack entry is one library row holding 2 girls (Savera + Tamira),
  1 attire each.
- Julia Chang's manifest file in the library is empty (0 bytes), but her
  on-disk blend was header-parsed directly for the verdict pass (see
  NUDE_STATUS_VERDICTS.md).
