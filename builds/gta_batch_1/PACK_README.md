# GTA Batch 1 — Verify + Pack Notes

Checked 2026-12-03. Every archive in `downloads/` was opened and listed
(full lists are in the `listings/` folder next to this file).
The originals in `downloads/` were NOT touched. The only things unpacked
are the two physics donors, in `physics_donors/` next to this file.

Nothing here is installed into any game. This file says what each thing
is and the exact shape to install it on the boss's PC when the time comes.

## Word key (plain)

- `.ydd` = the body / clothes shape (the mesh)
- `.yft` = the skeleton the shape hangs on
- `.ymt` = the ped's info card (name, what parts she has, what expression set she uses)
- `.ytd` = the pictures painted on the shape (textures)
- `.yed` = expression file — for these mods this is also where the jiggle physics values live
- `.ycd` = animation clips
- `.rpf` = a packed game folder (OpenIV opens these)
- A **full ped** = ydd + yft + ymt + ytd, one whole girl
- **Replace** = uses a stock girl's name, so as-is it swaps her out
- **Add-on** = has its own new name and its own dlc pack, adds a new girl

## House rules that matter for this batch

1. Always install into the `mods\` folder with OpenIV. Never edit the
   real game files.
2. League rule is ADD, never replace. Anything marked **Replace** below
   must be renamed and repacked as a new add-on girl before it goes on a
   league model. As-is it would swap out a stock girl.
3. Two archives (New_Strippers_v2, CustomAnims) are new-style RAR files.
   7-Zip cannot unpack parts of them. WinRAR or `unrar` can. On the PC,
   just use WinRAR for those two.

---

## The 26 items

### Girls (full peds)

**1. New_Stripper.zip — FULL PED ×2, Replace, works as-is (as a replace)**
Two complete girls: `csb_stripper_02` and `s_f_y_stripper_02`, each with
ydd + yft + ymt + ytd. Install shape: OpenIV, replace the same-named
files where the game keeps those peds (mods folder copy). To use for the
league: rename + repack as add-ons first (house rule 2).

**2. KDA_ALL_OUT_Peds.rar — FULL PED ×5, loose files, NEEDS BUILDING**
Five complete girls: Ahri, Akali, Evelynn, Kaisa, Seraphine — each has
ydd + yft + ymt + ytd. BUT the folder name says "Add-On Ped" and there is
NO dlc pack inside: no `dlc.rpf`, no `peds.meta`, no `content.xml`.
Loose files alone do nothing in game. Needs building: pack them into an
add-on dlc (one `dlcpacks\kdaallout\dlc.rpf` with a `peds.meta` listing
all five, plus a `dlclist.xml` line) or load them with the AddonPeds mod.
The 22 JPGs in `Pre\` are just preview screenshots.

**3. Better_Hooker_V2_GTAinside.rar — FULL PED, Replace, works as-is**
Complete `s_f_y_hooker_01` (ydd + yft + ytd; no ymt — she keeps the
stock info card, that is normal). Two copies of the same girl inside:
the main folder and a "Hooker for x64v" folder (the ytd is a little
different). Pick ONE. Install shape: replace `s_f_y_hooker_01` files in
the mods folder (patchday3ng.rpf or x64v componentpeds — the maker's
readme says use the x64v copy for the x64v path).

**4. Prettier_Hooker_V2.zip — FULL PED (part), Replace, works as-is with a warning**
`s_f_y_hooker_01.ydd` (new shape) + `s_f_y_hooker_01.ytd` (new face/skin).
No yft — she uses the stock skeleton, fine for a replace.
⚠️ It also ships a full `peds.ymt` (2.4 MB — that is the WHOLE game's
ped info file, not just hers). Do NOT install that file as-is; it would
overwrite every ped's info and can break other mods. Safe way: install
only the ydd + ytd (path in its readme: patchday3ng.rpf), or merge just
the hooker_01 entry out of its peds.ymt with CodeWalker later.

**5. Michael_To_Hooker.zip — FULL PED, protagonist Replace, works as-is**
A full model swap that turns Michael (`player_zero`) into a hooker-style
girl: player_zero.yft + ymt + a whole wardrobe of component ydd/ytd
(head, hair, uppr, lowr, accs). Extras inside: optional female walk
animations (`move_p_m_zero.ycd`), a leg-fix expression file
(`p_m_zero.yed`), better-makeup textures, better hairstyles.
Install shape (from its own instructions): empty the player_zero folder
inside `x64v.rpf\models\cdimages\streamedpeds_players.rpf`, drop its
files in, rebuild, then delete player_zero leftovers in mppatchesng,
patchday3ng and patchday4ng. Offline only. This is a story-mode toy,
not a league girl — she is Michael's slot, not a new ped.

**6. Female_Paramedic_FiveM.rar — FULL PED, Replace, works as-is**
Complete `s_f_y_scrubs_01` (ydd + yft + ymt + ytd) — the paramedic /
scrubs girl with a new look. The name says FiveM but there is NO FiveM
pack inside (no fxmanifest, no stream folder) — just four loose files
with the stock name. SP: replace the stock scrubs ped files. FiveM:
drop the four files into any resource's `stream\` folder — the names
are already right for streaming.

**7. Fat_Peds_Pack_PateModeler.zip — FULL PED ×4, FiveM-ready, ⚠️ ALL MALE**
A real FiveM resource: `pate-peds2025\` with `fxmanifest.lua` and a
`stream\` folder. Four fat ped edits: `s_m_y_garbage`,
`s_m_y_sheriff_01`, `u_m_m_partytarget`, `u_m_m_streetart_01`.
⚠️ All four are MEN. There are no girls in this pack. Its value for the
league is the fat body shapes: every file also has a CodeWalker `.xml`
twin (ydd.xml, yft.xml, ymt.xml, ytd.xml), so the shapes can be opened
in Sollumz/Blender and studied or reused as heavy-body donors.
Install shape (FiveM): copy the `pate-peds2025` folder into the server
`resources\` folder and add `ensure pate-peds2025`. SP: the four are
stock-name replaces.

### Physics donors (see the big section below)

**8. Ig_Janet_Physics_Nivinha.7z — FULL PED + PHYSICS DONOR, Replace**
Complete modded `ig_janet` + her stock backup + 4 expression files +
a bonus animation file. Details below.

**9. Ped_Bikerchic_Physics_v1.0.7z — FULL PED + PHYSICS DONOR, Replace**
**10. Ped_Bikerchic_Physics_v1.1.7z — same girl, 3 jiggle strengths**
Complete `u_f_y_bikerchic` + expression file(s). Details below.

### Clothes for MP Female (Rosa's wardrobe system)

All of these are component clothes: they only work on the MP Female body
(`mp_f_freemode_01`). SP install shape for all of them: OpenIV, put the
files in the same clothing stream the readme names (most live in a dlc
clothing pack under `mods\update\x64\dlcpacks\...`), or pack them into
our own add-on clothing dlc. FiveM shape: files go in a resource
`stream\` folder; FiveM names look like `mp_f_freemode_01^jbib_014_u.ydd`.

**11. Basketball_Jersey_Pack_1.1.rar — CLOTHING, works as-is, one name fix**
One female jersey mesh (`jbib_006_u.ydd`) + 9 female jersey textures
(a–i) for the `mp_f_lowrider_02` clothing pack, plus the same 9 textures
for the male body (male mesh not included — men are not our problem).
The maker says "FiveM Ready" and the textures use FiveM names.
⚠️ The mesh file name is missing its `^`: it is saved as
`mp_f_freemode_01_mp_f_lowrider_02jbib_006_u.ydd` but its own textures
are named `..._02^jbib_diff_006_...`. On the install copy, rename the
mesh to `mp_f_freemode_01_mp_f_lowrider_02^jbib_006_u.ydd`.
This is the base kit for Rosa's first test fit.

**12. Cheerleader_Outfit_Jazlyn13.zip — CLOTHING, works as-is**
Skirt (`accs_000_u.ydd`) + top (`jbib_019_u.ydd`), each with 26 texture
colorways (a–z). The 26 colorways are why this pack is the proof for
the recolor route: one mesh, 26 looks. For the Jersey Cheerleaders we
recolor copies of these textures pink.

**13. Cheerleader_ViperCouture.rar — CLOTHING, works as-is, FiveM names**
Top mesh `jbib_014_u.ydd` + 8 colorways (a–h) + one heist top piece
(`uppr_041_r.ydd` + 1 texture). Files already carry FiveM stream names
(`mp_f_freemode_01^...`). For SP, strip the `mp_f_freemode_01^` front
off the names and put them in the matching clothing stream.

**14. Weazel_News_Clothing.zip — CLOTHING, works as-is**
Five reporter tops (`jbib_000` to `jbib_004` meshes, 2 textures each)
for the female body — and the same five for the male body (unused by
us, harmless). This is the announcer kit.

**15. Gymnastic_MP_Female_Aurora.rar — CLOTHING + BODY PARTS, Replace, works as-is**
Top (`jbib_000_u.ydd` + 1 texture) and leggings (`lowr_004_r.ydd` +
1 texture), plus a high-poly upper-body part (`uppr_015_r.ydd`) the
maker built bigger, with "breasts physics" per the readme — the physics
claim rides on that body mesh itself; there is no separate physics file.
Also a Menyoo outfit file (`Gyms Outfit.xml`).
⚠️ No texture file for the uppr_015 body part — it paints with the
ped's own skin texture, which is normal for body parts, but check her
skin matches when she is first built.
Exact install paths are in its readme: top + leggings go to
`mods\update\x64\dlcpacks\mpapartment\dlc.rpf\x64\models\cdimages\mpapt01.rpf\mp_f_freemode_01_female_apt01\`,
the upper body goes to
`mods\update\x64\dlcpacks\mpheist\dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\`.
It REPLACES those stock MP Female parts — back up first (its readme
says the same).

**16. Recolored_Lingerie_MP_Female.zip — CLOTHING, works as-is**
The big lingerie set (207 files). Two halves:
- Bra recolors: TEXTURE-ONLY — 26 colorways each for the `accs_002` and
  `jbib_002` bra slots. No mesh; they repaint a bra already in the game.
- Panties, stockings, tops, shoes: meshes included (`lowr_000`,
  `lowr_001`, `jbib_000`, `jbib_001`, `accs_000`, `accs_001`,
  `feet_000`) with full colorway sets (up to 26 each).

**17. Tip_Garter_MP_Female.zip — CLOTHING (accessory), FiveM-ready + SP**
One garter accessory (`teef` slot) + 2 textures. Ships BOTH ways:
a ready FiveM resource (folder `ShelbysTipGarter` with `__resource.lua`
and `stream\` — drop it in `resources\` and `ensure ShelbysTipGarter`)
and a Single Player set (`teef_001_u.ydd` + texture for the clothing
stream).

**18. Tracksuit_Adidas_MP_Female.rar — TEXTURE-ONLY, works as-is**
**19. Sports_Tracksuit_MP_Female.rar — TEXTURE-ONLY, works as-is**
Recolor paints only: 4 top textures + 4 pants textures each (plus
backups of the stock paints). No meshes — they repaint tracksuit
clothes already in the game (Adidas = `jbib_024` top; Sports =
`jbib_002` top; both use `lowr_000` pants). Coach kits. Install: replace
the same-named .ytd files where the game keeps MP Female clothes
(OpenIV search finds them), or pack into our clothing dlc.

### Texture-only packs (new paint for stock girls — no new bodies)

All install the same way: OpenIV, replace the same-named `.ytd` in the
mods folder. Every one includes a backup of the stock paint.

**20. Barmaids.rar — TEXTURE-ONLY** ⚠️ name vs contents
Three paint variants (`#1`, `#2`, `#3`) of `s_f_y_bartender_01.ytd` +
backup. Despite the name there are NO barmaid models — paint only.

**21. New_Hookers.rar — TEXTURE-ONLY** ⚠️ name vs contents
One repainted `s_f_y_hooker_03.ytd` + backup. No model. Its install.txt
points at `mppatchesng.rpf`.

**22. New_Strippers_v2.rar — TEXTURE-ONLY** ⚠️ name vs contents
V2 = one repainted `s_f_y_stripper_01.ytd` (mppatchesng path).
Inside it sits a nested `v1.rar` = one repainted
`s_f_y_stripper_02.ytd` (patchday3ng path). Plus backups.
No models anywhere in it. (Also one of the two RAR files 7-Zip cannot
fully unpack — use WinRAR.)

**23. More_Textures_for_Hookers.rar — TEXTURE-ONLY, works as-is**
Big new paints for hooker_01, hooker_02 and hooker_03 (5–7 MB ytds)
plus tiny .ymt info files (~1 KB each — variation settings, not models).
Ships three install flavours — pick ONE: `patchday3ng`, `mppatchesng`,
or `X64v (optional)`.

**24. Hooker_3_Enhanced_Texture.zip — TEXTURE-ONLY, works as-is**
One enhanced `s_f_y_hooker_03.ytd` (5 MB). Honest name. Readme gives
both homes for the file (mppatchesng.rpf or componentpeds_s_f_y.rpf).

### Map / venue

**25. MLO_Rooftop_Eclipse_Tower.zip — MAP/MLO, ready add-on packs**
Four `dlc.rpf` packs inside: ENHANCED rooftop (85.6 MB) + garage
(16.7 MB), and LEGACY rooftop (67.8 MB) + garage (16.7 MB), plus two
Menyoo teleport files (ROOFTOP.xml, ROOFTOP_PNJ.xml).
Install shape: pick ONE edition pair (ENHANCED = GTA V Enhanced,
LEGACY = the normal game). Copy each dlc.rpf into its own folder:
`mods\update\x64\dlcpacks\rooftop\dlc.rpf` and
`mods\update\x64\dlcpacks\garage\dlc.rpf`, then add both to
`dlclist.xml` (`<Item>dlcpacks:/rooftop/</Item>` and
`<Item>dlcpacks:/garage/</Item>`). Menyoo files go in the Menyoo
`Spooner\` folder for the teleport spots. FiveM: the same two dlc.rpf
packs stream as a map resource (the listing says SP + FiveM).
This is the rooftop court venue.

### Animations

**26. CustomAnims_Addon.rar — ANIM FRAMEWORK (empty shell), works as-is**
One tiny `dlc.rpf` (2.5 KB) in a `customanims\` folder. Inside are only
`content.xml` + `setup2.xml` registering empty animation dictionary
slots (clip_amb@ / clip_mp_ names). There are NO animation clips in it.
It is the well-known CustomAnims container: a dlc pack named
`customanims` that other animation mods drop their `.ycd` files into.
Install shape: `mods\update\x64\dlcpacks\customanims\dlc.rpf` + a
`dlclist.xml` line (`<Item>dlcpacks:/customanims/</Item>`). Useful
later when we add league animations — the clips themselves come from
other packs (Janet's bonus `janettoy@anim.ycd` is one such clip file).

---

## Physics donors — exactly which files carry the physics

Unpacked copies live in `physics_donors/` next to this file.
Originals untouched.

### Bikerchic (the clean one — physics is ONE file)

Checked by comparing the two versions byte for byte:

- The model files are IDENTICAL in v1.0 and v1.1 — same md5 for
  `u_f_y_bikerchic.ydd`, `.yft`, `.ymt`, `.ytd`. The girl did not change.
- The ONLY difference is the `.yed`:
  - v1.0: one `s_f_y_shop_mid.yed` (9,492 bytes)
  - v1.1: three `s_f_y_shop_mid.yed` — LowJiggle (9,480),
    MedJiggle (9,478), HardJiggle (9,451). Pick one strength.
- **So for Bikerchic, the jiggle physics lives 100% in
  `s_f_y_shop_mid.yed`.** Nothing else carries it.
- Why that name: Bikerchic's info card (ymt) points her at the
  `s_f_y_shop_mid` expression set, so replacing that one .yed gives her
  the physics. Side effect to know: the real stock `s_f_y_shop_mid`
  girl uses the same set, so she would jiggle too.
- Install paths (from the maker's own notes):
  - Model → `mods\update\x64\dlcpacks\mppatchesng\dlc.rpf\x64\models\cdimages\mppatches.rpf\`
  - YED → `mods\update\update.rpf\x64\patch\anim\expressions.rpf\`
- **How we reuse it on league girls later:** a league girl gets this
  physics by (a) pointing her ymt at an expression set whose .yed
  carries these values, or (b) copying the values into her own set's
  .yed with CodeWalker. The donor file to keep is
  `physics_donors/bikerchic_v1.1/BikerChic/yed/<strength>/s_f_y_shop_mid.yed`.

### Janet (the full-job one — physics is spread over the whole ped)

Every modded file differs from the stock backup she ships
(`BackUpOriginalJanei\`), checked by hash:

- `ig_janet.yft` — skeleton: 18,800 bytes vs stock 13,853. Bigger =
  extra bones added for the moving parts. **Physics carrier #1.**
- `ig_janet.ydd` — body mesh: 10,053,614 bytes vs stock 483,783. The
  new body, painted in weights onto those extra bones. **Physics
  carrier #2** (no matching yft = no jiggle; the pair travels together).
- `ig_janet.ymt` — info card: 942 vs stock 914 bytes. Small change,
  part of the setup. **Carrier #3 (minor).**
- Four `.yed` expression files she replaces in the shared expression
  packs: `ambient.yed` (37,372) + `transvestite.yed` (25,807) go to
  `mods\update\update.rpf\x64\patch\anim\expressions.rpf\`;
  `default.yed` (16,751) + `multiplayer.yed` (8,943) go to
  `mods\x64c.rpf\anim\expressions.rpf\`. **Physics carrier #4.**
  ⚠️ These four are SHARED files — replacing them changes every ped
  that uses those expression sets, not just Janet.
- Her ped files install to
  `mods\x64e.rpf\models\cdimages\componentpeds_ig.rpf\` (replace).
- Bonus, not physics: `janettoy@anim.ycd` (animation clips) and a
  Menyoo file `Janet.xml`.
- **How we reuse it later:** Janet's route is the heavy one — her
  skeleton + mesh pair is the donor. A league girl built on Janet's
  skeleton (same yft) with weights painted like Janet's ydd gets her
  movement. The four shared .yed files should NOT be copied blindly
  into the league build; take them only if a league girl is set up to
  use those same expression sets.

---

## Flags — read before building

1. **Fat_Peds_Pack is all male.** 4 men, 0 girls. Keep only as fat-shape
   reference / Sollumz material (it has .xml twins for every file).
2. **Three "new girl" names are paint only:** Barmaids, New_Hookers,
   New_Strippers_v2 contain no models at all — only .ytd repaints of
   stock girls (plus backups). Fine as crowd/NPC paint, not new girls.
3. **KDA says "Add-On" but has no dlc pack.** Five loose full peds.
   Needs a peds.meta + dlc.rpf build before any of them appears in game.
4. **Prettier_Hooker_V2 ships a whole-game peds.ymt.** Do not install
   that file whole. ydd + ytd only, or merge its hooker_01 entry.
5. **Replace-type girls** (house rule: league is add-only): New_Stripper
   ×2, Better_Hooker_V2, Prettier_Hooker_V2, Female_Paramedic, Janet,
   Bikerchic, Michael_To_Hooker, and the 4 fat peds all use stock names.
   Each must be renamed/repacked as an add-on before league use.
6. **Janet's 4 .yed files are shared system files** — they change other
   peds too. Bikerchic's .yed has the same side effect on the real
   s_f_y_shop_mid. Plan for it; don't install blind.
7. **Basketball jersey mesh file name is missing its `^`** — rename on
   the install copy (see item 11).
8. **Gymnastic uppr_015 body part has no texture of its own** — normal
   for body parts (uses skin paint), but check skin match at first build.
9. **CustomAnims is an empty container** — no clips inside. It only
   becomes useful when .ycd clips are added.
10. **Weazel News and the Jersey Pack include male clothes too** —
    unused halves, harmless.
11. **Two RARs need WinRAR/unrar** (New_Strippers_v2, CustomAnims) —
    7-Zip lists them but cannot unpack every file inside.
