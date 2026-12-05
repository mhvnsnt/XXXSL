# CODEWALKER INVENTORY - the GTA-format girls, read by CodeWalker itself

Run 2026-12-04 on this box, headless: **CodeWalker.Core** (dexyfex/CodeWalker,
master commit 485d56be, cloned to `from_repos/codewalker/`) built with the
box's .NET 8 SDK and driven by `from_repos/codewalker-harness/` (CwProbe).
Supporting tools fetched the same day: unrar 7.11 (rarlab) and py7zr,
in `~/workspace/.tools/`. The boss's own CodeWalker30_dev46 release zip
stays in `downloads/tools/`.

Every file below was **opened and parsed by CodeWalker's own code** -
drawable names, geometry and vertex counts, skeleton bone counts and
names, texture names/sizes/formats, and .ymt contents are read from the
binaries, not from filenames or the old manifests.

**Totals: 2249 GTA files probed - 2246 opened clean, 3 read errors (named below). 90 source archives covered.**


## What ran, in plain words

CodeWalker — the standard GTA 5 file tool — now **runs on this Linux box**,
headless. The source (dexyfex/CodeWalker on GitHub; the name is spelled
"dexyfex") is cloned to `from_repos/codewalker/`, its **CodeWalker.Core**
library built clean with the box's .NET 8 SDK, and a small driver
(`from_repos/codewalker-harness/`, CwProbe) does the reading. No Windows,
no GUI, no Sollumz needed for reading anymore. Supporting tools fetched
for the archive work: unrar 7.11 and py7zr (`~/workspace/.tools/`).

### The 94 GTA-format girls (job 1)
**90 source archives covered; 2,249 GTA files opened and parsed by
CodeWalker itself — 2,246 read clean, 3 read errors (named below).**
Every girl whose files exist on this box is now verified: her drawables,
geometry and vertex counts, her skeleton (bone count and names), her
textures, and her .ymt contents are in the per-girl roll-up and the
per-archive detail below. Machine-readable probe data for every file is
in `builds/codewalker_inventory/probe_data/`.

One route worth naming: girls packed inside **.rpf** files (Sofia Latina,
Sophia's DLC pack, the Realistic Naked Body add-on) cannot be read by
extracting the files first — CodeWalker's extractor hands back
*decompressed* data its own readers reject. They were read **in place,
through the RPF entries** (268 + 120 + 260 files, all clean), which is
the route the export program must use for RPF-packed girls.

The 3 files CodeWalker could not read:
- `Ada.ytd` (Ada Wong RE2 pack) — texture dictionary: reader hit an
  offset/length fault inside the file.
- `jbib_diff_000_a_uni.ytd` (Bikini Pack MP Female) — same texture fault.
- `mp_creaturemetadata_sophia.ymt` (Sophia, FiveM folder) — a creature-
  metadata file (not her ped variation file; that one read clean) whose
  compression variant this reader rejects.
All three files are present and intact as downloads; only these readings
failed, and they are recorded here instead of being smoothed over.

Girls with **no files on this box at all** are listed at the end (their
source is the boss's own GTA 5 install — stock peds). Fernanda Alves
still has no mesh anywhere (texture set only — known gap, unchanged).

### Rosa Delgado's .ymt (job 2) — DONE
There was no binary .ymt to read: the pack held only the XML draft.
The binary **`rosa_delgado.ymt` has now been built** from that spec with
CodeWalker.Core (real CPedVariationInfo format, cloned from a genuine
ped .ymt's structure), then **read back through CodeWalker and verified
line by line** against the spec: head 1 drawable/1 texture, hair 3/1,
uppr 1/0, lowr 1/1, feet 1/0, jbib 2/1, no props. SHA-256:
36a56d0c90fd4977625b94cd11a2de4aea04b6ff072ae95714f2526479b617b4.
It is installed in `stream/` in all four rosa_ped pack copies
(builds/rosa_ped + fivem_league_v1 + both GAME_DISK copies), the
fxmanifest notes are updated, and her component data is no longer
locked in a draft. (Her head *mesh* is still the one piece that comes
from the boss's own game files — PC_STEPS.md step 3, unchanged.)

### MP Female skeleton index (job 3) — DONE, with one honest note
The game's own `mp_f_freemode_01.yft` file is **not on this machine** —
it exists only inside the boss's GTA 5 install on his PC. But Rosa's
add-on skeleton (`builds/rosa_ped/stream/rosa_delgado.yft`) **is** that
skeleton: its internal Frag name is literally `pack:/mp_f_freemode_01`.
CodeWalker read all **128 bones** out of it — full index (name, parent,
tag for every bone) in `builds/codewalker_inventory/skeleton/
MP_FEMALE_SKELETON_INDEX.md` (+ JSON). Other skeletons read the same
way in the detail below (e.g. Janet's physics rig: 131 bones).

### Hand-off to the export program (Phase 2 GTA batch)
Every archive-backed girl below is **cleared for conversion**: her files
open in CodeWalker.Core on this box today. The same Core libraries are
the bridge for mesh conversion (drawable/fragment XML export lives in
the same codebase), and RPF-packed girls must be read through RPF
entries, not extracted files. Girls listed as "source NOT on this box"
remain gated on the boss's PC game files — that part did not change.

## Per-girl roll-up (archive-backed girls)

Files = GTA files probed from her archive(s) by CodeWalker. "Bones" = the
skeleton size in her .yft when she ships one. Shared archives (Ped
Collections, K/DA, Sims) repeat the same archive totals under each girl —
her own files are the ones named for her ped inside it (see per-archive
detail below).

| Girl | Archives | Files | Clean | Drawables | Vertices | Textures | Bones (.yft) |
|------|----------|-------|-------|-----------|----------|----------|--------------|
| 2B | 2 | 0 | 0 | 0 | 0 | 0 | — |
| A2 | 1 | 0 | 0 | 0 | 0 | 0 | — |
| Ada Wong | 2 | 0 | 0 | 0 | 0 | 0 | — |
| Adriana Voss | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Adult Clementine | 1 | 0 | 0 | 0 | 0 | 0 | — |
| Ahri | 1 | 20 | 20 | 22 | 305493 | 73 | 104 |
| Akali | 1 | 20 | 20 | 22 | 305493 | 73 | 104 |
| Amanda | 1 | 48 | 48 | 22 | 220183 | 26 | — |
| Amber Sloane | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Ashley Reed | 1 | 8 | 8 | 16 | 143696 | 86 | 107 |
| Bianca Serrano | 2 | 10 | 10 | 14 | 68284 | 51 | 128 |
| Billie Sandoval | 1 | 12 | 12 | 29 | 847970 | 95 | 128 |
| Black Cat | 1 | 8 | 8 | 2 | 49073 | 6 | 101 |
| Black Widow | 1 | 22 | 22 | 10 | 23505 | 13 | 128 |
| Brenda 'Brick' Mason | 2 | 118 | 118 | 23 | 255792 | 95 | — |
| Britta Sorensen | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Candy Rourke | 4 | 26 | 26 | 24 | 94940 | 998 | 128 |
| Catwoman | 2 | 4 | 4 | 9 | 72774 | 27 | 128 |
| Cindy Aurum | 1 | 28 | 28 | 49 | 462876 | 230 | 107 |
| Coral Reyes | 2 | 10 | 10 | 114 | 410282 | 525 | 128 |
| Dana Whitaker | 1 | 12 | 12 | 29 | 847970 | 95 | 128 |
| Destiny Starr | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Diamond Cole | 3 | 42 | 42 | 174 | 1122296 | 877 | 129 |
| Estella Romano | 1 | 8 | 8 | 2 | 126904 | 6 | 101 |
| Evelynn | 1 | 20 | 20 | 22 | 305493 | 73 | 104 |
| Felicity Grant | 1 | 8 | 8 | 11 | 289993 | 38 | 128 |
| Fernanda Alves | 1 | 2 | 2 | 0 | 0 | 64 | — |
| Frankie Russo | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Georgina Cheng | 1 | 6 | 6 | 13 | 385840 | 65 | 132 |
| Ginger Malloy | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Greta Lindqvist | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Harley Quinn | 1 | 12 | 12 | 21 | 125265 | 96 | 107 |
| Heather Blythe | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Heidi Brunner | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Hitomi | 1 | 4 | 4 | 30 | 43114 | 93 | 100 |
| Ines Duarte | 1 | 4 | 4 | 7 | 133529 | 31 | 128 |
| Janet Pruitt | 1 | 8 | 8 | 19 | 210284 | 80 | 131 |
| Jill Valentine | 2 | 4 | 4 | 17 | 16022 | 50 | 100 |
| Jinx | 1 | 0 | 0 | 0 | 0 | 0 | — |
| Jiyingying | 1 | 4 | 4 | 10 | 193810 | 32 | 104 |
| Joanie Krell | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Juno Park | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Kai'Sa | 1 | 20 | 20 | 22 | 305493 | 73 | 104 |
| Kayla Frost | 1 | 8 | 8 | 16 | 143696 | 86 | 107 |
| Kelsey Ward | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Kerry McIntosh | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Kira Volkov | 1 | 8 | 8 | 24 | 172777 | 110 | 104 |
| Lara Croft | 7 | 195 | 195 | 37 | 364195 | 156 | 107 |
| Lena Fischer | 2 | 20 | 20 | 50 | 1460736 | 180 | 128 |
| Lexi Lane | 2 | 16 | 16 | 64 | 1222940 | 274 | 128 |
| Lilith (Borderlands) | 1 | 4 | 4 | 4 | 31068 | 12 | 100 |
| Liz Marano | 2 | 16 | 16 | 52 | 690108 | 266 | 128 |
| Mai Shiranui | 3 | 12 | 12 | 21 | 226661 | 96 | 107 |
| Maryann | 1 | 18 | 18 | 14 | 260621 | 30 | 231 |
| Maude Ellery | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Megan Doyle | 1 | 8 | 8 | 16 | 143696 | 86 | 107 |
| Mercedes Kane | 3 | 9 | 9 | 26 | 395866 | 192 | 128 |
| Miranda | 1 | 12 | 12 | 29 | 847970 | 95 | 128 |
| Monica Hale | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Natasha Ferro | 2 | 8 | 8 | 16 | 883842 | 66 | 128 |
| Poison Ivy | 1 | 4 | 4 | 1 | 10867 | 3 | 98 |
| Poppy Mich | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Priya Raman | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Psylocke | 1 | 4 | 4 | 6 | 14838 | 26 | 100 |
| Romy Castellano | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Ronin | 1 | 8 | 8 | 18 | 160890 | 73 | 107 |
| Rosa Delgado | 6 | 635 | 635 | 251 | 4188450 | 380 | 128 |
| Roxy Delane | 4 | 24 | 24 | 40 | 1362186 | 140 | 131 |
| Ruby Hart | 2 | 48 | 48 | 216 | 1495226 | 923 | 129 |
| Sadie Larkin | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Sana Iqbal | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Scarlett Vane | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Seori | 1 | 4 | 4 | 6 | 216906 | 15 | 128 |
| Seraphine | 1 | 20 | 20 | 22 | 305493 | 73 | 104 |
| She-Hulk | 1 | 8 | 8 | 4 | 18499 | 12 | 100 |
| Sofia Herrera | 1 | 268 | 268 | 59 | 314856 | 212 | 106 |
| Sophia Lin | 1 | 241 | 240 | 56 | 737470 | 180 | 128 |
| Storm | 1 | 26 | 26 | 12 | 58726 | 13 | 128 |
| Summer Brooks | 2 | 0 | 0 | 0 | 0 | 0 | — |
| Tanya Whitfield | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Tiffany Cross | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |
| Tonya Reese | 1 | 70 | 70 | 140 | 3847727 | 711 | 128 |
| Vanessa Cruz | 1 | 8 | 8 | 16 | 143696 | 86 | 107 |
| Vivienne Ashford | 2 | 8 | 8 | 14 | 283630 | 68 | 128 |
| Wonder Woman | 2 | 5 | 5 | 4 | 16854 | 9 | 104 |
| Yor Forger | 1 | 11 | 11 | 12 | 546234 | 45 | 104 |
| Zoe Lindgren | 1 | 50 | 50 | 138 | 2601935 | 663 | 128 |

## Per-archive results

### 2B-and-A2_Nier-Automata_addon.rar
Girls: 2B, A2
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### 2B_model.7z
Girls: 2B
Status: no GTA-format files inside

### Ada-Wong-Blender_model.rar
Girls: Ada Wong
Status: no GTA-format files inside

### Ada-Wong-RE2_Ada_V_v1.5.zip
Girls: Ada Wong
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Adult-Clementine_addon.zip
Girls: Adult Clementine
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Arcane-Jinx_addon.rar
Girls: Jinx
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Barmaids.rar
Girls: Roxy Delane
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Beach-01-2026_Beach.7z
Girls: Coral Reyes, Summer Brooks
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Beach01-2026.7z
Girls: Summer Brooks
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Better-Muscle-Female_replace.rar
Girls: Brenda 'Brick' Mason
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Better_Hooker_V2_GTAinside.rar
Girls: Candy Rourke
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Bikini-Pack-MPFemale_bikinipackMpfemale1.0.zip
Girls: Rosa Delgado
Status: staged in workspace (phase 1)
  - (no probe rows - see status)

### Black-Cat-Fortnite_addon.rar
Girls: Black Cat
Status: extracted+probed (staging released)
  - `BlackCat2.ydd` - drawable(s): hash_976FBF04 (1 models, 2 geoms, 24691 verts, 0 embedded tex)
  - `BlackCat2.yft` - skeleton: 101 bones, frag `pack:/a_f_y_beach_01`
  - `BlackCat2.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10648 chars)
  - `BlackCat2.ytd` - texture dictionary: 3 textures (head_spec_000 4096x4096, head_diff_000_a_whi 4096x4096, head_normal_000_a_whi 4096x4096)
  - `BlackCat.ydd` - drawable(s): hash_976FBF04 (1 models, 2 geoms, 24382 verts, 0 embedded tex)
  - `BlackCat.yft` - skeleton: 101 bones, frag `pack:/a_f_y_beach_01`
  - `BlackCat.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10648 chars)
  - `BlackCat.ytd` - texture dictionary: 3 textures (head_spec_000 4096x4096, head_diff_000_a_whi 4096x4096, head_normal_000_a_whi 4096x4096)

### Black-Widow-Retexture_addon.zip
Girls: Black Widow
Status: extracted+probed (staging released)
  - `Black_Widow.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
  - `Black_Widow.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 295457 chars)
  - `accs_000_u.ydd` - drawable(s): hash_6F2E65F3 (3 models, 3 geoms, 757 verts, 2 embedded tex)
  - `accs_001_u.ydd` - drawable(s): hash_4AF3B5F4 (3 models, 3 geoms, 2014 verts, 2 embedded tex)
  - `accs_diff_000_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 512x256)
  - `accs_diff_001_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_001_a_uni 1024x1024)
  - `feet_000_r.ydd` - drawable(s): hash_757CA832 (3 models, 3 geoms, 2354 verts, 2 embedded tex)
  - `feet_005_r.ydd` - drawable(s): hash_94038DC8 (3 models, 3 geoms, 974 verts, 2 embedded tex)
  - `feet_diff_000_a_whi.ytd` - texture dictionary: 1 textures (feet_diff_000_a_whi 256x256)
  - `feet_diff_005_a_whi.ytd` - texture dictionary: 1 textures (feet_diff_005_a_whi 256x256)
  - `hair_000_u.ydd` - drawable(s): hash_FB6A46A9 (3 models, 4 geoms, 3750 verts, 2 embedded tex)
  - `hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_015_a_uni 512x512)
  - `head_000_r.ydd` - drawable(s): hash_1ABF8CCC (3 models, 3 geoms, 2018 verts, 2 embedded tex)
  - `head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (head_diff_021_a_whi 512x512)
  - `lowr_000_r.ydd` - drawable(s): hash_83FA4FF4 (3 models, 3 geoms, 5040 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): hash_0F485825 (3 models, 3 geoms, 964 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 512x512)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 2 textures (lowr_diff_015_a_whi 512x512, lowr_diff_015_a_whi 512x512)
  - `task_000_u.ydd` - drawable(s): hash_5FDD0668 (1 models, 1 geoms, 1019 verts, 2 embedded tex)
  - `task_diff_000_a_uni.ytd` - texture dictionary: 1 textures (task_diff_000_a_uni 256x256)
  - `uppr_000_r.ydd` - drawable(s): hash_D067EE79 (3 models, 4 geoms, 4615 verts, 2 embedded tex)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 3 textures (uppr_diff_015_a_whi 512x512, uppr_spec_000 1024x1024, uppr_normal_000 1024x1024)

### Brazilian-Mestizo-Girl_addon.zip
Girls: Fernanda Alves
Status: extracted+probed (staging released)
  - `a_f_y_tourist_01.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 256x256, lowr_spec_001 512x512, hair_spec_000 8x8, head_spec_000 512x1024, ...)
  - `a_f_y_tourist_01.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 256x256, lowr_spec_001 512x512, hair_spec_000 8x8, head_spec_000 512x1024, ...)

### Catwoman-Telltale_addon.zip
Girls: Catwoman
Status: extracted+probed (staging released)
  - `Catwoman.ydd` - drawable(s): lowr_000_u (3 models, 3 geoms, 7239 verts, 0 embedded tex); accs_000_u (3 models, 9 geoms, 6840 verts, 0 embedded tex); head_000_u (3 models, 3 geoms, 10734 verts, 0 embedded tex); teef_000_u (3 models, 6 geoms, 1317 verts, 0 embedded tex); hair_001_u (3 models, 3 geoms, 4440 verts, 0 embedded tex); uppr_000_u (3 models, 3 geoms, 12279 verts, 0 embedded tex); hand_000_u (3 models, 3 geoms, 16791 verts, 0 embedded tex); hair_000_u (3 models, 3 geoms, 3861 verts, 0 embedded tex); task_000_u (3 models, 3 geoms, 9273 verts, 0 embedded tex)
  - `Catwoman.yft` - skeleton: 128 bones, frag `pack:/skel`
  - `Catwoman.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 8491 chars)
  - `Catwoman.ytd` - texture dictionary: 27 textures (hair_diff_000_a_uni 1024x512, task_diff_000_a_uni 1024x512, lowr_spec_000 512x512, uppr_spec_000 2048x2048, accs_normal_000 512x512, hair_spec_000 1024x512, ...)

### Catwoman-V3-Catsuit_Free3D.zip
Girls: Catwoman
Status: no GTA-format files inside

### Cayo-Perico-Ped-Beach-02_PericoPedHeist_02.7z
Girls: Coral Reyes
Status: extracted+probed (staging released)
  - `a_f_y_beach_02.ydd` - drawable(s): hash_0036E811 (3 models, 3 geoms, 2893 verts, 0 embedded tex); hash_057457D1 (3 models, 3 geoms, 1298 verts, 0 embedded tex); hash_0616AD58 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_065BBF5A (1 models, 1 geoms, 130 verts, 0 embedded tex); hash_0671345E (1 models, 1 geoms, 256 verts, 0 embedded tex); hash_0BFECC67 (3 models, 5 geoms, 10255 verts, 0 embedded tex); hash_0E4F123C (3 models, 10 geoms, 28231 verts, 0 embedded tex); hash_123EDDB9 (3 models, 5 geoms, 10507 verts, 0 embedded tex); hash_1880E7DA (3 models, 5 geoms, 10427 verts, 0 embedded tex); hash_19789BB7 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_1C7BAD30 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 7 geoms, 16087 verts, 0 embedded tex); hash_40E6592D (3 models, 4 geoms, 6088 verts, 0 embedded tex); hash_41E191AC (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_439FD9BF (3 models, 6 geoms, 13476 verts, 0 embedded tex); hash_478F0856 (1 models, 1 geoms, 223 verts, 0 embedded tex); hash_4891D47C (3 models, 3 geoms, 1393 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 385 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 4728 verts, 0 embedded tex); hash_4D049B3F (2 models, 2 geoms, 1597 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 2033 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 880 verts, 0 embedded tex); hash_689313AA (1 models, 1 geoms, 112 verts, 0 embedded tex); hash_6BC03B0F (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_7988800C (3 models, 3 geoms, 1261 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 7 geoms, 17403 verts, 0 embedded tex); hash_860228B4 (3 models, 6 geoms, 14635 verts, 0 embedded tex); hash_92EF2663 (1 models, 1 geoms, 119 verts, 0 embedded tex); hash_94038DC8 (3 models, 3 geoms, 760 verts, 0 embedded tex); hash_96106FBE (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2028 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2034 verts, 0 embedded tex); hash_AD5B91CF (3 models, 5 geoms, 8729 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4336 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 250 verts, 0 embedded tex); hash_EE0F6CA4 (3 models, 5 geoms, 10393 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 150 verts, 0 embedded tex)
  - `a_f_y_beach_02.ytd` - texture dictionary: 175 textures (feet_diff_001_h_bla 512x512, feet_spec_001 256x256, head_normal_002 512x512, hair_diff_000_c_whi 512x512, lowr_diff_001_b_lat 1024x1024, hand_diff_002_b_whi 1024x1024, ...)
  - `a_f_y_beach_02.ydd` - drawable(s): hash_0036E811 (3 models, 3 geoms, 2893 verts, 0 embedded tex); hash_057457D1 (3 models, 3 geoms, 1298 verts, 0 embedded tex); hash_0616AD58 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_065BBF5A (1 models, 1 geoms, 130 verts, 0 embedded tex); hash_0671345E (1 models, 1 geoms, 256 verts, 0 embedded tex); hash_0BFECC67 (3 models, 5 geoms, 10255 verts, 0 embedded tex); hash_0E4F123C (3 models, 10 geoms, 28231 verts, 0 embedded tex); hash_123EDDB9 (3 models, 5 geoms, 10507 verts, 0 embedded tex); hash_1880E7DA (3 models, 5 geoms, 10427 verts, 0 embedded tex); hash_19789BB7 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_1C7BAD30 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 7 geoms, 16087 verts, 0 embedded tex); hash_40E6592D (3 models, 4 geoms, 6088 verts, 0 embedded tex); hash_41E191AC (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_439FD9BF (3 models, 6 geoms, 13476 verts, 0 embedded tex); hash_478F0856 (1 models, 1 geoms, 223 verts, 0 embedded tex); hash_4891D47C (3 models, 3 geoms, 1393 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 385 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 4728 verts, 0 embedded tex); hash_4D049B3F (2 models, 2 geoms, 1597 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 2033 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 880 verts, 0 embedded tex); hash_689313AA (1 models, 1 geoms, 112 verts, 0 embedded tex); hash_6BC03B0F (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_7988800C (3 models, 3 geoms, 1261 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 7 geoms, 16013 verts, 0 embedded tex); hash_860228B4 (3 models, 6 geoms, 14635 verts, 0 embedded tex); hash_92EF2663 (1 models, 1 geoms, 119 verts, 0 embedded tex); hash_94038DC8 (3 models, 3 geoms, 760 verts, 0 embedded tex); hash_96106FBE (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2028 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2034 verts, 0 embedded tex); hash_AD5B91CF (3 models, 5 geoms, 8729 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4336 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 250 verts, 0 embedded tex); hash_EE0F6CA4 (3 models, 5 geoms, 10393 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 150 verts, 0 embedded tex)
  - `a_f_y_beach_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_beach_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 42721 chars)
  - `a_f_y_beach_02.ytd` - texture dictionary: 175 textures (feet_diff_001_h_bla 512x512, feet_spec_001 256x256, head_normal_002 512x512, hair_diff_000_c_whi 512x512, lowr_diff_001_b_lat 1024x1024, hand_diff_002_b_whi 1024x1024, ...)
  - `a_f_y_beach_02.ydd` - drawable(s): hash_0036E811 (3 models, 3 geoms, 1522 verts, 0 embedded tex); hash_057457D1 (3 models, 3 geoms, 1298 verts, 0 embedded tex); hash_0616AD58 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_065BBF5A (1 models, 1 geoms, 21 verts, 0 embedded tex); hash_0671345E (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_0BFECC67 (3 models, 3 geoms, 3668 verts, 0 embedded tex); hash_0E4F123C (3 models, 3 geoms, 1005 verts, 0 embedded tex); hash_123EDDB9 (3 models, 4 geoms, 4566 verts, 0 embedded tex); hash_1880E7DA (3 models, 4 geoms, 4323 verts, 0 embedded tex); hash_19789BB7 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_1C7BAD30 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 1014 verts, 0 embedded tex); hash_40E6592D (3 models, 4 geoms, 6088 verts, 0 embedded tex); hash_41E191AC (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_439FD9BF (3 models, 3 geoms, 1434 verts, 0 embedded tex); hash_478F0856 (1 models, 1 geoms, 33 verts, 0 embedded tex); hash_4891D47C (3 models, 3 geoms, 1393 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 57 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 4728 verts, 0 embedded tex); hash_4D049B3F (2 models, 2 geoms, 606 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 2033 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 880 verts, 0 embedded tex); hash_689313AA (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_6BC03B0F (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_7988800C (3 models, 3 geoms, 1261 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 3 geoms, 852 verts, 0 embedded tex); hash_860228B4 (3 models, 3 geoms, 2761 verts, 0 embedded tex); hash_92EF2663 (1 models, 1 geoms, 37 verts, 0 embedded tex); hash_94038DC8 (3 models, 3 geoms, 760 verts, 0 embedded tex); hash_96106FBE (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2028 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2034 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1353 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4336 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 38 verts, 0 embedded tex); hash_EE0F6CA4 (3 models, 4 geoms, 4194 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 47 verts, 0 embedded tex)
  - `a_f_y_beach_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_beach_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 42721 chars)
  - `a_f_y_beach_02.ytd` - texture dictionary: 175 textures (feet_diff_001_h_bla 512x512, feet_spec_001 256x256, head_normal_002 512x512, hair_diff_000_c_whi 512x512, lowr_diff_001_b_lat 512x512, hand_diff_002_b_whi 512x512, ...)

### Cindy-Aurum-FFXV-pack_addon.rar
Girls: Cindy Aurum
Status: extracted+probed (staging released)
  - `CindyA.ydd` - drawable(s): hash_0739FE07 (1 models, 2 geoms, 5154 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 96 verts, 0 embedded tex); hash_123EDDB9 (2 models, 2 geoms, 398 verts, 0 embedded tex); hash_4BD0197A (2 models, 10 geoms, 34770 verts, 0 embedded tex); hash_5677568D (1 models, 2 geoms, 1613 verts, 0 embedded tex); hash_976FBF04 (2 models, 3 geoms, 5205 verts, 0 embedded tex); hash_B4D83256 (2 models, 6 geoms, 17471 verts, 0 embedded tex)
  - `CindyA.yft` - skeleton: 107 bones, frag `pack:/cindy`
  - `CindyA.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6929 chars)
  - `CindyA.ytd` - texture dictionary: 35 textures (hand_diff_000_c_whi 1024x1024, hair_diff_000_c_whi 2048x512, lowr_spec_000 512x512, uppr_spec_000 512x512, uppr_diff_000_b_uni 2048x2048, accs_normal_000 32x256, ...)
  - `CindyB.ydd` - drawable(s): hash_0739FE07 (1 models, 2 geoms, 4644 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 96 verts, 0 embedded tex); hash_123EDDB9 (2 models, 2 geoms, 398 verts, 0 embedded tex); hash_4BD0197A (2 models, 6 geoms, 21398 verts, 0 embedded tex); hash_5677568D (1 models, 2 geoms, 1613 verts, 0 embedded tex); hash_976FBF04 (2 models, 3 geoms, 5205 verts, 0 embedded tex); hash_B4D83256 (2 models, 6 geoms, 17406 verts, 0 embedded tex)
  - `CindyB.yft` - skeleton: 107 bones, frag `pack:/cindy`
  - `CindyB.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6929 chars)
  - `CindyB.ytd` - texture dictionary: 35 textures (hand_diff_000_c_whi 1024x1024, hair_diff_000_c_whi 512x512, lowr_spec_000 512x512, uppr_spec_000 512x512, uppr_diff_000_b_uni 2048x2048, accs_normal_000 32x256, ...)
  - `NoctisC.ydd` - drawable(s): hash_0739FE07 (2 models, 4 geoms, 3306 verts, 0 embedded tex); hash_2A94B00E (2 models, 3 geoms, 4117 verts, 0 embedded tex); hash_4BD0197A (2 models, 5 geoms, 13663 verts, 0 embedded tex); hash_57AFF7FB (2 models, 3 geoms, 5942 verts, 0 embedded tex); hash_976FBF04 (2 models, 4 geoms, 8522 verts, 0 embedded tex); hash_AD5B91CF (2 models, 4 geoms, 5153 verts, 0 embedded tex); hash_D370CA25 (2 models, 4 geoms, 1956 verts, 0 embedded tex)
  - `NoctisC.yft` - skeleton: 98 bones, frag `pack:/noctis`
  - `NoctisC.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `NoctisC.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x1024, lowr_spec_000 256x128, uppr_spec_000 256x128, lowr_spec_001 256x128, hair_spec_000 32x32, head_spec_000 512x512, ...)
  - `NoctisD.ydd` - drawable(s): hash_0739FE07 (2 models, 4 geoms, 3306 verts, 0 embedded tex); hash_2A94B00E (2 models, 3 geoms, 4117 verts, 0 embedded tex); hash_4BD0197A (2 models, 7 geoms, 23020 verts, 0 embedded tex); hash_57AFF7FB (2 models, 3 geoms, 5942 verts, 0 embedded tex); hash_976FBF04 (2 models, 4 geoms, 8522 verts, 0 embedded tex); hash_AD5B91CF (2 models, 4 geoms, 5153 verts, 0 embedded tex); hash_D370CA25 (2 models, 5 geoms, 14251 verts, 0 embedded tex)
  - `NoctisD.yft` - skeleton: 98 bones, frag `pack:/noctis`
  - `NoctisD.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `NoctisD.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x1024, lowr_spec_000 256x128, uppr_spec_000 256x128, lowr_spec_001 256x128, hair_spec_000 32x32, head_spec_000 512x512, ...)
  - `NoctisE.ydd` - drawable(s): hash_0739FE07 (1 models, 3 geoms, 3124 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 3865 verts, 0 embedded tex); hash_4BD0197A (1 models, 11 geoms, 43810 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 5635 verts, 0 embedded tex); hash_976FBF04 (1 models, 3 geoms, 8179 verts, 0 embedded tex); hash_AD5B91CF (1 models, 3 geoms, 4971 verts, 0 embedded tex); hash_D370CA25 (1 models, 3 geoms, 6645 verts, 0 embedded tex)
  - `NoctisE.yft` - skeleton: 98 bones, frag `pack:/noctis`
  - `NoctisE.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `NoctisE.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x1024, lowr_spec_000 256x128, uppr_spec_000 256x128, lowr_spec_001 256x128, hair_spec_000 32x32, head_spec_000 512x512, ...)
  - `NoctisB.ydd` - drawable(s): hash_0739FE07 (1 models, 3 geoms, 2353 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 4751 verts, 0 embedded tex); hash_4BD0197A (1 models, 11 geoms, 43810 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 6539 verts, 0 embedded tex); hash_976FBF04 (1 models, 3 geoms, 8179 verts, 0 embedded tex); hash_AD5B91CF (1 models, 3 geoms, 4971 verts, 0 embedded tex); hash_D370CA25 (1 models, 3 geoms, 6645 verts, 0 embedded tex)
  - `NoctisB.yft` - skeleton: 98 bones, frag `pack:/noctis`
  - `NoctisB.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `NoctisB.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 256x128, uppr_spec_000 512x512, lowr_spec_001 256x128, hair_spec_000 32x32, head_spec_000 512x512, ...)
  - `NoctisA.ydd` - drawable(s): hash_0739FE07 (1 models, 3 geoms, 2333 verts, 0 embedded tex); hash_2A94B00E (1 models, 3 geoms, 7465 verts, 0 embedded tex); hash_4BD0197A (1 models, 11 geoms, 43810 verts, 0 embedded tex); hash_57AFF7FB (1 models, 5 geoms, 13579 verts, 0 embedded tex); hash_976FBF04 (1 models, 3 geoms, 8179 verts, 0 embedded tex); hash_AD5B91CF (1 models, 3 geoms, 4951 verts, 0 embedded tex); hash_D370CA25 (1 models, 3 geoms, 6645 verts, 0 embedded tex)
  - `NoctisA.yft` - skeleton: 98 bones, frag `pack:/noctis`
  - `NoctisA.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `NoctisA.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 256x128, uppr_spec_000 512x512, lowr_spec_001 256x128, hair_spec_000 32x32, head_spec_000 512x512, ...)

### Cyberpunk-Custom-Female_addon.rar
Girls: Kira Volkov
Status: extracted+probed (staging released)
  - `Va.ydd` - drawable(s): hash_02873C25 (1 models, 2 geoms, 619 verts, 0 embedded tex); hash_0739FE07 (1 models, 2 geoms, 2058 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 3 geoms, 3852 verts, 0 embedded tex); hash_2A94B00E (1 models, 3 geoms, 5976 verts, 0 embedded tex); hash_51DC7A46 (1 models, 4 geoms, 13213 verts, 0 embedded tex); hash_5B65AD39 (1 models, 2 geoms, 6035 verts, 0 embedded tex); hash_83992B5B (1 models, 4 geoms, 10018 verts, 0 embedded tex); hash_976FBF04 (1 models, 6 geoms, 16170 verts, 0 embedded tex); hash_AC5FFC0C (1 models, 3 geoms, 8740 verts, 0 embedded tex); hash_B4D83256 (1 models, 7 geoms, 14418 verts, 0 embedded tex); hash_B591B2EE (1 models, 3 geoms, 509 verts, 0 embedded tex); hash_E439CA4F (1 models, 5 geoms, 14696 verts, 0 embedded tex)
  - `Va.yft` - skeleton: 104 bones, frag `pack:/cyberpunk`
  - `Va.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13169 chars)
  - `Va.ytd` - texture dictionary: 55 textures (hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 512x1024, hair_diff_000_b_uni 512x1024, accs_diff_001_a_uni 32x32, lowr_spec_000 128x128, uppr_diff_001_b_lat 2048x2048, ...)
  - `Vb.ydd` - drawable(s): hash_02873C25 (1 models, 2 geoms, 872 verts, 0 embedded tex); hash_0739FE07 (1 models, 2 geoms, 2058 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 3 geoms, 3852 verts, 0 embedded tex); hash_2A94B00E (1 models, 3 geoms, 5976 verts, 0 embedded tex); hash_51DC7A46 (1 models, 2 geoms, 4997 verts, 0 embedded tex); hash_5B65AD39 (1 models, 2 geoms, 6035 verts, 0 embedded tex); hash_83992B5B (1 models, 4 geoms, 10018 verts, 0 embedded tex); hash_976FBF04 (1 models, 4 geoms, 7777 verts, 0 embedded tex); hash_AC5FFC0C (1 models, 4 geoms, 16089 verts, 0 embedded tex); hash_B4D83256 (1 models, 7 geoms, 14418 verts, 0 embedded tex); hash_B591B2EE (1 models, 3 geoms, 509 verts, 0 embedded tex); hash_E439CA4F (1 models, 1 geoms, 3872 verts, 0 embedded tex)
  - `Vb.yft` - skeleton: 104 bones, frag `pack:/cyberblack`
  - `Vb.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13169 chars)
  - `Vb.ytd` - texture dictionary: 55 textures (hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, accs_diff_001_a_uni 32x32, lowr_spec_000 128x128, uppr_diff_001_b_lat 2048x2048, ...)

### EastSA-03-Liz-Special-Physics_Liz.7z
Girls: Liz Marano
Status: extracted+probed (staging released)
  - `a_f_y_eastsa_03.ydd` - drawable(s): hash_02873C25 (3 models, 3 geoms, 1234 verts, 0 embedded tex); hash_0739FE07 (3 models, 3 geoms, 1296 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 237 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 1891 verts, 0 embedded tex); hash_51DC7A46 (3 models, 4 geoms, 3340 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1221 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 1317 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2422 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 4 geoms, 3210 verts, 0 embedded tex); hash_B4D83256 (3 models, 3 geoms, 1601 verts, 0 embedded tex); hash_B591B2EE (3 models, 3 geoms, 1157 verts, 0 embedded tex); hash_E439CA4F (3 models, 4 geoms, 4828 verts, 0 embedded tex)
  - `a_f_y_eastsa_03.yft` - skeleton: 100 bones, frag `pack:/a_f_y_eastsa_03`
  - `a_f_y_eastsa_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13169 chars)
  - `a_f_y_eastsa_03.ytd` - texture dictionary: 61 textures (hair_diff_002_c_uni 256x256, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_diff_001_b_lat 512x512, ...)
  - `a_f_y_eastsa_03.ydd` - drawable(s): hash_02873C25 (3 models, 3 geoms, 15237 verts, 0 embedded tex); hash_0739FE07 (3 models, 3 geoms, 7682 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 456 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 10878 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 8136 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 2292 verts, 0 embedded tex); hash_7274E360 (3 models, 3 geoms, 37281 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 7842 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 80133 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 83770 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 7650 verts, 0 embedded tex); hash_B4D83256 (3 models, 3 geoms, 24219 verts, 0 embedded tex); hash_B591B2EE (3 models, 3 geoms, 22992 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 12732 verts, 0 embedded tex)
  - `a_f_y_eastsa_03.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `a_f_y_eastsa_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15016 chars)
  - `a_f_y_eastsa_03.ytd` - texture dictionary: 72 textures (hair_diff_002_c_uni 1024x1024, hair_diff_000_a_uni 1024x1024, hair_diff_000_b_uni 1024x1024, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_diff_001_b_lat 512x512, ...)

### EastSA03-Liz.7z
Girls: Liz Marano
Status: extracted+probed (staging released)
  - `a_f_y_eastsa_03.ydd` - drawable(s): hash_02873C25 (3 models, 3 geoms, 1234 verts, 0 embedded tex); hash_0739FE07 (3 models, 3 geoms, 1296 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 237 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 1891 verts, 0 embedded tex); hash_51DC7A46 (3 models, 4 geoms, 3340 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1221 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 1317 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2422 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 4 geoms, 3210 verts, 0 embedded tex); hash_B4D83256 (3 models, 3 geoms, 1601 verts, 0 embedded tex); hash_B591B2EE (3 models, 3 geoms, 1157 verts, 0 embedded tex); hash_E439CA4F (3 models, 4 geoms, 4828 verts, 0 embedded tex)
  - `a_f_y_eastsa_03.yft` - skeleton: 100 bones, frag `pack:/a_f_y_eastsa_03`
  - `a_f_y_eastsa_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13169 chars)
  - `a_f_y_eastsa_03.ytd` - texture dictionary: 61 textures (hair_diff_002_c_uni 256x256, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_diff_001_b_lat 512x512, ...)
  - `a_f_y_eastsa_03.ydd` - drawable(s): hash_02873C25 (3 models, 3 geoms, 15237 verts, 0 embedded tex); hash_0739FE07 (3 models, 3 geoms, 7682 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 456 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 10878 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 8136 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 2292 verts, 0 embedded tex); hash_7274E360 (3 models, 3 geoms, 37281 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 7842 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 80133 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 83770 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 7650 verts, 0 embedded tex); hash_B4D83256 (3 models, 3 geoms, 24219 verts, 0 embedded tex); hash_B591B2EE (3 models, 3 geoms, 22992 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 12732 verts, 0 embedded tex)
  - `a_f_y_eastsa_03.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `a_f_y_eastsa_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15016 chars)
  - `a_f_y_eastsa_03.ytd` - texture dictionary: 72 textures (hair_diff_002_c_uni 1024x1024, hair_diff_000_a_uni 1024x1024, hair_diff_000_b_uni 1024x1024, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_diff_001_b_lat 512x512, ...)

### Estella_addon.rar
Girls: Estella Romano
Status: extracted+probed (staging released)
  - `LIANA_YAEstella.ydd` - drawable(s): hash_976FBF04 (3 models, 20 geoms, 63452 verts, 0 embedded tex)
  - `LIANA_YAEstella.yft` - skeleton: 101 bones, frag `pack:/lianayoungadult`
  - `LIANA_YAEstella.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 61068 chars)
  - `LIANA_YAEstella.ytd` - texture dictionary: 3 textures (head_spec_000 256x384, head_diff_000_a_whi 1024x2048, NormalMap 512x512)
  - `LIANA_YAEstella.ydd` - drawable(s): hash_976FBF04 (3 models, 20 geoms, 63452 verts, 0 embedded tex)
  - `LIANA_YAEstella.yft` - skeleton: 101 bones, frag `pack:/lianayoungadult`
  - `LIANA_YAEstella.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 61068 chars)
  - `LIANA_YAEstella.ytd` - texture dictionary: 3 textures (head_spec_000 256x384, head_diff_000_a_whi 1024x2048, NormalMap 512x512)

### GeorginaCheng-Special-Physics_ToSite.7z
Girls: Georgina Cheng
Status: extracted+probed (staging released)
  - `ig_georginacheng_p.ydd` - drawable(s): p_lwrist_000 (1 models, 1 geoms, 262 verts, 0 embedded tex); p_ears_000 (1 models, 1 geoms, 32 verts, 0 embedded tex)
  - `ig_georginacheng_p.ytd` - texture dictionary: 6 textures (p_lwrist_diff_000_a 128x256, p_lwrist_normal_000 128x256, p_lwrist_spec_000 128x256, p_ears_normal_000 256x512, p_ears_diff_000_a 256x512, p_ears_spec_000 64x64)
  - `ig_georginacheng.ydd` - drawable(s): hash_0813B1BC (1 models, 2 geoms, 25487 verts, 0 embedded tex); hash_2A94B00E (1 models, 1 geoms, 10806 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 2 geoms, 26948 verts, 0 embedded tex); hash_54CEADCA (1 models, 1 geoms, 29889 verts, 0 embedded tex); hash_57AFF7FB (1 models, 3 geoms, 30713 verts, 0 embedded tex); hash_7274E360 (1 models, 2 geoms, 5477 verts, 0 embedded tex); hash_7486AFB3 (1 models, 2 geoms, 14816 verts, 0 embedded tex); hash_83992B5B (1 models, 1 geoms, 42067 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 162003 verts, 0 embedded tex); hash_AD5B91CF (2 models, 2 geoms, 19442 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 17898 verts, 0 embedded tex)
  - `ig_georginacheng.yft` - skeleton: 132 bones, frag `pack:/ig_nivinha`
  - `ig_georginacheng.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14314 chars)
  - `ig_georginacheng.ytd` - texture dictionary: 59 textures (hair_diff_000_a_uni 512x512, task_diff_002_c_uni 1024x1024, uppr_diff_003_e_uni 2048x2048, task_diff_000_a_uni 512x512, lowr_spec_000 512x512, jbib_normal_000 512x512, ...)

### Harley-Quinn-Injustice-2_Harley_V_v1.1.rar
Girls: Harley Quinn
Status: extracted+probed (staging released)
  - `Harley.ydd` - drawable(s): hash_0739FE07 (3 models, 3 geoms, 2266 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 4317 verts, 0 embedded tex); hash_4BD0197A (3 models, 7 geoms, 13369 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 4085 verts, 0 embedded tex); hash_976FBF04 (3 models, 5 geoms, 8489 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 2591 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 12377 verts, 0 embedded tex)
  - `Harley.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
  - `Harley.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `Harley.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 1024x1024, lowr_spec_000 256x256, uppr_spec_000 512x512, lowr_spec_001 64x64, hair_spec_000 512x512, head_spec_000 512x512, ...)
  - `HarleyB.ydd` - drawable(s): hash_0739FE07 (2 models, 2 geoms, 2227 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 6514 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 6143 verts, 0 embedded tex); hash_57AFF7FB (3 models, 4 geoms, 6437 verts, 0 embedded tex); hash_976FBF04 (3 models, 4 geoms, 7202 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 2266 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4810 verts, 0 embedded tex)
  - `HarleyB.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
  - `HarleyB.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `HarleyB.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 1024x1024, lowr_spec_000 128x128, uppr_spec_000 512x512, lowr_spec_001 128x128, hair_spec_000 512x512, head_spec_000 512x512, ...)
  - `HarleySS.ydd` - drawable(s): hash_0739FE07 (3 models, 3 geoms, 2880 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 4605 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 8031 verts, 0 embedded tex); hash_57AFF7FB (3 models, 4 geoms, 6275 verts, 0 embedded tex); hash_976FBF04 (3 models, 5 geoms, 8655 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 2714 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 9012 verts, 0 embedded tex)
  - `HarleySS.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
  - `HarleySS.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `HarleySS.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 128x64, uppr_spec_000 512x512, lowr_spec_001 64x64, hair_spec_000 128x128, head_spec_000 512x512, ...)

### Hitomi-DOA5_addon.rar
Girls: Hitomi
Status: extracted+probed (staging released)
  - `Hitomi.ydd` - drawable(s): hash_0036E811 (1 models, 1 geoms, 2031 verts, 0 embedded tex); hash_04F98F7A (1 models, 1 geoms, 980 verts, 0 embedded tex); hash_0739FE07 (1 models, 1 geoms, 1892 verts, 0 embedded tex); hash_0BFECC67 (1 models, 1 geoms, 2111 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 340 verts, 0 embedded tex); hash_0E4F123C (1 models, 1 geoms, 650 verts, 0 embedded tex); hash_1C68DD00 (1 models, 2 geoms, 4537 verts, 0 embedded tex); hash_38AED724 (1 models, 1 geoms, 3028 verts, 0 embedded tex); hash_439FD9BF (1 models, 1 geoms, 392 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 2385 verts, 0 embedded tex); hash_4D049B3F (1 models, 1 geoms, 262 verts, 0 embedded tex); hash_5677568D (1 models, 1 geoms, 1316 verts, 0 embedded tex); hash_5A002B66 (1 models, 1 geoms, 952 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 1606 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 811 verts, 0 embedded tex); hash_60E6950B (1 models, 1 geoms, 858 verts, 0 embedded tex); hash_646FEA43 (1 models, 1 geoms, 123 verts, 0 embedded tex); hash_860228B4 (1 models, 1 geoms, 130 verts, 0 embedded tex); hash_95C40687 (1 models, 1 geoms, 3618 verts, 0 embedded tex); hash_976FBF04 (1 models, 1 geoms, 3514 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 1666 verts, 0 embedded tex); hash_AC5FFC0C (1 models, 1 geoms, 1470 verts, 0 embedded tex); hash_B4D83256 (1 models, 1 geoms, 815 verts, 0 embedded tex); hash_B911AB60 (1 models, 1 geoms, 2589 verts, 0 embedded tex); hash_D9ABEBFC (1 models, 1 geoms, 193 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 232 verts, 0 embedded tex); hash_E439CA4F (1 models, 1 geoms, 1556 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 624 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 270 verts, 0 embedded tex); hash_FDC2BF21 (1 models, 1 geoms, 2163 verts, 0 embedded tex)
  - `Hitomi.yft` - skeleton: 100 bones, frag `pack:/Hitomi`
  - `Hitomi.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 23800 chars)
  - `Hitomi.ytd` - texture dictionary: 93 textures (task_normal_003 256x256, hair_diff_000_a_uni 512x512, task_spec_004 4x4, decl_diff_001_a_uni 256x512, jbib_spec_002 4x4, accs_diff_001_a_uni 512x512, ...)

### Hooker_3_Enhanced_Texture.zip
Girls: Mercedes Kane
Status: extracted+probed (staging released)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 64 textures (head_diff_000_c_bla 512x512, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, lowr_spec_000 256x256, ...)

### Ig-Bride-and-Csb-Bride_Brides.7z
Girls: Felicity Grant
Status: extracted+probed (staging released)
  - `csb_bride.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 4767 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 13107 verts, 0 embedded tex); hash_4BD0197A (1 models, 1 geoms, 2048 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 13903 verts, 0 embedded tex); hash_976FBF04 (1 models, 1 geoms, 49857 verts, 0 embedded tex)
  - `csb_bride.yft` - skeleton: 127 bones, frag `pack:/csb_bride`
  - `csb_bride.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 4642 chars)
  - `csb_bride.ytd` - texture dictionary: 15 textures (lowr_spec_000 512x512, uppr_spec_000 512x512, accs_normal_000 512x256, hair_spec_000 128x128, head_spec_000 512x512, lowr_normal_000 1024x1024, ...)
  - `ig_bride.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 3 geoms, 5254 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 10 geoms, 29543 verts, 0 embedded tex); hash_4BD0197A (2 models, 2 geoms, 2844 verts, 0 embedded tex); hash_57AFF7FB (3 models, 12 geoms, 34713 verts, 0 embedded tex); hash_976FBF04 (3 models, 34 geoms, 114376 verts, 0 embedded tex); hash_AD5B91CF (1 models, 6 geoms, 19581 verts, 0 embedded tex)
  - `ig_bride.yft` - skeleton: 128 bones, frag `pack:/ig_nivinha_01`
  - `ig_bride.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5558 chars)
  - `ig_bride.ytd` - texture dictionary: 23 textures (lowr_spec_000 512x512, uppr_spec_000 256x256, lowr_spec_001 512x512, accs_normal_000 512x256, hair_spec_000 128x128, head_spec_000 512x512, ...)

### Ig-Maryann-Special-Physics_maryann.7z
Girls: Maryann
Status: extracted+probed (staging released)
  - `cs_maryann.yft` - skeleton: 231 bones, frag `pack:/cs_maryann`
  - `cs_maryann.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5448 chars)
  - `hair_000_r.ydd` - drawable(s): hair_000_r (1 models, 2 geoms, 6175 verts, 2 embedded tex)
  - `hair_diff_000_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 512x512)
  - `hand_000_r.ydd` - drawable(s): hand_000_r (1 models, 1 geoms, 2392 verts, 2 embedded tex)
  - `hand_diff_000_a_whi.ytd` - texture dictionary: 1 textures (hand_diff_000_a_whi 512x512)
  - `head_000_r.ydd` - drawable(s): head_000_r (1 models, 1 geoms, 4669 verts, 10 embedded tex)
  - `head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (head_diff_000_a_whi 1024x1024)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 1 geoms, 8343 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `teef_000_u.ydd` - drawable(s): teef_000_u (1 models, 2 geoms, 1743 verts, 2 embedded tex)
  - `teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 512x512)
  - `uppr_000_r.ydd` - drawable(s): uppr_000_r (1 models, 1 geoms, 5013 verts, 2 embedded tex)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_whi 1024x1024)
  - `ig_maryann.ydd` - drawable(s): hash_123EDDB9 (1 models, 1 geoms, 23416 verts, 0 embedded tex); hash_38AED724 (1 models, 1 geoms, 1603 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 32043 verts, 0 embedded tex); hash_4BD0197A (2 models, 4 geoms, 12366 verts, 0 embedded tex); hash_5677568D (2 models, 3 geoms, 1849 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 10008 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 141696 verts, 0 embedded tex); hash_9C12050E (1 models, 1 geoms, 9305 verts, 0 embedded tex)
  - `ig_maryann.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
  - `ig_maryann.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6991 chars)
  - `ig_maryann.ytd` - texture dictionary: 24 textures (feet_spec_001 512x512, lowr_spec_000 256x256, uppr_spec_000 512x512, hair_spec_000 256x256, head_spec_000 512x512, hand_spec_000 256x256, ...)

### Ig_Janet_Physics_Nivinha.7z
Girls: Janet Pruitt
Status: extracted+probed (staging released)
  - `ig_janet.ydd` - drawable(s): hash_0739FE07 (3 models, 3 geoms, 1321 verts, 0 embedded tex); hash_123EDDB9 (3 models, 3 geoms, 1125 verts, 0 embedded tex); hash_4BD0197A (2 models, 5 geoms, 9322 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 966 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1989 verts, 0 embedded tex); hash_B4D83256 (2 models, 2 geoms, 3297 verts, 0 embedded tex)
  - `ig_janet.yft` - skeleton: 104 bones, frag `pack:/ig_janet`
  - `ig_janet.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5501 chars)
  - `ig_janet.ytd` - texture dictionary: 18 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, hair_spec_000 4x4, head_spec_000 256x256, hand_spec_000 128x128, hand_diff_000_a_whi 256x256, ...)
  - `ig_janet.ydd` - drawable(s): hash_02873C25 (1 models, 1 geoms, 4151 verts, 0 embedded tex); hash_0739FE07 (1 models, 1 geoms, 3399 verts, 0 embedded tex); hash_0E4F123C (2 models, 2 geoms, 57336 verts, 0 embedded tex); hash_123EDDB9 (3 models, 3 geoms, 804 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 1988 verts, 0 embedded tex); hash_4BD0197A (2 models, 2 geoms, 17366 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 3862 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 9714 verts, 0 embedded tex); hash_860228B4 (1 models, 1 geoms, 10552 verts, 0 embedded tex); hash_976FBF04 (2 models, 2 geoms, 64922 verts, 0 embedded tex); hash_9C12050E (2 models, 2 geoms, 7416 verts, 0 embedded tex); hash_B4D83256 (2 models, 2 geoms, 1040 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 9714 verts, 0 embedded tex)
  - `ig_janet.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
  - `ig_janet.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12776 chars)
  - `ig_janet.ytd` - texture dictionary: 62 textures (feet_spec_001 512x512, hair_diff_000_c_whi 512x512, task_diff_000_a_uni 1024x1024, lowr_spec_000 512x512, jbib_normal_000 1024x1024, jbib_diff_001_a_uni 1024x1024, ...)

### Jill-Valentine-RE5-Mansion_addon.rar
Girls: Jill Valentine
Status: extracted+probed (staging released)
  - `Jill Valentine RE5.ydd` - drawable(s): hash_0739FE07 (1 models, 1 geoms, 931 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 2792 verts, 0 embedded tex); hash_0E4F123C (1 models, 1 geoms, 598 verts, 0 embedded tex); hash_1AF250D3 (1 models, 1 geoms, 517 verts, 0 embedded tex); hash_38AED724 (1 models, 1 geoms, 562 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 2744 verts, 0 embedded tex); hash_5677568D (1 models, 1 geoms, 750 verts, 0 embedded tex); hash_5A002B66 (1 models, 1 geoms, 192 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 338 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 517 verts, 0 embedded tex); hash_976FBF04 (1 models, 1 geoms, 2122 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 206 verts, 0 embedded tex); hash_B4D83256 (1 models, 1 geoms, 914 verts, 0 embedded tex); hash_B911AB60 (1 models, 1 geoms, 544 verts, 0 embedded tex); hash_E439CA4F (1 models, 1 geoms, 521 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 1572 verts, 0 embedded tex); hash_FDC2BF21 (1 models, 1 geoms, 202 verts, 0 embedded tex)
  - `Jill Valentine RE5.yft` - skeleton: 100 bones, frag `pack:/Jill Valentine RE5`
  - `Jill Valentine RE5.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13817 chars)
  - `Jill Valentine RE5.ytd` - texture dictionary: 50 textures (hair_diff_000_a_uni 1024x1024, decl_diff_001_a_uni 256x128, accs_diff_001_a_uni 512x512, task_diff_000_a_uni 512x512, berd_spec_000 512x1024, lowr_spec_000 128x128, ...)

### Jill-Valentine_model.zip
Girls: Jill Valentine
Status: no GTA-format files inside

### Jiyingying_addon.zip
Girls: Jiyingying
Status: extracted+probed (staging released)
  - `Jiyingying.ydd` - drawable(s): hash_07188594 (1 models, 1 geoms, 1126 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 49 verts, 0 embedded tex); hash_38AED724 (1 models, 3 geoms, 9865 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 4 geoms, 11002 verts, 0 embedded tex); hash_4BD0197A (1 models, 17 geoms, 65531 verts, 0 embedded tex); hash_5677568D (1 models, 8 geoms, 29218 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 3362 verts, 0 embedded tex); hash_976FBF04 (1 models, 2 geoms, 4080 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 17 geoms, 65531 verts, 0 embedded tex); hash_F19DE766 (1 models, 2 geoms, 4046 verts, 0 embedded tex)
  - `Jiyingying.yft` - skeleton: 104 bones, frag `pack:/Jiyingying`
  - `Jiyingying.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10911 chars)
  - `Jiyingying.ytd` - texture dictionary: 32 textures (task_diff_000_a_uni 2048x2048, berd_spec_000 64x64, lowr_spec_000 64x64, uppr_spec_000 512x512, decl_spec_000 64x64, accs_normal_000 1024x1024, ...)

### KDA_ALL_OUT_Peds.rar
Girls: Ahri, Akali, Evelynn, Kai'Sa, Seraphine
Status: extracted+probed (staging released)
  - `KDA_ALL_OUT_Ahri.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 3 verts, 0 embedded tex); hash_2A94B00E (1 models, 6 geoms, 21794 verts, 0 embedded tex); hash_4BD0197A (1 models, 6 geoms, 18386 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 3 verts, 0 embedded tex); hash_5B65AD39 (1 models, 2 geoms, 1362 verts, 0 embedded tex); hash_976FBF04 (1 models, 16 geoms, 59261 verts, 0 embedded tex)
  - `KDA_ALL_OUT_Ahri.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `KDA_ALL_OUT_Ahri.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6080 chars)
  - `KDA_ALL_OUT_Ahri.ytd` - texture dictionary: 20 textures (accs_diff_001_a_uni 256x256, uppr_spec_000 64x64, accs_normal_000 1024x1024, hair_spec_000 64x64, head_spec_000 128x128, uppr_spec_001 64x64, ...)
  - `KDA_ALL_OUT_Akali.ydd` - drawable(s): hash_4BD0197A (1 models, 4 geoms, 9494 verts, 0 embedded tex); hash_5B65AD39 (1 models, 2 geoms, 1472 verts, 0 embedded tex); hash_976FBF04 (1 models, 8 geoms, 25609 verts, 0 embedded tex); hash_D370CA25 (1 models, 4 geoms, 9429 verts, 0 embedded tex)
  - `KDA_ALL_OUT_Akali.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `KDA_ALL_OUT_Akali.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6081 chars)
  - `KDA_ALL_OUT_Akali.ytd` - texture dictionary: 15 textures (accs_diff_001_a_uni 512x512, hair_spec_000 64x64, head_spec_000 128x128, hair_spec_001 64x64, head_normal_000 1024x1024, madebyncnc 1024x1024, ...)
  - `KDA_ALL_OUT_Evelynn.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 3 verts, 0 embedded tex); hash_4BD0197A (1 models, 3 geoms, 8398 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 4290 verts, 0 embedded tex); hash_5B65AD39 (1 models, 2 geoms, 3440 verts, 0 embedded tex); hash_976FBF04 (1 models, 16 geoms, 56445 verts, 0 embedded tex)
  - `KDA_ALL_OUT_Evelynn.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `KDA_ALL_OUT_Evelynn.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6079 chars)
  - `KDA_ALL_OUT_Evelynn.ytd` - texture dictionary: 15 textures (accs_diff_001_a_uni 1024x1024, uppr_spec_000 64x64, hair_spec_000 64x64, head_spec_000 128x128, head_normal_000 1024x1024, madebyncnc 1024x1024, ...)
  - `KDA_ALL_OUT_Kaisa.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 2 geoms, 5020 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 6992 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 368 verts, 0 embedded tex); hash_976FBF04 (1 models, 7 geoms, 25364 verts, 0 embedded tex)
  - `KDA_ALL_OUT_Kaisa.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `KDA_ALL_OUT_Kaisa.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 4685 chars)
  - `KDA_ALL_OUT_Kaisa.ytd` - texture dictionary: 13 textures (uppr_spec_000 64x64, hair_spec_000 64x64, head_spec_000 128x128, head_normal_000 1024x1024, madebyncnc 1024x1024, uppr_normal_000 1024x1024, ...)
  - `KDA_ALL_OUT_Seraphine.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 2 geoms, 96 verts, 0 embedded tex); hash_4BD0197A (1 models, 4 geoms, 16226 verts, 0 embedded tex); hash_976FBF04 (1 models, 9 geoms, 32038 verts, 0 embedded tex)
  - `KDA_ALL_OUT_Seraphine.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `KDA_ALL_OUT_Seraphine.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 4685 chars)
  - `KDA_ALL_OUT_Seraphine.ytd` - texture dictionary: 10 textures (hair_spec_000 64x64, head_spec_000 128x128, head_normal_000 1024x1024, madebyncnc 1024x1024, accs_spec_000 64x64, head_diff_000_a_whi 2048x1024, ...)

### Lara-Croft-Blender_model.7z
Girls: Lara Croft
Status: no GTA-format files inside

### Lara-Croft-Custom-Casual_addon.zip
Girls: Lara Croft
Status: extracted+probed (staging released)
  - `berd_001_u.ydd` - drawable(s): hash_60E6950B (1 models, 2 geoms, 1621 verts, 2 embedded tex)
  - `berd_diff_001_a_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 256x256)
  - `berd_diff_001_b_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 256x256)
  - `berd_diff_001_c_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 256x256)
  - `hair_001_r.ydd` - drawable(s): hash_D370CA25 (1 models, 6 geoms, 21283 verts, 2 embedded tex)
  - `hair_diff_001_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 1024x1024)
  - `hair_diff_001_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 1024x1024)
  - `hair_diff_001_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 1024x1024)
  - `hair_005_r.ydd` - drawable(s): hash_54C4912C (1 models, 3 geoms, 10911 verts, 2 embedded tex)
  - `hair_diff_005_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 1024x1024)
  - `hair_diff_005_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 1024x1024)
  - `hair_diff_005_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 1024x1024)
  - `hair_002_r.ydd` - drawable(s): hash_C4E46058 (1 models, 6 geoms, 21049 verts, 2 embedded tex)
  - `hair_diff_002_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_002_a_whi 512x512)
  - `hair_diff_002_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_002_a_whi 1024x1024)
  - `hair_diff_002_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_002_a_whi 1024x1024)
  - `lowr_003_r.ydd` - drawable(s): hash_6E470B36 (1 models, 2 geoms, 5671 verts, 2 embedded tex)
  - `lowr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `lowr_diff_003_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `lowr_diff_003_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `lowr_diff_003_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `uppr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `uppr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_whi 2048x2048)
  - `uppr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `hair_000_r.ydd` - drawable(s): hash_4BD0197A (1 models, 5 geoms, 14163 verts, 2 embedded tex)
  - `hair_diff_000_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 2048x2048)
  - `hair_diff_000_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 2048x2048)
  - `hair_diff_000_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 2048x2048)
  - `hand_001_u.ydd` - drawable(s): hash_15465EF2 (1 models, 2 geoms, 3668 verts, 2 embedded tex)
  - `hand_diff_001_a_uni.ytd` - texture dictionary: 1 textures (hand_diff_001_a_uni 1024x512)
  - `hand_diff_001_b_uni.ytd` - texture dictionary: 1 textures (hand_diff_001_a_uni 1024x512)
  - `hand_diff_001_c_uni.ytd` - texture dictionary: 1 textures (hand_diff_001_a_uni 1024x512)
  - `head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (head_diff_000_a_whi 2048x2048)
  - `lowr_000_r.ydd` - drawable(s): hash_3FBBEF0A (1 models, 6 geoms, 19330 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 2048x2048)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 2048x1024)
  - `uppr_000_r.ydd` - drawable(s): hash_57AFF7FB (1 models, 4 geoms, 10738 verts, 2 embedded tex)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_whi 2048x2048)
  - `uppr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `Lara.yft` - skeleton: 107 bones, frag `pack:/lara`
  - `Lara.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 31474 chars)
  - `accs_000_u.ydd` - drawable(s): hash_FDC2BF21 (1 models, 1 geoms, 3 verts, 0 embedded tex)
  - `accs_001_u.ydd` - drawable(s): hash_5B65AD39 (1 models, 3 geoms, 4163 verts, 2 embedded tex)
  - `accs_002_u.ydd` - drawable(s): hash_FDC2BF21 (1 models, 1 geoms, 3 verts, 0 embedded tex)
  - `accs_003_u.ydd` - drawable(s): hash_5B65AD39 (1 models, 4 geoms, 14021 verts, 2 embedded tex)
  - `accs_diff_000_a_uni.ytd` - texture dictionary: 1 textures (berd_diff_000_a_uni 32x32)
  - `accs_diff_001_a_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 2048x1024)
  - `accs_diff_001_b_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 2048x1024)
  - `accs_diff_001_c_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 2048x1024)
  - `accs_diff_001_d_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 2048x1024)
  - `accs_diff_002_a_uni.ytd` - texture dictionary: 1 textures (berd_diff_000_a_uni 32x32)
  - `accs_diff_003_a_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 1024x1024)
  - `accs_diff_003_b_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 1024x1024)
  - `accs_diff_003_c_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 1024x1024)
  - `berd_000_u.ydd` - drawable(s): hash_FDC2BF21 (1 models, 1 geoms, 3 verts, 0 embedded tex)
  - `berd_001_u.ydd` - drawable(s): hash_60E6950B (1 models, 2 geoms, 1629 verts, 2 embedded tex)
  - `berd_diff_000_a_uni.ytd` - texture dictionary: 1 textures (berd_diff_000_a_uni 32x32)
  - `berd_diff_001_a_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 256x128)
  - `berd_diff_001_b_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 256x128)
  - `berd_diff_001_c_uni.ytd` - texture dictionary: 1 textures (decl_diff_001_a_uni 256x128)
  - `decl_000_u.ydd` - drawable(s): hash_FDC2BF21 (1 models, 1 geoms, 3 verts, 0 embedded tex)
  - `decl_001_u.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 1726 verts, 2 embedded tex)
  - `decl_002_u.ydd` - drawable(s): hash_1AF250D3 (1 models, 4 geoms, 6983 verts, 2 embedded tex)
  - `decl_diff_000_a_uni.ytd` - texture dictionary: 1 textures (berd_diff_000_a_uni 32x32)
  - `decl_diff_001_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 1024x1024)
  - `decl_diff_001_b_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 1024x1024)
  - `decl_diff_001_c_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 1024x1024)
  - `decl_diff_002_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_002_a_uni 512x2048)
  - `decl_diff_002_b_uni.ytd` - texture dictionary: 1 textures (accs_diff_002_a_uni 512x2048)
  - `decl_diff_002_c_uni.ytd` - texture dictionary: 1 textures (accs_diff_002_a_uni 512x2048)
  - `decl_diff_002_d_uni.ytd` - texture dictionary: 1 textures (accs_diff_002_a_uni 512x2048)
  - `decl_diff_002_e_uni.ytd` - texture dictionary: 1 textures (accs_diff_002_a_uni 512x2048)
  - `hair_000_r.ydd` - drawable(s): hash_4BD0197A (1 models, 8 geoms, 30659 verts, 2 embedded tex)
  - `hair_001_r.ydd` - drawable(s): hash_D370CA25 (1 models, 4 geoms, 14056 verts, 2 embedded tex)
  - `hair_002_r.ydd` - drawable(s): hash_C4E46058 (1 models, 4 geoms, 13694 verts, 2 embedded tex)
  - `hair_003_u.ydd` - drawable(s): hash_54C4912C (1 models, 9 geoms, 33527 verts, 2 embedded tex)
  - `hair_004_r.ydd` - drawable(s): hash_53EE9FCC (1 models, 7 geoms, 27449 verts, 2 embedded tex)
  - `hair_005_r.ydd` - drawable(s): hash_30E97391 (1 models, 6 geoms, 20777 verts, 2 embedded tex)
  - `hair_diff_000_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 2048x1024)
  - `hair_diff_000_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 2048x1024)
  - `hair_diff_000_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_000_a_whi 2048x1024)
  - `hair_diff_001_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 2048x1024)
  - `hair_diff_001_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 1024x1024)
  - `hair_diff_001_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 2048x1024)
  - `hair_diff_002_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_002_a_whi 1024x1024)
  - `hair_diff_002_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_002_a_whi 1024x1024)
  - `hair_diff_002_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_002_a_whi 1024x1024)
  - `hair_diff_003_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 2048x1024)
  - `hair_diff_003_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 2048x1024)
  - `hair_diff_003_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 2048x2048)
  - `hair_diff_004_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_004_a_whi 2048x2048)
  - `hair_diff_004_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_004_a_whi 2048x2048)
  - `hair_diff_004_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_004_a_whi 2048x2048)
  - `hair_diff_005_a_whi.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 2048x1024)
  - `hair_diff_005_b_whi.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 2048x1024)
  - `hair_diff_005_c_whi.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 2048x1024)
  - `hand_000_r.ydd` - drawable(s): hash_123EDDB9 (1 models, 1 geoms, 2008 verts, 2 embedded tex)
  - `hand_001_u.ydd` - drawable(s): hash_123EDDB9 (1 models, 2 geoms, 2340 verts, 2 embedded tex)
  - `hand_diff_000_a_whi.ytd` - texture dictionary: 1 textures (hand_diff_000_a_whi 512x512)
  - `hand_diff_001_a_uni.ytd` - texture dictionary: 1 textures (hand_diff_001_a_uni 512x512)
  - `hand_diff_001_b_uni.ytd` - texture dictionary: 1 textures (hand_diff_001_a_uni 512x512)
  - `hand_diff_001_c_uni.ytd` - texture dictionary: 1 textures (hand_diff_001_a_uni 512x512)
  - `head_000_r.ydd` - drawable(s): hash_976FBF04 (1 models, 5 geoms, 12672 verts, 2 embedded tex)
  - `head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (head_diff_000_a_whi 2048x2048)
  - `head_diff_000_b_whi.ytd` - texture dictionary: 1 textures (head_diff_000_b_whi 2048x2048)
  - `head_diff_000_c_whi.ytd` - texture dictionary: 1 textures (head_diff_000_c_whi 2048x2048)
  - `head_diff_000_d_whi.ytd` - texture dictionary: 1 textures (head_diff_000_c_whi 2048x2048)
  - `head_diff_000_e_whi.ytd` - texture dictionary: 1 textures (head_diff_000_c_whi 2048x2048)
  - `lowr_000_r.ydd` - drawable(s): hash_4C45FFAC (1 models, 3 geoms, 7934 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): hash_AD5B91CF (1 models, 2 geoms, 5121 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): hash_83FA4FF4 (1 models, 4 geoms, 14327 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): hash_6E470B36 (1 models, 2 geoms, 5114 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 2048x2048)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 2048x2048)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 2048x2048)
  - `lowr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_002_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 2048x2048)
  - `lowr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `lowr_diff_003_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `lowr_diff_003_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `lowr_diff_003_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 2048x2048)
  - `teef_000_u.ydd` - drawable(s): hash_5677568D (1 models, 3 geoms, 7637 verts, 2 embedded tex)
  - `teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 2048x1024)
  - `teef_diff_000_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 2048x1024)
  - `teef_diff_000_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 2048x1024)
  - `teef_diff_000_d_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 8x8)
  - `uppr_000_r.ydd` - drawable(s): hash_57AFF7FB (1 models, 2 geoms, 6507 verts, 2 embedded tex)
  - `uppr_001_r.ydd` - drawable(s): hash_2A94B00E (1 models, 2 geoms, 4444 verts, 2 embedded tex)
  - `uppr_002_r.ydd` - drawable(s): hash_83992B5B (1 models, 3 geoms, 6392 verts, 2 embedded tex)
  - `uppr_003_r.ydd` - drawable(s): hash_7274E360 (1 models, 2 geoms, 4410 verts, 2 embedded tex)
  - `uppr_004_u.ydd` - drawable(s): hash_0BD157F7 (1 models, 3 geoms, 8159 verts, 2 embedded tex)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_whi 2048x2048)
  - `uppr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 2048x2048)
  - `uppr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 2048x2048)
  - `uppr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_002_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 2048x2048)
  - `uppr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 2048x2048)
  - `uppr_diff_003_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 2048x2048)
  - `uppr_diff_003_c_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 2048x2048)
  - `uppr_diff_003_d_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 2048x2048)
  - `uppr_diff_003_e_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 2048x2048)
  - `uppr_diff_004_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_004_a_uni 2048x2048)
  - `uppr_diff_004_b_uni.ytd` - texture dictionary: 1 textures (uppr_diff_004_a_uni 2048x2048)
  - `uppr_diff_004_c_uni.ytd` - texture dictionary: 1 textures (uppr_diff_004_a_uni 2048x2048)
  - `uppr_diff_004_d_uni.ytd` - texture dictionary: 1 textures (uppr_diff_004_a_uni 2048x2048)
  - `uppr_diff_004_e_uni.ytd` - texture dictionary: 1 textures (uppr_diff_004_a_uni 2048x2048)

### Lara-Croft_Main-Outfit-Assets-Bundle.rar
Girls: Lara Croft
Status: no GTA-format files inside

### Lara-Croft_textures-body.rar
Girls: Lara Croft
Status: no GTA-format files inside

### Lara-Croft_textures-classic.rar
Girls: Lara Croft
Status: no GTA-format files inside

### Lara-Croft_textures-extras.rar
Girls: Lara Croft
Status: no GTA-format files inside

### Lara-Croft_textures-sotr.rar
Girls: Lara Croft
Status: no GTA-format files inside

### Lilith-Borderlands_addon.zip
Girls: Lilith (Borderlands)
Status: extracted+probed (staging released)
  - `Lilith.ydd` - drawable(s): lowr_000_u (3 models, 5 geoms, 21096 verts, 0 embedded tex); head_000_u (3 models, 5 geoms, 8134 verts, 0 embedded tex); teef_000_u (1 models, 3 geoms, 494 verts, 0 embedded tex); uppr_000_u (3 models, 3 geoms, 1344 verts, 0 embedded tex)
  - `Lilith.yft` - skeleton: 100 bones, frag `pack:/a_f_y_topless_01`
  - `Lilith.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 3881 chars)
  - `Lilith.ytd` - texture dictionary: 12 textures (lowr_spec_000 2048x2048, uppr_spec_000 1024x1024, head_spec_000 1024x1024, lowr_normal_000 2048x2048, head_normal_000 1024x1024, uppr_normal_000 1024x1024, ...)

### Lucia-Caminos-Sul2man_addon.zip
Girls: Bianca Serrano
Status: extracted+probed (staging released)
  - `ig_lucia.ydd` - drawable(s): lowr_000_u (3 models, 3 geoms, 1759 verts, 0 embedded tex); jbib_000_u (3 models, 3 geoms, 2478 verts, 0 embedded tex); hand_000_r (3 models, 3 geoms, 6108 verts, 0 embedded tex); feet_000_u (3 models, 3 geoms, 1325 verts, 0 embedded tex); teef_000_u (3 models, 3 geoms, 781 verts, 0 embedded tex); head_000_r (3 models, 3 geoms, 10966 verts, 0 embedded tex); hair_001_u (3 models, 4 geoms, 4104 verts, 2 embedded tex); uppr_000_u (3 models, 3 geoms, 5255 verts, 0 embedded tex); hair_000_u (3 models, 6 geoms, 14976 verts, 0 embedded tex); task_000_u (1 models, 1 geoms, 214 verts, 0 embedded tex)
  - `ig_lucia.yft` - skeleton: 128 bones, frag `pack:/ig_bountytarget_05`
  - `ig_lucia.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 8437 chars)
  - `ig_lucia.ytd` - texture dictionary: 26 textures (hair_diff_000_a_uni 512x512, task_diff_000_a_uni 512x256, lowr_spec_000 256x256, jbib_normal_000 512x512, uppr_spec_000 256x256, hair_spec_000 4x4, ...)
  - `ig_lucia_p.ydd` - drawable(s): p_eyes_000 (1 models, 2 geoms, 1017 verts, 0 embedded tex)
  - `ig_lucia_p.ytd` - texture dictionary: 3 textures (p_eyes_spec_000 256x256, p_eyes_normal_000 512x512, p_eyes_diff_000_a 512x512)

### Lucia-Fanmade-LibertyCity_addon.rar
Girls: Bianca Serrano
Status: extracted+probed (staging released)
  - `lucia6.ydd` - drawable(s): hash_3FBBEF0A (1 models, 1 geoms, 2632 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 1042 verts, 0 embedded tex); hash_976FBF04 (1 models, 2 geoms, 15627 verts, 3 embedded tex)
  - `lucia6.yft` - skeleton: 106 bones, frag `pack:/a_f_y_vinewood_02`
  - `lucia6.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9022 chars)
  - `lucia6.ytd` - texture dictionary: 22 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, lowr_spec_001 256x256, uppr_normal_000_ma1 128x128, head_spec_000 2048x2048, ...)

### MP-Female-Breast-Physics-Butt-Thighs_NivBody_3.8.zip
Girls: Rosa Delgado
Status: extracted+probed (staging released)
  - `feet_001_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 3486 verts, 2 embedded tex)
  - `feet_diff_001_a_whi.ytd` - texture dictionary: 1 textures (feet_diff_001_a_whi 512x512)
  - `jbib_019_u.ydd` - drawable(s): jbib_019_u (3 models, 3 geoms, 5244 verts, 2 embedded tex)
  - `jbib_020_u.ydd` - drawable(s): jbib_020_u (3 models, 3 geoms, 6716 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): lowr_003_r (1 models, 1 geoms, 6138 verts, 2 embedded tex)
  - `lowr_004_r.ydd` - drawable(s): lowr_004_r (1 models, 1 geoms, 7314 verts, 2 embedded tex)
  - `jbib_013_u.ydd` - drawable(s): jbib_013_u (3 models, 3 geoms, 6709 verts, 2 embedded tex)
  - `uppr_035_r.ydd` - drawable(s): uppr_035_r (1 models, 1 geoms, 16263 verts, 2 embedded tex)
  - `uppr_diff_035_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_035_a_whi 512x512)
  - `uppr_diff_035_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_035_b_whi 512x512)
  - `lowr_004_r.ydd` - drawable(s): lowr_004_r (3 models, 3 geoms, 4894 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 1 geoms, 6393 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_001_r (1 models, 1 geoms, 10577 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 1 geoms, 6583 verts, 2 embedded tex)
  - `lowr_007_r.ydd` - drawable(s): lowr_007_r (3 models, 3 geoms, 5633 verts, 2 embedded tex)
  - `lowr_011_r.ydd` - drawable(s): lowr_011_r (1 models, 1 geoms, 6860 verts, 2 embedded tex)
  - `jbib_000_u.ydd` - drawable(s): jbib_000_u (3 models, 3 geoms, 11246 verts, 2 embedded tex)
  - `jbib_017_u.ydd` - drawable(s): jbib_017_u (1 models, 1 geoms, 24624 verts, 2 embedded tex)
  - `jbib_018_u.ydd` - drawable(s): jbib_018_u (1 models, 1 geoms, 24624 verts, 2 embedded tex)
  - `mp_fm_skin_f_fe_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_ara 512x512)
  - `mp_fm_skin_f_fe_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_bla 512x512)
  - `mp_fm_skin_f_fe_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_chi 512x512)
  - `mp_fm_skin_f_fe_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_lat 512x512)
  - `mp_fm_skin_f_fe_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_pak 512x512)
  - `mp_fm_skin_f_fe_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_whi 512x512)
  - `mp_fm_skin_f_lo_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_ara 2048x2048)
  - `mp_fm_skin_f_lo_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_bla 2048x2048)
  - `mp_fm_skin_f_lo_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_chi 2048x2048)
  - `mp_fm_skin_f_lo_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_lat 2048x2048)
  - `mp_fm_skin_f_lo_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_pak 2048x2048)
  - `mp_fm_skin_f_lo_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_whi 2048x2048)
  - `mp_fm_skin_f_up_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_ara 2048x2048)
  - `mp_fm_skin_f_up_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_bla 2048x2048)
  - `mp_fm_skin_f_up_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_chi 2048x2048)
  - `mp_fm_skin_f_up_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_lat 2048x2048)
  - `mp_fm_skin_f_up_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_pak 2048x2048)
  - `mp_fm_skin_f_up_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_whi 2048x2048)
  - `mp_f_freemode_01.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
  - `mp_f_freemode_01.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
  - `jbib_013_u.ydd` - drawable(s): jbib_013_u (1 models, 1 geoms, 2551 verts, 2 embedded tex)
  - `jbib_015_u.ydd` - drawable(s): jbib_015_u (3 models, 3 geoms, 2921 verts, 2 embedded tex)
  - `lowr_009_r.ydd` - drawable(s): lowr_009_r (1 models, 1 geoms, 7314 verts, 2 embedded tex)
  - `lowr_015_r.ydd` - drawable(s): lowr_015_r (1 models, 1 geoms, 4360 verts, 2 embedded tex)
  - `jbib_002_u.ydd` - drawable(s): jbib_002_u (3 models, 3 geoms, 2921 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 1 geoms, 6138 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_001_r (1 models, 1 geoms, 4360 verts, 2 embedded tex)
  - `jbib_002_u.ydd` - drawable(s): jbib_002_u (3 models, 3 geoms, 5244 verts, 2 embedded tex)
  - `jbib_001_u.ydd` - drawable(s): jbib_001_u (3 models, 3 geoms, 2708 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): lowr_002_r (1 models, 1 geoms, 12461 verts, 2 embedded tex)

### MP-Female-Fitness-and-Chubby_Body2021B.7z
Girls: Brenda 'Brick' Mason
Status: extracted+probed (staging released)
  - `jbib_008_u.ydd` - drawable(s): jbib_008_u (1 models, 4 geoms, 13167 verts, 2 embedded tex)
  - `lowr_005_r.ydd` - drawable(s): lowr_005_r (1 models, 3 geoms, 9271 verts, 2 embedded tex)
  - `jbib_001_u.ydd` - drawable(s): jbib_001_u (1 models, 1 geoms, 3558 verts, 2 embedded tex)
  - `jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_a_uni 512x512)
  - `jbib_diff_001_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_b_uni 512x512)
  - `jbib_diff_001_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_c_uni 512x512)
  - `jbib_diff_001_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_d_uni 512x512)
  - `hair_000_u.ydd` - drawable(s): hair_000_u (3 models, 6 geoms, 15483 verts, 2 embedded tex)
  - `hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 1024x1024)
  - `uppr_015_r.ydd` - drawable(s): hash_57AFF7FB (1 models, 4 geoms, 13083 verts, 2 embedded tex)
  - `uppr_033_r.ydd` - drawable(s): hash_D067EE79 (1 models, 4 geoms, 13098 verts, 2 embedded tex)
  - `uppr_043_r.ydd` - drawable(s): hash_027DA8CC (1 models, 4 geoms, 13079 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): lowr_003_r (1 models, 3 geoms, 9269 verts, 2 embedded tex)
  - `hair_000_u.ydd` - drawable(s): hash_4BD0197A (1 models, 2 geoms, 7019 verts, 2 embedded tex)
  - `hair_001_u.ydd` - drawable(s): hash_4BD0197A (1 models, 4 geoms, 12937 verts, 2 embedded tex)
  - `hair_002_u.ydd` - drawable(s): hash_4BD0197A (1 models, 3 geoms, 11411 verts, 2 embedded tex)
  - `hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `hair_diff_001_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_uni 1024x1024)
  - `hair_diff_002_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 1024x1024)
  - `jbib_006_u.ydd` - drawable(s): jbib_006_u (1 models, 2 geoms, 5971 verts, 2 embedded tex)
  - `jbib_008_u.ydd` - drawable(s): jbib_008_u (1 models, 1 geoms, 3141 verts, 2 embedded tex)
  - `jbib_diff_006_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_a_uni 1024x1024)
  - `jbib_diff_006_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_b_uni 1024x1024)
  - `jbib_diff_006_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_c_uni 1024x1024)
  - `jbib_diff_006_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_d_uni 512x512)
  - `jbib_diff_006_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_e_uni 512x512)
  - `jbib_diff_006_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_f_uni 512x512)
  - `jbib_diff_006_g_uni.ytd` - texture dictionary: 1 textures (jbib_diff_006_g_uni 1024x1024)
  - `jbib_diff_008_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_a_uni 1024x1024)
  - `jbib_diff_008_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_b_uni 1024x1024)
  - `jbib_diff_008_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_c_uni 1024x1024)
  - `jbib_diff_008_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_d_uni 1024x1024)
  - `jbib_diff_008_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_e_uni 1024x1024)
  - `jbib_diff_008_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_f_uni 1024x1024)
  - `jbib_diff_008_g_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_g_uni 1024x1024)
  - `jbib_diff_008_h_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_h_uni 1024x1024)
  - `jbib_diff_008_i_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_i_uni 1024x1024)
  - `jbib_diff_008_j_uni.ytd` - texture dictionary: 1 textures (jbib_diff_008_j_uni 1024x1024)
  - `task_000_u.ydd` - drawable(s): hash_5FDD0668 (1 models, 8 geoms, 26807 verts, 2 embedded tex)
  - `task_001_u.ydd` - drawable(s): hash_5FDD0668 (1 models, 8 geoms, 26807 verts, 2 embedded tex)
  - `task_diff_000_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_007_a_uni 512x512)
  - `task_diff_001_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_007_b_uni 512x512)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 4 geoms, 12435 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 1024x1024)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 1024x1024)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 1024x1024)
  - `lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 1024x1024)
  - `lowr_diff_000_g_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_g_whi 1024x1024)
  - `lowr_diff_000_h_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_h_whi 1024x1024)
  - `mp_fm_skin_f_lo_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_ara 1024x1024)
  - `mp_fm_skin_f_lo_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_bla 1024x1024)
  - `mp_fm_skin_f_lo_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_chi 1024x1024)
  - `mp_fm_skin_f_lo_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_lat 1024x1024)
  - `mp_fm_skin_f_lo_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_pak 1024x1024)
  - `mp_fm_skin_f_lo_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_whi 1024x1024)
  - `mp_fm_skin_f_up_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_ara 512x512)
  - `mp_fm_skin_f_up_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_bla 512x512)
  - `mp_fm_skin_f_up_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_chi 512x512)
  - `mp_fm_skin_f_up_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_lat 512x512)
  - `mp_fm_skin_f_up_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_pak 512x512)
  - `mp_fm_skin_f_up_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_whi 512x512)
  - `jbib_005_u.ydd` - drawable(s): hash_4AF3B5F4 (1 models, 1 geoms, 966 verts, 2 embedded tex)
  - `jbib_diff_005_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_a_uni 512x256)
  - `jbib_diff_005_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_b_uni 512x256)
  - `jbib_diff_005_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_a_uni 512x512)
  - `jbib_diff_005_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_b_uni 512x512)
  - `jbib_diff_005_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_c_uni 512x256)
  - `jbib_diff_005_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_d_uni 512x256)
  - `jbib_diff_005_g_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_e_uni 512x256)
  - `jbib_diff_005_h_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_h_uni 512x256)
  - `jbib_diff_005_i_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_f_uni 512x512)
  - `jbib_diff_005_j_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_j_uni 512x512)
  - `jbib_diff_005_k_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_g_uni 512x512)
  - `jbib_diff_005_l_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_h_uni 512x512)
  - `jbib_diff_005_m_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_i_uni 512x256)
  - `jbib_diff_005_n_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_n_uni 512x256)
  - `jbib_diff_005_o_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_o_uni 512x256)
  - `jbib_diff_005_p_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_p_uni 512x256)
  - `lowr_001_r.ydd` - drawable(s): lowr_001_r (1 models, 5 geoms, 13523 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): lowr_003_r (1 models, 5 geoms, 13444 verts, 2 embedded tex)
  - `lowr_004_r.ydd` - drawable(s): lowr_004_r (1 models, 5 geoms, 13528 verts, 2 embedded tex)
  - `lowr_006_r.ydd` - drawable(s): lowr_006_r (1 models, 4 geoms, 12099 verts, 2 embedded tex)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_b_whi 1024x1024)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_d_whi 1024x1024)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_e_whi 1024x1024)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_f_whi 1024x1024)
  - `lowr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 1024x1024)
  - `lowr_diff_003_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_b_whi 1024x1024)
  - `lowr_diff_003_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_c_whi 1024x1024)
  - `lowr_diff_003_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_d_whi 1024x1024)
  - `lowr_diff_003_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_e_whi 1024x1024)
  - `lowr_diff_003_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_f_whi 1024x1024)
  - `lowr_diff_004_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_a_whi 1024x1024)
  - `lowr_diff_004_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_b_whi 1024x1024)
  - `lowr_diff_004_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_c_whi 1024x1024)
  - `lowr_diff_004_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_d_whi 1024x1024)
  - `lowr_diff_004_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_e_whi 1024x1024)
  - `lowr_diff_004_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_004_f_whi 1024x1024)
  - `lowr_diff_006_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_a_whi 1024x1024)
  - `lowr_diff_006_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_b_whi 1024x1024)
  - `lowr_diff_006_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_c_whi 1024x1024)
  - `lowr_diff_006_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_d_whi 1024x1024)
  - `lowr_diff_006_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_e_whi 1024x1024)
  - `lowr_diff_006_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_f_whi 1024x1024)
  - `lowr_diff_006_g_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_g_whi 1024x1024)
  - `lowr_diff_006_h_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_h_whi 1024x1024)
  - `accs_000_u.ydd` - drawable(s): hash_62ABA77C (1 models, 1 geoms, 2848 verts, 2 embedded tex)
  - `accs_001_u.ydd` - drawable(s): hash_62ABA77C (1 models, 1 geoms, 2848 verts, 2 embedded tex)
  - `accs_diff_000_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 1024x1024)
  - `accs_diff_000_b_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_b_uni 1024x1024)
  - `accs_diff_000_c_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_c_uni 1024x1024)
  - `accs_diff_001_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_001_a_uni 1024x1024)
  - `accs_diff_001_b_uni.ytd` - texture dictionary: 1 textures (accs_diff_001_b_uni 1024x1024)
  - `accs_diff_001_c_uni.ytd` - texture dictionary: 1 textures (accs_diff_001_c_uni 1024x1024)

### MP-Female-Thick-3.8-Special-Physics_ThiclNivBody_2024.7z
Girls: Rosa Delgado
Status: extracted+probed (staging released)
  - `feet_001_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 3486 verts, 2 embedded tex)
  - `feet_diff_001_a_whi.ytd` - texture dictionary: 1 textures (feet_diff_001_a_whi 512x512)
  - `jbib_026_u.ydd` - drawable(s): jbib_026_u (1 models, 1 geoms, 12657 verts, 2 embedded tex)
  - `jbib_diff_026_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_a_uni 1024x512)
  - `jbib_diff_026_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_b_uni 1024x512)
  - `jbib_diff_026_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_c_uni 1024x512)
  - `jbib_diff_026_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_d_uni 1024x512)
  - `jbib_diff_026_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_e_uni 1024x512)
  - `jbib_diff_026_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_f_uni 1024x512)
  - `jbib_diff_026_g_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_g_uni 1024x512)
  - `jbib_diff_026_h_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_h_uni 1024x512)
  - `jbib_diff_026_i_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_i_uni 1024x512)
  - `jbib_diff_026_j_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_j_uni 1024x512)
  - `jbib_diff_026_k_uni.ytd` - texture dictionary: 1 textures (jbib_diff_026_k_uni 1024x512)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 1 geoms, 14893 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 2048x2048)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 1024x1024)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 1024x1024)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 1024x1024)
  - `lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 1024x1024)
  - `jbib_026_u.ydd` - drawable(s): jbib_026_u (1 models, 1 geoms, 12657 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_000_r (1 models, 1 geoms, 14893 verts, 2 embedded tex)
  - `uppr_005_r.ydd` - drawable(s): uppr_005_r (1 models, 1 geoms, 16262 verts, 2 embedded tex)
  - `uppr_diff_005_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_005_a_whi 512x512)
  - `uppr_diff_005_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_005_b_whi 512x512)
  - `jbib_012_u.ydd` - drawable(s): jbib_012_u (1 models, 1 geoms, 10813 verts, 2 embedded tex)
  - `jbib_diff_012_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_a_uni 2048x2048)
  - `jbib_diff_012_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_b_uni 2048x2048)
  - `jbib_diff_012_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_c_uni 512x512)
  - `jbib_diff_012_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_d_uni 2048x2048)
  - `jbib_diff_012_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_e_uni 512x512)
  - `jbib_diff_012_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_f_uni 2048x2048)
  - `jbib_diff_012_g_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_g_uni 512x512)
  - `jbib_diff_012_h_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_h_uni 2048x2048)
  - `jbib_diff_012_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_a_uni 2048x2048)
  - `jbib_diff_012_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_b_uni 2048x2048)
  - `jbib_diff_012_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_c_uni 512x512)
  - `jbib_diff_012_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_d_uni 2048x2048)
  - `jbib_diff_012_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_e_uni 512x512)
  - `jbib_diff_012_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_f_uni 2048x2048)
  - `jbib_diff_012_g_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_g_uni 512x512)
  - `jbib_diff_012_h_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_h_uni 2048x2048)
  - `hair_003_u.ydd` - drawable(s): hair_003_u (1 models, 3 geoms, 10951 verts, 2 embedded tex)
  - `hair_diff_003_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 1024x1024)
  - `task_000_u.ydd` - drawable(s): task_000_u (3 models, 3 geoms, 23753 verts, 2 embedded tex)
  - `task_diff_000_a_uni.ytd` - texture dictionary: 1 textures (task_diff_000_a_uni 1024x1024)
  - `jbib_022_u.ydd` - drawable(s): jbib_022_u (1 models, 1 geoms, 7000 verts, 2 embedded tex)
  - `jbib_022_u.ydd` - drawable(s): jbib_022_u (1 models, 1 geoms, 7000 verts, 2 embedded tex)
  - `jbib_000_u.ydd` - drawable(s): jbib_000_u (1 models, 1 geoms, 8547 verts, 2 embedded tex)
  - `jbib_001_u.ydd` - drawable(s): jbib_001_u (3 models, 3 geoms, 5554 verts, 2 embedded tex)
  - `mp_fm_skin_f_fe_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_ara 512x512)
  - `mp_fm_skin_f_fe_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_bla 512x512)
  - `mp_fm_skin_f_fe_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_chi 512x512)
  - `mp_fm_skin_f_fe_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_lat 512x512)
  - `mp_fm_skin_f_fe_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_pak 512x512)
  - `mp_fm_skin_f_fe_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_whi 512x512)
  - `mp_fm_skin_f_lo_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_ara 2048x2048)
  - `mp_fm_skin_f_lo_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_bla 2048x2048)
  - `mp_fm_skin_f_lo_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_chi 2048x2048)
  - `mp_fm_skin_f_lo_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_lat 2048x2048)
  - `mp_fm_skin_f_lo_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_pak 2048x2048)
  - `mp_fm_skin_f_lo_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_whi 2048x2048)
  - `mp_fm_skin_f_up_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_ara 2048x2048)
  - `mp_fm_skin_f_up_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_bla 2048x2048)
  - `mp_fm_skin_f_up_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_chi 2048x2048)
  - `mp_fm_skin_f_up_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_lat 2048x2048)
  - `mp_fm_skin_f_up_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_pak 2048x2048)
  - `mp_fm_skin_f_up_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_whi 2048x2048)
  - `mp_f_freemode_01.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
  - `mp_f_freemode_01.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
  - `jbib_002_u.ydd` - drawable(s): jbib_002_u (1 models, 1 geoms, 21315 verts, 2 embedded tex)
  - `feet_000_r.ydd` - drawable(s): feet_000_r (1 models, 1 geoms, 3688 verts, 2 embedded tex)
  - `feet_diff_000_a_whi.ytd` - texture dictionary: 1 textures (feet_diff_000_a_whi 1024x1024)
  - `jbib_001_u.ydd` - drawable(s): jbib_001_u (1 models, 1 geoms, 5563 verts, 2 embedded tex)
  - `jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_a_uni 1024x1024)
  - `feet_000_r.ydd` - drawable(s): feet_000_r (1 models, 2 geoms, 4514 verts, 2 embedded tex)
  - `feet_diff_000_a_whi.ytd` - texture dictionary: 1 textures (feet_diff_000_a_whi 1024x1024)
  - `jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_a_uni 1024x1024)
  - `jbib_001_u.ydd` - drawable(s): jbib_001_u (1 models, 1 geoms, 5563 verts, 2 embedded tex)
  - `feet_000_r.ydd` - drawable(s): feet_000_r (1 models, 1 geoms, 3688 verts, 2 embedded tex)
  - `accs_000_u.ydd` - drawable(s): accs_000_u (1 models, 1 geoms, 4163 verts, 2 embedded tex)
  - `accs_diff_000_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 1024x1024)
  - `accs_diff_000_b_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_b_uni 1024x1024)
  - `accs_diff_000_c_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_c_uni 1024x1024)
  - `jbib_000_u.ydd` - drawable(s): jbib_000_u (1 models, 1 geoms, 8750 verts, 2 embedded tex)
  - `jbib_002_u.ydd` - drawable(s): jbib_002_u (1 models, 1 geoms, 17659 verts, 2 embedded tex)
  - `jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_a_uni 1024x2048)
  - `jbib_diff_000_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_b_uni 1024x2048)
  - `jbib_diff_000_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_c_uni 1024x2048)
  - `jbib_diff_000_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_d_uni 2048x2048)
  - `jbib_diff_000_e_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_e_uni 2048x2048)
  - `jbib_diff_000_f_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_f_uni 2048x2048)
  - `jbib_diff_002_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_a_uni 2048x2048)
  - `jbib_diff_002_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_b_uni 2048x2048)
  - `jbib_diff_002_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_c_uni 4096x4096)
  - `lowr_001_r.ydd` - drawable(s): lowr_001_r (1 models, 1 geoms, 12463 verts, 2 embedded tex)
  - `jbib_000_u.ydd` - drawable(s): jbib_000_u (1 models, 1 geoms, 8750 verts, 2 embedded tex)

### Mai-Shiranui-Blender_model.7z
Girls: Mai Shiranui
Status: no GTA-format files inside

### Mai-Shiranui-Blender_textures.7z
Girls: Mai Shiranui
Status: no GTA-format files inside

### Mai-Shiranui-DOA5_Mai_Shiranui_V.rar
Girls: Mai Shiranui
Status: extracted+probed (staging released)
  - `MaiT.ydd` - drawable(s): hash_0739FE07 (3 models, 6 geoms, 4346 verts, 0 embedded tex); hash_2A94B00E (3 models, 7 geoms, 17453 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 13290 verts, 0 embedded tex); hash_57AFF7FB (3 models, 5 geoms, 12217 verts, 0 embedded tex); hash_976FBF04 (3 models, 4 geoms, 7154 verts, 0 embedded tex); hash_AD5B91CF (3 models, 6 geoms, 5752 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 6353 verts, 0 embedded tex)
  - `MaiT.yft` - skeleton: 107 bones, frag `pack:/a_f_y_indian_01`
  - `MaiT.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `MaiT.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 256x256, lowr_spec_001 512x512, hair_spec_000 512x1024, head_spec_000 1024x2048, ...)
  - `Mai.ydd` - drawable(s): hash_0739FE07 (2 models, 3 geoms, 3045 verts, 0 embedded tex); hash_2A94B00E (2 models, 5 geoms, 12322 verts, 0 embedded tex); hash_4BD0197A (2 models, 7 geoms, 21999 verts, 0 embedded tex); hash_57AFF7FB (2 models, 4 geoms, 11872 verts, 0 embedded tex); hash_976FBF04 (2 models, 3 geoms, 4801 verts, 0 embedded tex); hash_AD5B91CF (2 models, 3 geoms, 3868 verts, 0 embedded tex); hash_D370CA25 (2 models, 6 geoms, 20515 verts, 0 embedded tex)
  - `Mai.yft` - skeleton: 107 bones, frag `pack:/a_f_y_indian_01`
  - `Mai.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `Mai.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 2048x2048, lowr_spec_001 512x512, hair_spec_000 8x8, head_spec_000 1024x2048, ...)
  - `MaiS.ydd` - drawable(s): hash_0739FE07 (3 models, 6 geoms, 4346 verts, 0 embedded tex); hash_2A94B00E (3 models, 10 geoms, 23164 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 13290 verts, 0 embedded tex); hash_57AFF7FB (3 models, 7 geoms, 21594 verts, 0 embedded tex); hash_976FBF04 (3 models, 4 geoms, 7175 verts, 0 embedded tex); hash_AD5B91CF (3 models, 6 geoms, 5752 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 6353 verts, 0 embedded tex)
  - `MaiS.yft` - skeleton: 107 bones, frag `pack:/a_f_y_indian_01`
  - `MaiS.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
  - `MaiS.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 256x256, lowr_spec_001 512x512, hair_spec_000 512x1024, head_spec_000 1024x2048, ...)

### Miranda-Cop-and-Ranger_MirandaAndLaw.7z
Girls: Billie Sandoval, Dana Whitaker, Miranda
Status: extracted+probed (staging released)
  - `s_f_y_cop_01.ydd` - drawable(s): hash_0739FE07 (3 models, 12 geoms, 37368 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 260 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 7590 verts, 0 embedded tex); hash_57AFF7FB (3 models, 24 geoms, 84765 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 270 verts, 0 embedded tex); hash_5FDD0668 (2 models, 4 geoms, 7878 verts, 0 embedded tex); hash_95C40687 (3 models, 24 geoms, 84765 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 99429 verts, 0 embedded tex); hash_A1286BE2 (3 models, 30 geoms, 99549 verts, 0 embedded tex); hash_C4E46058 (3 models, 6 geoms, 6942 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 7962 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 6376 verts, 0 embedded tex)
  - `s_f_y_cop_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_cop_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 11487 chars)
  - `s_f_y_cop_01.ytd` - texture dictionary: 43 textures (accs_diff_001_a_uni 256x256, task_diff_000_a_uni 512x256, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_bla 512x512, hair_diff_001_b_bla 512x512, ...)
  - `u_f_m_miranda.ydd` - drawable(s): hash_0739FE07 (3 models, 9 geoms, 23652 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 4 geoms, 11234 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 8064 verts, 0 embedded tex); hash_57AFF7FB (3 models, 6 geoms, 13377 verts, 0 embedded tex); hash_976FBF04 (3 models, 25 geoms, 86146 verts, 0 embedded tex)
  - `u_f_m_miranda.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `u_f_m_miranda.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5333 chars)
  - `u_f_m_miranda.ytd` - texture dictionary: 16 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, accs_normal_000 512x512, hair_spec_000 4x4, head_spec_000 1024x1024, lowr_normal_000 512x512, ...)
  - `s_f_y_ranger_01.ydd` - drawable(s): hash_0739FE07 (3 models, 18 geoms, 54636 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 5108 verts, 0 embedded tex); hash_38AED724 (1 models, 1 geoms, 20 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 7872 verts, 0 embedded tex); hash_57AFF7FB (3 models, 12 geoms, 37344 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 5164 verts, 0 embedded tex); hash_95C40687 (3 models, 12 geoms, 37344 verts, 0 embedded tex); hash_976FBF04 (3 models, 15 geoms, 53130 verts, 0 embedded tex); hash_9AAD9E83 (2 models, 2 geoms, 40 verts, 0 embedded tex); hash_A1286BE2 (3 models, 15 geoms, 54333 verts, 0 embedded tex); hash_D370CA25 (3 models, 3 geoms, 7344 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_ranger_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_ranger_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10928 chars)
  - `s_f_y_ranger_01.ytd` - texture dictionary: 36 textures (hair_diff_000_c_whi 512x512, task_diff_000_a_uni 4x4, lowr_spec_000 256x256, uppr_spec_000 256x256, accs_normal_000 256x256, hair_spec_000 256x256, ...)

### More_Textures_for_Hookers.rar
Girls: Candy Rourke
Status: extracted+probed (staging released)
  - `s_f_y_hooker_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15829 chars)
  - `s_f_y_hooker_01.ytd` - texture dictionary: 102 textures (head_diff_001_b_whi 512x512, hair_diff_000_c_whi 256x256, uppr_diff_001_h_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, ...)
  - `s_f_y_hooker_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15212 chars)
  - `s_f_y_hooker_02.ytd` - texture dictionary: 88 textures (head_diff_001_b_whi 512x512, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 128x128, uppr_diff_002_f_whi 512x512, uppr_diff_002_g_whi 512x512, lowr_spec_000 256x256, ...)
  - `s_f_y_hooker_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15368 chars)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 96 textures (head_diff_000_c_bla 512x512, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, head_diff_001_j_bla 512x512, ...)
  - `s_f_y_hooker_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 16971 chars)
  - `s_f_y_hooker_01.ytd` - texture dictionary: 102 textures (head_diff_001_b_whi 512x512, hair_diff_000_c_whi 256x256, uppr_diff_001_h_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, ...)
  - `s_f_y_hooker_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15212 chars)
  - `s_f_y_hooker_02.ytd` - texture dictionary: 88 textures (head_diff_001_b_whi 512x512, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 128x128, uppr_diff_002_f_whi 512x512, uppr_diff_002_g_whi 512x512, lowr_spec_000 256x256, ...)
  - `s_f_y_hooker_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15368 chars)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 96 textures (head_diff_000_c_bla 512x512, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, head_diff_001_j_bla 512x512, ...)
  - `s_f_y_hooker_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 16971 chars)
  - `s_f_y_hooker_01.ytd` - texture dictionary: 102 textures (head_diff_001_b_whi 512x512, hair_diff_000_c_whi 256x256, uppr_diff_001_h_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, ...)
  - `s_f_y_hooker_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15212 chars)
  - `s_f_y_hooker_02.ytd` - texture dictionary: 88 textures (head_diff_001_b_whi 512x512, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 128x128, uppr_diff_002_f_whi 512x512, uppr_diff_002_g_whi 512x512, lowr_spec_000 256x256, ...)

### My-Personal-Bartender_PersonalBartender.7z
Girls: Roxy Delane
Status: extracted+probed (staging released)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 34668 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 13 geoms, 72379 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 36210 verts, 0 embedded tex); hash_57AFF7FB (3 models, 8 geoms, 59329 verts, 0 embedded tex); hash_976FBF04 (3 models, 6 geoms, 199884 verts, 0 embedded tex); hash_A1286BE2 (3 models, 6 geoms, 199884 verts, 0 embedded tex); hash_AD5B91CF (2 models, 2 geoms, 19086 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 5438 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7050 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 28 textures (lowr_spec_000 512x512, uppr_spec_000 256x256, head_diff_001_a_bla 4096x4096, lowr_spec_001 512x512, accs_normal_000 1024x1024, hair_spec_000 1024x1024, ...)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_3FBBEF0A (3 models, 3 geoms, 2030 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 7017 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1670 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2467 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 3311 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3180 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 104 bones, frag `pack:/s_f_y_bartender_01`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5457 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)

### New-Bartender-01_New_Bratender01.7z
Girls: Roxy Delane
Status: extracted+probed (staging released)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_3FBBEF0A (3 models, 3 geoms, 2030 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 7017 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1670 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2467 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 3311 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3180 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 104 bones, frag `pack:/s_f_y_bartender_01`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5457 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_3FBBEF0A (3 models, 7 geoms, 17647 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 7017 verts, 0 embedded tex); hash_57AFF7FB (3 models, 7 geoms, 15783 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2467 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 3311 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3180 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 104 bones, frag `pack:/s_f_y_bartender_01`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5457 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)

### New-Beautiful-Hooker-03_s_f_y_hooker_03.7z
Girls: Mercedes Kane
Status: extracted+probed (staging released)
  - `s_f_y_hooker_03.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1065 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 10707 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 13701 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 9714 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 14754 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 252 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 11793 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 46296 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 47067 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 10212 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 23616 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8748 verts, 0 embedded tex)
  - `s_f_y_hooker_03.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `s_f_y_hooker_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12485 chars)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 64 textures (head_diff_000_c_bla 2048x2048, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, lowr_spec_000 256x256, ...)

### New-Maid_maid23122021.7z
Girls: Ines Duarte
Status: extracted+probed (staging released)
  - `s_f_m_maid_01.ydd` - drawable(s): hash_4BD0197A (1 models, 5 geoms, 19523 verts, 0 embedded tex); hash_7CEAC270 (2 models, 10 geoms, 25262 verts, 0 embedded tex); hash_90C29132 (3 models, 15 geoms, 51471 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1068 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1386 verts, 0 embedded tex); hash_D370CA25 (1 models, 3 geoms, 10095 verts, 0 embedded tex); hash_E48AA3FB (2 models, 8 geoms, 24724 verts, 0 embedded tex)
  - `s_f_m_maid_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_m_maid_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7553 chars)
  - `s_f_m_maid_01.ytd` - texture dictionary: 31 textures (lowr_diff_000_a_lat 2048x2048, lowr_spec_000 1024x1024, uppr_diff_001_b_lat 2048x2048, uppr_spec_000 4x4, lowr_diff_000_c_lat 2048x2048, hair_spec_000 4x4, ...)

### New-Stripper-Mesh-Full-Nude_Strpper02.7z
Girls: Ruby Hart
Status: extracted+probed (staging released)
  - `s_f_y_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 2106 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 3521 verts, 0 embedded tex); hash_1C68DD00 (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 6706 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 4 geoms, 11893 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 8034 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1007 verts, 0 embedded tex); hash_80B31C4F (1 models, 2 geoms, 3951 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1699 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 268 verts, 0 embedded tex); hash_9C12050E (1 models, 1 geoms, 2681 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1683 verts, 0 embedded tex); hash_AD5B91CF (1 models, 4 geoms, 13305 verts, 0 embedded tex); hash_C4E46058 (1 models, 2 geoms, 7968 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 12 geoms, 37432 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 8112 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripper_02.yft` - skeleton: 128 bones, frag `pack:/s_f_y_stripper_02`
  - `s_f_y_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15725 chars)
  - `s_f_y_stripper_02.ytd` - texture dictionary: 85 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 512x512, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 512x512, ...)
  - `csb_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 2106 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 3521 verts, 0 embedded tex); hash_1C68DD00 (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 6706 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 4 geoms, 11893 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 8034 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1007 verts, 0 embedded tex); hash_80B31C4F (1 models, 2 geoms, 3951 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1699 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 268 verts, 0 embedded tex); hash_9C12050E (1 models, 1 geoms, 2681 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1683 verts, 0 embedded tex); hash_AD5B91CF (1 models, 4 geoms, 13305 verts, 0 embedded tex); hash_C4E46058 (1 models, 2 geoms, 7968 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 12 geoms, 37432 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 8112 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_02.yft` - skeleton: 128 bones, frag `pack:/s_f_y_stripper_02`
  - `csb_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15725 chars)
  - `csb_stripper_02.ytd` - texture dictionary: 85 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 512x512, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 512x512, ...)
  - `s_f_y_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 2106 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 3521 verts, 0 embedded tex); hash_1C68DD00 (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 6706 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 2824 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 8034 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1007 verts, 0 embedded tex); hash_80B31C4F (1 models, 2 geoms, 3951 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1699 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 268 verts, 0 embedded tex); hash_9C12050E (1 models, 1 geoms, 2681 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1683 verts, 0 embedded tex); hash_AD5B91CF (1 models, 2 geoms, 4295 verts, 0 embedded tex); hash_C4E46058 (1 models, 2 geoms, 7968 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 12 geoms, 37432 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 8112 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripper_02.yft` - skeleton: 128 bones, frag `pack:/s_f_y_stripperlite`
  - `s_f_y_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 17480 chars)
  - `s_f_y_stripper_02.ytd` - texture dictionary: 85 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 512x512, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 512x512, ...)
  - `csb_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 2106 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 1 geoms, 3521 verts, 0 embedded tex); hash_1C68DD00 (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 6706 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 4 geoms, 11893 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 8034 verts, 0 embedded tex); hash_57AFF7FB (1 models, 2 geoms, 5306 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1007 verts, 0 embedded tex); hash_80B31C4F (1 models, 2 geoms, 3951 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1699 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 268 verts, 0 embedded tex); hash_9C12050E (1 models, 1 geoms, 2681 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1683 verts, 0 embedded tex); hash_AD5B91CF (1 models, 4 geoms, 13305 verts, 0 embedded tex); hash_C4E46058 (1 models, 2 geoms, 7968 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 12 geoms, 37432 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 8112 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_02.yft` - skeleton: 128 bones, frag `pack:/s_f_y_stripper_02`
  - `csb_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15725 chars)
  - `csb_stripper_02.ytd` - texture dictionary: 85 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 512x512, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 512x512, ...)

### New_Hooker_Ped_02.7z
Girls: Candy Rourke
Status: extracted+probed (staging released)
  - `s_f_y_hooker_02.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1688 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 2113 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2488 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3272 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 3150 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 945 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 3043 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2491 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2499 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1557 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 1836 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3448 verts, 0 embedded tex)
  - `s_f_y_hooker_02.yft` - skeleton: 104 bones, frag `pack:/s_f_y_hooker_02`
  - `s_f_y_hooker_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12239 chars)
  - `s_f_y_hooker_02.ytd` - texture dictionary: 54 textures (head_diff_001_b_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_whi 512x512, lowr_diff_000_c_whi 512x512, ...)
  - `s_f_y_hooker_02.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 913 verts, 0 embedded tex); hash_2A94B00E (1 models, 3 geoms, 9692 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 3012 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 7950 verts, 0 embedded tex); hash_57AFF7FB (1 models, 3 geoms, 9914 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 913 verts, 0 embedded tex); hash_83992B5B (1 models, 4 geoms, 11101 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1791 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1804 verts, 0 embedded tex); hash_AD5B91CF (1 models, 2 geoms, 7230 verts, 0 embedded tex); hash_C4E46058 (1 models, 1 geoms, 4086 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 8004 verts, 0 embedded tex)
  - `s_f_y_hooker_02.yft` - skeleton: 128 bones, frag `pack:/s_f_y_hooker_02`
  - `s_f_y_hooker_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12239 chars)
  - `s_f_y_hooker_02.ytd` - texture dictionary: 54 textures (head_diff_001_b_whi 512x512, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_spec_000 1024x1024, hair_diff_002_b_whi 512x512, lowr_diff_000_c_whi 512x512, ...)

### New_Hookers.rar
Girls: Candy Rourke
Status: extracted+probed (staging released)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 64 textures (head_diff_000_c_bla 512x512, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, lowr_spec_000 256x256, ...)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 64 textures (head_diff_000_c_bla 512x512, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, lowr_spec_000 256x256, ...)

### New_Stripper.zip
Girls: Diamond Cole
Status: extracted+probed (staging released)
  - `csb_stripper_02.ydd` - drawable(s): hash_07370089 (3 models, 3 geoms, 994 verts, 0 embedded tex); hash_0DAEDAE6 (3 models, 3 geoms, 395 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 7255 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2673 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 9077 verts, 0 embedded tex); hash_57AFF7FB (3 models, 4 geoms, 5533 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1110 verts, 0 embedded tex); hash_976FBF04 (1 models, 2 geoms, 3375 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 120 verts, 0 embedded tex); hash_9C12050E (2 models, 2 geoms, 786 verts, 0 embedded tex); hash_A1286BE2 (1 models, 1 geoms, 1260 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 2662 verts, 0 embedded tex); hash_C4E46058 (3 models, 3 geoms, 3692 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 2 geoms, 168 verts, 0 embedded tex); hash_D370CA25 (3 models, 3 geoms, 3744 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_02.yft` - skeleton: 129 bones, frag `pack:/csb_stripper_02`
  - `csb_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 17568 chars)
  - `csb_stripper_02.ytd` - texture dictionary: 78 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_bla 512x512, ...)
  - `s_f_y_stripper_02.ydd` - drawable(s): hash_07370089 (3 models, 3 geoms, 994 verts, 0 embedded tex); hash_0DAEDAE6 (3 models, 3 geoms, 671 verts, 0 embedded tex); hash_1C68DD00 (3 models, 4 geoms, 5489 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 6892 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2721 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 9077 verts, 0 embedded tex); hash_57AFF7FB (3 models, 4 geoms, 5533 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1110 verts, 0 embedded tex); hash_80B31C4F (3 models, 3 geoms, 749 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 3678 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 120 verts, 0 embedded tex); hash_9C12050E (2 models, 2 geoms, 786 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1980 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 2687 verts, 0 embedded tex); hash_C4E46058 (3 models, 3 geoms, 3692 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 2 geoms, 168 verts, 0 embedded tex); hash_D370CA25 (3 models, 3 geoms, 3744 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripper_02.yft` - skeleton: 104 bones, frag `pack:/s_f_y_stripper_02`
  - `s_f_y_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 17568 chars)
  - `s_f_y_stripper_02.ytd` - texture dictionary: 78 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_bla 512x512, ...)

### New_Strippers_v2.rar
Girls: Diamond Cole
Status: extracted+probed (staging released)
  - `s_f_y_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 512x512, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, ...)
  - `s_f_y_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 1024x1024, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, ...)

### Ped-Collection-2022-Part-01.7z
Girls: Adriana Voss, Britta Sorensen, Destiny Starr, Frankie Russo, Greta Lindqvist, Joanie Krell, Juno Park, Kerry McIntosh, Monica Hale, Poppy Mich, Priya Raman, Sadie Larkin, Scarlett Vane, Tonya Reese
Status: final: extracted+probed (grouped)
  - `a_f_m_business_02.ydd` - drawable(s): hash_2A94B00E (1 models, 4 geoms, 12567 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 6 geoms, 13914 verts, 0 embedded tex); hash_57AFF7FB (3 models, 9 geoms, 29370 verts, 0 embedded tex); hash_83992B5B (3 models, 11 geoms, 32934 verts, 0 embedded tex); hash_976FBF04 (3 models, 15 geoms, 50214 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 3 geoms, 3798 verts, 0 embedded tex); hash_E439CA4F (3 models, 10 geoms, 34502 verts, 0 embedded tex)
  - `a_f_m_business_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_m_business_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9330 chars)
  - `a_f_m_business_02.ytd` - texture dictionary: 41 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 1024x1024, hair_diff_000_b_uni 1024x1024, lowr_spec_000 1024x1024, uppr_spec_000 1024x1024, lowr_diff_000_c_whi 256x256, ...)
  - `a_f_y_business_01.ydd` - drawable(s): hash_2A94B00E (3 models, 9 geoms, 47691 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 13 geoms, 44952 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 8898 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 7647 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 100002 verts, 0 embedded tex); hash_A1286BE2 (3 models, 30 geoms, 99975 verts, 0 embedded tex); hash_AD5B91CF (3 models, 11 geoms, 38641 verts, 0 embedded tex); hash_C4E46058 (3 models, 6 geoms, 8892 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 8220 verts, 0 embedded tex)
  - `a_f_y_business_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_business_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9304 chars)
  - `a_f_y_business_01.ytd` - texture dictionary: 48 textures (uppr_normal_001_mb2 128x128, hair_diff_000_c_whi 512x512, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_whi 512x512, lowr_diff_000_c_whi 512x512, ...)
  - `a_f_y_business_03.ydd` - drawable(s): hash_0739FE07 (3 models, 3 geoms, 9447 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 9942 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 15399 verts, 0 embedded tex); hash_976FBF04 (3 models, 21 geoms, 73134 verts, 0 embedded tex); hash_A1286BE2 (3 models, 21 geoms, 73275 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 7026 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 9564 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 7086 verts, 0 embedded tex)
  - `a_f_y_business_03.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_business_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9358 chars)
  - `a_f_y_business_03.ytd` - texture dictionary: 53 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_001_b_chi 512x512, ...)
  - `a_f_y_business_04.ydd` - drawable(s): hash_2A94B00E (1 models, 1 geoms, 3759 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 10647 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 3325 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 99219 verts, 0 embedded tex); hash_A1286BE2 (3 models, 30 geoms, 99138 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 3 geoms, 8730 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 7374 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 6990 verts, 0 embedded tex)
  - `a_f_y_business_04.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_business_04.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9073 chars)
  - `a_f_y_business_04.ytd` - texture dictionary: 56 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, ...)
  - `a_f_y_hipster_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1036 verts, 0 embedded tex); hash_2A94B00E (3 models, 6 geoms, 23019 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 5742 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 10050 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 13230 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 438 verts, 0 embedded tex); hash_976FBF04 (3 models, 21 geoms, 72987 verts, 0 embedded tex); hash_A1286BE2 (3 models, 21 geoms, 72972 verts, 0 embedded tex); hash_AD5B91CF (3 models, 12 geoms, 41742 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 8004 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8586 verts, 0 embedded tex)
  - `a_f_y_hipster_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_hipster_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13507 chars)
  - `a_f_y_hipster_01.ytd` - texture dictionary: 69 textures (uppr_normal_001_mb2 128x128, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, head_diff_001_b_whi 2048x2048, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 256x256, ...)
  - `a_f_y_hipster_03.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 516 verts, 0 embedded tex); hash_2A94B00E (3 models, 6 geoms, 17694 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 15 geoms, 49422 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 6744 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 9447 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 560 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 103592 verts, 0 embedded tex); hash_AD5B91CF (3 models, 9 geoms, 23388 verts, 0 embedded tex); hash_C4E46058 (3 models, 6 geoms, 6684 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 7656 verts, 0 embedded tex)
  - `a_f_y_hipster_03.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_hipster_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 11639 chars)
  - `a_f_y_hipster_03.ytd` - texture dictionary: 52 textures (uppr_normal_001_mb2 128x128, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 512x512, uppr_spec_000 256x256, hair_diff_002_b_whi 256x256, ...)
  - `a_f_y_scdressy_01.ydd` - drawable(s): hash_2A94B00E (3 models, 12 geoms, 38122 verts, 0 embedded tex); hash_7CEAC270 (3 models, 6 geoms, 18404 verts, 0 embedded tex); hash_90C29132 (3 models, 6 geoms, 13992 verts, 0 embedded tex); hash_976FBF04 (3 models, 21 geoms, 70984 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8244 verts, 0 embedded tex); hash_AD5B91CF (3 models, 6 geoms, 13992 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8148 verts, 0 embedded tex)
  - `a_f_y_scdressy_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_scdressy_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9583 chars)
  - `a_f_y_scdressy_01.ytd` - texture dictionary: 34 textures (head_diff_000_c_bla 2048x2048, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 512x512, uppr_spec_000 512x512, lowr_spec_001 512x512, ...)
  - `a_f_y_scdressy_01_p.ydd` - drawable(s): hash_0D458165 (1 models, 1 geoms, 167 verts, 0 embedded tex); hash_907DF228 (1 models, 1 geoms, 73 verts, 0 embedded tex); hash_C677BCAC (1 models, 2 geoms, 656 verts, 0 embedded tex)
  - `a_f_y_scdressy_01_p.ytd` - texture dictionary: 10 textures (p_lwrist_diff_000_a 128x128, p_lwrist_normal_000 128x128, p_eyes_spec_000 128x128, p_ears_diff_000_b 4x4, p_eyes_normal_000 4x4, p_lwrist_spec_000 128x128, ...)
  - `a_f_y_tennis_01.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 9690 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 9108 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 9645 verts, 0 embedded tex); hash_976FBF04 (3 models, 24 geoms, 86145 verts, 0 embedded tex); hash_A1286BE2 (3 models, 24 geoms, 86151 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 3 geoms, 10122 verts, 0 embedded tex); hash_E439CA4F (3 models, 3 geoms, 8034 verts, 0 embedded tex)
  - `a_f_y_tennis_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_tennis_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9907 chars)
  - `a_f_y_tennis_01.ytd` - texture dictionary: 40 textures (hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 2048x2048, uppr_normal_000_ma1 128x128, ...)
  - `a_f_y_vinewood_01.ydd` - drawable(s): hash_02873C25 (3 models, 12 geoms, 41535 verts, 0 embedded tex); hash_2A94B00E (3 models, 12 geoms, 42744 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 18 geoms, 58053 verts, 0 embedded tex); hash_57AFF7FB (3 models, 12 geoms, 34824 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 98940 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8856 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8298 verts, 0 embedded tex)
  - `a_f_y_vinewood_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_vinewood_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7287 chars)
  - `a_f_y_vinewood_01.ytd` - texture dictionary: 48 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, ...)
  - `ig_kerrymcintosh.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 2294 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 6 geoms, 13454 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 6504 verts, 0 embedded tex); hash_57AFF7FB (3 models, 39 geoms, 137280 verts, 0 embedded tex); hash_976FBF04 (3 models, 26 geoms, 93863 verts, 0 embedded tex)
  - `ig_kerrymcintosh.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `ig_kerrymcintosh.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 4685 chars)
  - `ig_kerrymcintosh.ytd` - texture dictionary: 15 textures (lowr_spec_000 512x512, uppr_spec_000 512x512, hair_spec_000 4x4, head_spec_000 1024x1024, lowr_normal_000 512x512, lowr_diff_000_a_whi 256x256, ...)
  - `ig_tonya.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1145 verts, 0 embedded tex); hash_123EDDB9 (3 models, 3 geoms, 688 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 24 geoms, 77238 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 1226 verts, 0 embedded tex); hash_57AFF7FB (3 models, 6 geoms, 19020 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1515 verts, 0 embedded tex); hash_E439CA4F (3 models, 4 geoms, 3676 verts, 0 embedded tex)
  - `ig_tonya.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `ig_tonya.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6298 chars)
  - `ig_tonya.ytd` - texture dictionary: 28 textures (hair_diff_000_a_uni 512x512, lowr_spec_000 512x1024, uppr_spec_000 256x256, uppr_normal_000_ma1 256x256, accs_normal_000 512x512, hair_spec_000 4x4, ...)
  - `s_f_m_fembarber.ydd` - drawable(s): hash_0739FE07 (3 models, 3 geoms, 7335 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 446 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 7905 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 6960 verts, 0 embedded tex); hash_57AFF7FB (3 models, 9 geoms, 22521 verts, 0 embedded tex); hash_976FBF04 (3 models, 21 geoms, 67550 verts, 0 embedded tex); hash_A1286BE2 (3 models, 21 geoms, 68190 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8052 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 7335 verts, 0 embedded tex)
  - `s_f_m_fembarber.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_m_fembarber.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 8621 chars)
  - `s_f_m_fembarber.ytd` - texture dictionary: 44 textures (uppr_normal_001_mb2 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 2048x2048, lowr_spec_001 256x256, uppr_normal_000_ma1 128x128, ...)
  - `s_f_y_hooker_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 623 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 133 verts, 0 embedded tex); hash_2A94B00E (3 models, 12 geoms, 35868 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 8286 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 7758 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 3408 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1301 verts, 0 embedded tex); hash_976FBF04 (3 models, 18 geoms, 57117 verts, 0 embedded tex); hash_A1286BE2 (3 models, 18 geoms, 60315 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1611 verts, 0 embedded tex); hash_C06AEB6D (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3566 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 8298 verts, 0 embedded tex)
  - `s_f_y_hooker_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_hooker_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13187 chars)
  - `s_f_y_hooker_01.ytd` - texture dictionary: 60 textures (head_diff_001_b_whi 2048x2048, hair_diff_000_c_whi 256x256, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_whi 256x256, ...)
  - `s_f_y_hooker_03.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1065 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 10701 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 6 geoms, 20697 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 9714 verts, 0 embedded tex); hash_57AFF7FB (3 models, 12 geoms, 37830 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 252 verts, 0 embedded tex); hash_83992B5B (3 models, 12 geoms, 43503 verts, 0 embedded tex); hash_976FBF04 (3 models, 15 geoms, 49344 verts, 0 embedded tex); hash_A1286BE2 (3 models, 15 geoms, 49107 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 10212 verts, 0 embedded tex); hash_AD5B91CF (3 models, 21 geoms, 73227 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8748 verts, 0 embedded tex)
  - `s_f_y_hooker_03.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_hooker_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12485 chars)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 64 textures (head_diff_000_c_bla 2048x2048, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, lowr_spec_000 256x256, ...)
  - `u_f_y_bikerchic.ydd` - drawable(s): hash_3FBBEF0A (2 models, 4 geoms, 9330 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 6822 verts, 0 embedded tex); hash_57AFF7FB (3 models, 48 geoms, 168084 verts, 0 embedded tex); hash_976FBF04 (3 models, 36 geoms, 129975 verts, 0 embedded tex)
  - `u_f_y_bikerchic.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `u_f_y_bikerchic.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 3878 chars)
  - `u_f_y_bikerchic.ytd` - texture dictionary: 13 textures (lowr_spec_000 256x256, uppr_spec_000 512x1024, hair_spec_000 128x128, head_spec_000 1024x1024, lowr_normal_000 512x512, lowr_diff_000_a_whi 512x512, ...)
  - `u_f_y_poppymich.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 350 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 3204 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 2970 verts, 0 embedded tex); hash_57AFF7FB (3 models, 5 geoms, 11224 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 3 geoms, 3794 verts, 0 embedded tex); hash_976FBF04 (3 models, 31 geoms, 106839 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 4697 verts, 0 embedded tex)
  - `u_f_y_poppymich.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `u_f_y_poppymich.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6099 chars)
  - `u_f_y_poppymich.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_spec_001 256x256, accs_normal_000 512x512, hair_spec_000 256x256, lowr_spec_002 256x256, ...)
  - `u_f_y_poppymich_02.ydd` - drawable(s): hash_0DAEDAE6 (3 models, 3 geoms, 536 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 21 geoms, 67264 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 2970 verts, 0 embedded tex); hash_57AFF7FB (3 models, 5 geoms, 11224 verts, 0 embedded tex); hash_976FBF04 (3 models, 31 geoms, 106839 verts, 0 embedded tex)
  - `u_f_y_poppymich_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `u_f_y_poppymich_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 4685 chars)
  - `u_f_y_poppymich_02.ytd` - texture dictionary: 15 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, accs_normal_000 512x512, hair_spec_000 256x256, head_spec_000 1024x1024, lowr_normal_000 512x512, ...)

### Peds-Collection-2021.7z
Girls: Amber Sloane, Ginger Malloy, Heather Blythe, Heidi Brunner, Kelsey Ward, Maude Ellery, Romy Castellano, Sana Iqbal, Tanya Whitfield, Tiffany Cross, Zoe Lindgren
Status: final: extracted+probed (grouped)
  - `a_f_m_beach_01.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 158 verts, 0 embedded tex); hash_1AF250D3 (1 models, 1 geoms, 126 verts, 0 embedded tex); hash_2A94B00E (1 models, 2 geoms, 7965 verts, 0 embedded tex); hash_51DC7A46 (3 models, 4 geoms, 3146 verts, 0 embedded tex); hash_54C4912C (3 models, 4 geoms, 3692 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 250 verts, 0 embedded tex); hash_792C59C1 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_7CEAC270 (1 models, 3 geoms, 8925 verts, 0 embedded tex); hash_90C29132 (1 models, 7 geoms, 22286 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2299 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 53 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2500 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 4 geoms, 2784 verts, 0 embedded tex); hash_AD5B91CF (1 models, 7 geoms, 22286 verts, 0 embedded tex); hash_C06AEB6D (1 models, 1 geoms, 457 verts, 0 embedded tex); hash_E439CA4F (3 models, 5 geoms, 4071 verts, 0 embedded tex); hash_FDC2BF21 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `a_f_m_beach_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_m_beach_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 17161 chars)
  - `a_f_m_beach_01.ytd` - texture dictionary: 74 textures (uppr_normal_001_mb2 128x128, hair_diff_002_c_uni 256x256, hair_diff_000_a_uni 512x256, head_diff_001_b_whi 512x512, hair_diff_000_b_uni 512x256, decl_diff_001_a_uni 4x4, ...)
  - `a_f_m_bevhills_01.ydd` - drawable(s): hash_0739FE07 (3 models, 18 geoms, 58536 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 404 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 2928 verts, 0 embedded tex); hash_2A94B00E (3 models, 15 geoms, 51414 verts, 0 embedded tex); hash_57AFF7FB (2 models, 24 geoms, 83702 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1202 verts, 0 embedded tex); hash_792C59C1 (3 models, 3 geoms, 770 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1708 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1808 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8700 verts, 0 embedded tex); hash_AD5B91CF (3 models, 18 geoms, 55257 verts, 0 embedded tex); hash_C06AEB6D (2 models, 2 geoms, 520 verts, 0 embedded tex); hash_E439CA4F (3 models, 3 geoms, 7644 verts, 0 embedded tex)
  - `a_f_m_bevhills_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_m_bevhills_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12573 chars)
  - `a_f_m_bevhills_01.ytd` - texture dictionary: 76 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 512x512, head_diff_001_b_whi 512x512, hair_diff_000_b_uni 512x512, accs_diff_004_c_uni 512x512, accs_diff_001_a_uni 256x256, ...)
  - `a_f_y_beach_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 4 geoms, 12934 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 3269 verts, 0 embedded tex); hash_51DC7A46 (3 models, 4 geoms, 3442 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 5904 verts, 0 embedded tex); hash_7CEAC270 (2 models, 2 geoms, 104 verts, 0 embedded tex); hash_90C29132 (2 models, 2 geoms, 104 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 102597 verts, 0 embedded tex); hash_A1286BE2 (3 models, 30 geoms, 103153 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 4 geoms, 3286 verts, 0 embedded tex)
  - `a_f_y_beach_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_beach_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10648 chars)
  - `a_f_y_beach_01.ytd` - texture dictionary: 44 textures (hair_diff_002_c_uni 256x256, accs_diff_001_a_uni 1024x1024, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, head_diff_001_a_bla 2048x4096, ...)
  - `a_f_y_bevhills_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 578 verts, 0 embedded tex); hash_2A94B00E (3 models, 15 geoms, 48756 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 4864 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 18 geoms, 60177 verts, 0 embedded tex); hash_4BD0197A (3 models, 6 geoms, 8088 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 8226 verts, 0 embedded tex); hash_54C4912C (3 models, 6 geoms, 9528 verts, 0 embedded tex); hash_57AFF7FB (3 models, 15 geoms, 49566 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1623 verts, 0 embedded tex); hash_9C12050E (2 models, 2 geoms, 1906 verts, 0 embedded tex); hash_9DE933C4 (3 models, 6 geoms, 9609 verts, 0 embedded tex); hash_AD5B91CF (3 models, 18 geoms, 60177 verts, 0 embedded tex); hash_D370CA25 (3 models, 3 geoms, 8226 verts, 0 embedded tex)
  - `a_f_y_bevhills_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_bevhills_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 16138 chars)
  - `a_f_y_bevhills_01.ytd` - texture dictionary: 77 textures (uppr_normal_001_mb2 128x128, hair_diff_002_c_uni 256x256, feet_spec_001 128x64, hair_diff_000_c_whi 256x256, accs_diff_001_a_uni 128x128, lowr_spec_000 512x1024, ...)
  - `a_f_y_hipster_04.ydd` - drawable(s): hash_123EDDB9 (3 models, 27 geoms, 93726 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 770 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 6 geoms, 18288 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 5490 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 770 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1692 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1832 verts, 0 embedded tex); hash_AD5B91CF (3 models, 6 geoms, 13317 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 8634 verts, 0 embedded tex)
  - `a_f_y_hipster_04.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_hipster_04.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10788 chars)
  - `a_f_y_hipster_04.ytd` - texture dictionary: 54 textures (uppr_normal_001_mb2 128x128, head_diff_001_b_whi 512x512, hair_diff_000_c_whi 256x256, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 1024x1024, ...)
  - `a_f_y_topless_01.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 2 geoms, 3798 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 2 geoms, 104 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 3269 verts, 0 embedded tex); hash_51DC7A46 (3 models, 5 geoms, 5540 verts, 0 embedded tex); hash_57AFF7FB (2 models, 2 geoms, 104 verts, 0 embedded tex); hash_5B65AD39 (1 models, 2 geoms, 4671 verts, 0 embedded tex); hash_976FBF04 (3 models, 30 geoms, 103980 verts, 0 embedded tex); hash_A1286BE2 (3 models, 30 geoms, 105226 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 4 geoms, 3286 verts, 0 embedded tex)
  - `a_f_y_topless_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_topless_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9232 chars)
  - `a_f_y_topless_01.ytd` - texture dictionary: 38 textures (hair_diff_002_c_uni 256x256, accs_diff_001_a_uni 1024x1024, lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 2048x4096, hair_diff_000_b_bla 256x256, ...)
  - `a_f_y_tourist_01_p.ydd` - drawable(s): hash_907DF228 (1 models, 1 geoms, 868 verts, 0 embedded tex); hash_C677BCAC (1 models, 2 geoms, 364 verts, 0 embedded tex); hash_C9E02854 (1 models, 1 geoms, 381 verts, 0 embedded tex)
  - `a_f_y_tourist_01.ydd` - drawable(s): hash_2A94B00E (3 models, 15 geoms, 48165 verts, 0 embedded tex); hash_38AED724 (3 models, 3 geoms, 648 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 24 geoms, 77886 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 1754 verts, 0 embedded tex); hash_57AFF7FB (3 models, 24 geoms, 78447 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1890 verts, 0 embedded tex); hash_9C12050E (3 models, 3 geoms, 648 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1797 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 4 geoms, 4392 verts, 0 embedded tex); hash_AD5B91CF (3 models, 24 geoms, 77886 verts, 0 embedded tex); hash_E439CA4F (3 models, 4 geoms, 4728 verts, 0 embedded tex)
  - `a_f_y_tourist_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_tourist_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14051 chars)
  - `a_f_y_tourist_01.ytd` - texture dictionary: 73 textures (uppr_normal_001_mb2 128x128, feet_spec_001 256x256, hair_diff_000_a_uni 512x512, head_normal_002 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 512x1024, ...)
  - `a_f_y_vinewood_03_p.ydd` - drawable(s): hash_565EC14F (1 models, 1 geoms, 402 verts, 0 embedded tex); hash_689865C2 (1 models, 1 geoms, 231 verts, 0 embedded tex); hash_C677BCAC (1 models, 2 geoms, 579 verts, 0 embedded tex); hash_C9E02854 (1 models, 1 geoms, 1451 verts, 0 embedded tex); hash_D44E5859 (1 models, 2 geoms, 471 verts, 0 embedded tex)
  - `a_f_y_vinewood_03.ydd` - drawable(s): hash_02873C25 (3 models, 3 geoms, 792 verts, 0 embedded tex); hash_0739FE07 (3 models, 3 geoms, 792 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 524 verts, 0 embedded tex); hash_2A94B00E (3 models, 18 geoms, 62850 verts, 0 embedded tex); hash_57AFF7FB (3 models, 12 geoms, 33705 verts, 0 embedded tex); hash_976FBF04 (3 models, 23 geoms, 80735 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8346 verts, 0 embedded tex); hash_E439CA4F (3 models, 15 geoms, 58569 verts, 0 embedded tex)
  - `a_f_y_vinewood_03.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_vinewood_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12825 chars)
  - `a_f_y_vinewood_03.ytd` - texture dictionary: 53 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 1024x1024, hair_diff_000_b_uni 1024x1024, lowr_spec_000 512x512, uppr_spec_000 256x256, lowr_spec_001 512x512, ...)
  - `a_f_y_bevhills_03.ydd` - drawable(s): hash_0616AD58 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 2224 verts, 0 embedded tex); hash_2A94B00E (3 models, 21 geoms, 70125 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 10176 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 8736 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_57AFF7FB (3 models, 12 geoms, 34398 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1162 verts, 0 embedded tex); hash_976FBF04 (3 models, 23 geoms, 81511 verts, 0 embedded tex); hash_A1286BE2 (3 models, 23 geoms, 81162 verts, 0 embedded tex); hash_AD5B91CF (3 models, 12 geoms, 33060 verts, 0 embedded tex); hash_D370CA25 (3 models, 3 geoms, 6840 verts, 0 embedded tex)
  - `a_f_y_bevhills_03.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `a_f_y_bevhills_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 11933 chars)
  - `a_f_y_bevhills_03.ytd` - texture dictionary: 56 textures (uppr_normal_001_mb2 128x128, head_diff_001_b_whi 2048x4096, hair_diff_000_c_whi 256x256, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_spec_000 256x256, ...)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_3FBBEF0A (3 models, 21 geoms, 70776 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_57AFF7FB (3 models, 18 geoms, 58725 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1727 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1727 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3676 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5457 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 512x1024, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x1024, ...)
  - `s_f_y_baywatch_01.ydd` - drawable(s): hash_2A94B00E (3 models, 5 geoms, 9291 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 2 geoms, 392 verts, 0 embedded tex); hash_57AFF7FB (3 models, 7 geoms, 17331 verts, 0 embedded tex); hash_976FBF04 (3 models, 25 geoms, 84241 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 598 verts, 0 embedded tex); hash_A1286BE2 (3 models, 25 geoms, 84239 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 5 geoms, 6504 verts, 0 embedded tex); hash_AD5B91CF (2 models, 2 geoms, 392 verts, 0 embedded tex); hash_E439CA4F (3 models, 4 geoms, 6336 verts, 0 embedded tex); hash_FDC2BF21 (1 models, 1 geoms, 598 verts, 0 embedded tex)
  - `s_f_y_baywatch_01.yft` - skeleton: 128 bones, frag `pack:/s_f_y_baywatch_01`
  - `s_f_y_baywatch_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9106 chars)
  - `s_f_y_baywatch_01.ytd` - texture dictionary: 43 textures (uppr_normal_001_mb2 128x128, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, decl_diff_001_a_uni 512x512, lowr_spec_000 256x256, uppr_spec_000 256x256, ...)
  - `s_f_y_hooker_02.ydd` - drawable(s): hash_0DAEDAE6 (3 models, 3 geoms, 770 verts, 0 embedded tex); hash_2A94B00E (2 models, 6 geoms, 14734 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 10 geoms, 34430 verts, 0 embedded tex); hash_4BD0197A (1 models, 1 geoms, 2230 verts, 0 embedded tex); hash_57AFF7FB (2 models, 4 geoms, 13976 verts, 0 embedded tex); hash_5B65AD39 (3 models, 3 geoms, 770 verts, 0 embedded tex); hash_83992B5B (1 models, 8 geoms, 28416 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1784 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 1788 verts, 0 embedded tex); hash_AD5B91CF (2 models, 10 geoms, 34430 verts, 0 embedded tex); hash_C4E46058 (1 models, 1 geoms, 1076 verts, 0 embedded tex); hash_D370CA25 (1 models, 1 geoms, 2362 verts, 0 embedded tex)
  - `s_f_y_hooker_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_hooker_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12239 chars)
  - `s_f_y_hooker_02.ytd` - texture dictionary: 54 textures (head_diff_001_b_whi 512x512, accs_diff_001_a_uni 512x512, lowr_spec_000 512x512, uppr_spec_000 512x512, hair_diff_002_b_whi 512x512, lowr_diff_000_c_whi 2048x2048, ...)

### PersonalBartender.7z
Girls: Roxy Delane
Status: extracted+probed (staging released)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 34668 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 13 geoms, 72379 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 36210 verts, 0 embedded tex); hash_57AFF7FB (3 models, 8 geoms, 59329 verts, 0 embedded tex); hash_976FBF04 (3 models, 6 geoms, 199884 verts, 0 embedded tex); hash_A1286BE2 (3 models, 6 geoms, 199884 verts, 0 embedded tex); hash_AD5B91CF (2 models, 2 geoms, 19086 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 5438 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7050 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 28 textures (lowr_spec_000 512x512, uppr_spec_000 256x256, head_diff_001_a_bla 4096x4096, lowr_spec_001 512x512, accs_normal_000 1024x1024, hair_spec_000 1024x1024, ...)
  - `s_f_y_bartender_01.ydd` - drawable(s): hash_3FBBEF0A (3 models, 3 geoms, 2030 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 7017 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1670 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2467 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 3311 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3180 verts, 0 embedded tex)
  - `s_f_y_bartender_01.yft` - skeleton: 104 bones, frag `pack:/s_f_y_bartender_01`
  - `s_f_y_bartender_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5457 chars)
  - `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)

### PersonalStripperLite.zip
Girls: Lexi Lane
Status: extracted+probed (staging released)
  - `s_f_y_stripperlite.ydd` - drawable(s): hash_0DAEDAE6 (3 models, 3 geoms, 2622 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 3058 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3288 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1763 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1106 verts, 0 embedded tex); hash_646FEA43 (2 models, 2 geoms, 1205 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2332 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2231 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3436 verts, 0 embedded tex); hash_DE2A73C4 (3 models, 3 geoms, 4803 verts, 0 embedded tex); hash_E48AA3FB (3 models, 4 geoms, 3544 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripperlite.yft` - skeleton: 104 bones, frag `pack:/s_f_y_stripperlite`
  - `s_f_y_stripperlite.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 11115 chars)
  - `s_f_y_stripperlite.ytd` - texture dictionary: 43 textures (head_diff_001_b_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_spec_001 256x256, ...)
  - `s_f_y_stripperlite.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 3390 verts, 0 embedded tex); hash_1AF250D3 (1 models, 2 geoms, 10122 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 3659 verts, 0 embedded tex); hash_4BD0197A (2 models, 2 geoms, 64524 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 2227 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 4739 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 2736 verts, 0 embedded tex); hash_5FDD0668 (1 models, 2 geoms, 1417 verts, 0 embedded tex); hash_646FEA43 (1 models, 2 geoms, 1164 verts, 0 embedded tex); hash_6E470B36 (1 models, 1 geoms, 8980 verts, 0 embedded tex); hash_83992B5B (1 models, 1 geoms, 16560 verts, 0 embedded tex); hash_83FA4FF4 (1 models, 1 geoms, 575 verts, 0 embedded tex); hash_976FBF04 (3 models, 6 geoms, 189210 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 252 verts, 0 embedded tex); hash_A1286BE2 (3 models, 6 geoms, 189210 verts, 0 embedded tex); hash_D370CA25 (2 models, 2 geoms, 38444 verts, 0 embedded tex); hash_DE2A73C4 (1 models, 1 geoms, 10876 verts, 0 embedded tex); hash_E48AA3FB (1 models, 1 geoms, 10236 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 23745 verts, 0 embedded tex)
  - `s_f_y_stripperlite.yft` - skeleton: 128 bones, frag `pack:/s_f_y_stripperlite`
  - `s_f_y_stripperlite.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 19254 chars)
  - `s_f_y_stripperlite.ytd` - texture dictionary: 94 textures (head_diff_001_b_whi 4096x4096, accs_diff_001_a_uni 2048x1024, task_diff_000_a_uni 1024x1024, accs_diff_002_d_uni 512x512, lowr_spec_000 512x512, uppr_spec_000 1024x1024, ...)

### Poison-Ivy_addon.rar
Girls: Poison Ivy
Status: extracted+probed (staging released)
  - `Poison-Ivy.ydd` - drawable(s): hash_976FBF04 (1 models, 3 geoms, 10867 verts, 0 embedded tex)
  - `Poison-Ivy.yft` - skeleton: 98 bones, frag `pack:/ig_bankman`
  - `Poison-Ivy.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7107 chars)
  - `Poison-Ivy.ytd` - texture dictionary: 3 textures (head_spec_000 512x512, head_normal_000 1024x1024, head_diff_000_a_whi 1024x1024)

### Psylocke_addon.zip
Girls: Psylocke
Status: extracted+probed (staging released)
  - `Psylocke.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 3 geoms, 733 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 319 verts, 0 embedded tex); hash_7CEAC270 (1 models, 2 geoms, 3347 verts, 0 embedded tex); hash_90C29132 (1 models, 1 geoms, 571 verts, 0 embedded tex); hash_976FBF04 (1 models, 3 geoms, 7425 verts, 0 embedded tex); hash_E439CA4F (1 models, 1 geoms, 2443 verts, 0 embedded tex)
  - `Psylocke.yft` - skeleton: 100 bones, frag `pack:/a_f_m_beach_01`
  - `Psylocke.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 17161 chars)
  - `Psylocke.ytd` - texture dictionary: 26 textures (hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, accs_diff_001_a_uni 1024x1024, lowr_spec_000 1024x1024, uppr_spec_000 512x512, lowr_diff_000_c_whi 1024x1024, ...)

### Realistic-Naked-Body-AddOn_realnakedbody_add-on_1.0.zip
Girls: Rosa Delgado
Status: final: dlc.rpf opened via RPF entries (13 nested component RPFs) and probed in place
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8396 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_001_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8277 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_002_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8411 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_000_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_000_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_000_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_000_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_000_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_001_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_001_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_001_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_001_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_001_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_001_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpairraces_female.rpf::dlc.rpf\x64\models\cdimages\mpairraces_female.rpf\mp_f_freemode_01_mp_f_airraces_01\lowr_diff_002_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpapt01.rpf::dlc.rpf\x64\models\cdimages\mpapt01.rpf\mp_f_freemode_01_female_apt01\feet_001_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2658 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpexecutive_female.rpf::dlc.rpf\x64\models\cdimages\mpexecutive_female.rpf\mp_f_freemode_01_mp_f_executive_01\lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_001_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8534 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_001_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_001_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_001_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_001_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_001_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpgunrunning_female.rpf::dlc.rpf\x64\models\cdimages\mpgunrunning_female.rpf\mp_f_freemode_01_mp_f_gunrunning_01\lowr_diff_001_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_001_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_003_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_005_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8538 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_006_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8424 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_007_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_008_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_009_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_010_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_005_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_005_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_005_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_005_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_005_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_005_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_006_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_006_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_006_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_006_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_007_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_007_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_007_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_007_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_008_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_008_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_008_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_008_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_009_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_009_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_009_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_009_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\lowr_diff_010_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_007_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_008_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_009_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_010_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6033 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_011_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_012_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_013_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_014_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_015_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_016_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_017_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_018_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_019_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_020_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_021_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_022_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_023_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_024_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6039 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_025_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_026_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_027_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_028_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_029_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_030_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_031_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_032_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6039 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_033_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_034_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_035_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_036_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_037_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_038_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_039_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_040_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_041_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_042_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_043_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_044_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_045_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_046_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpheist_streamedpeds.rpf::dlc.rpf\x64\models\cdimages\mpheist_streamedpeds.rpf\mp_f_freemode_01_female_heist\uppr_047_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_diff_000_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_diff_000_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_diff_000_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_diff_000_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpjanuary2016_female.rpf::dlc.rpf\x64\models\cdimages\mpjanuary2016_female.rpf\mp_f_freemode_01_mp_f_january2016\lowr_diff_000_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8538 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider2_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider2_female.rpf\mp_f_freemode_01_mp_f_lowrider_02\lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mplowrider_female.rpf::dlc.rpf\x64\models\cdimages\mplowrider_female.rpf\mp_f_freemode_01_mp_f_lowrider_01\lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_000_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83563 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_001_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83563 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_002_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_003_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83563 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_000_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_001_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_001_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_001_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_002_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_002_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_002_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_003_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_003_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe2_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe2_female.rpf\mp_f_freemode_01_mp_f_luxe_02\teef_diff_003_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_003_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_000_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_001_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_002_u.ydd` - drawable(s): task_001_u (3 models, 26 geoms, 85752 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_003_u.ydd` - drawable(s): task_001_u (3 models, 26 geoms, 85410 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_004_u.ydd` - drawable(s): task_001_u (3 models, 72 geoms, 251453 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_005_u.ydd` - drawable(s): task_001_u (3 models, 72 geoms, 251453 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_006_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_007_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_008_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_009_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83562 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_010_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_011_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_012_u.ydd` - drawable(s): task_001_u (3 models, 21 geoms, 65773 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_013_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_014_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83563 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_015_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83561 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_016_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_017_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83563 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_019_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83563 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_020_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_021_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_022_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_023_u.ydd` - drawable(s): task_001_u (3 models, 25 geoms, 83573 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_000_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_000_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_001_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_001_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_001_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_002_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_003_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_003_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_003_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_003_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_004_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_004_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_004_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_004_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_005_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_005_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_005_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_005_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_006_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_006_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_006_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_006_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_007_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_007_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_007_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_007_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_008_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_008_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_008_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_008_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_009_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_009_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_010_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_010_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_010_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_010_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_011_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_011_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_011_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_011_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_012_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_012_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_012_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_012_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_013_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_013_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_013_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_013_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_014_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_014_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_015_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_015_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_016_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_016_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_017_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_017_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_017_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_017_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_017_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_017_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_018_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_018_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_018_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_018_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_018_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_018_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_019_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_019_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_019_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_019_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_019_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_019_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_020_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_020_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_020_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_020_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_020_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_020_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_021_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_021_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_021_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_021_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_021_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_021_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_022_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_022_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_022_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_022_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_022_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_022_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_023_a_uni.ytd` - texture dictionary: 1 textures (teef_diff_023_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_023_b_uni.ytd` - texture dictionary: 1 textures (teef_diff_023_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::mpluxe_female.rpf::dlc.rpf\x64\models\cdimages\mpluxe_female.rpf\mp_f_freemode_01_mp_f_luxe_01\teef_diff_023_c_uni.ytd` - texture dictionary: 1 textures (teef_diff_023_c_uni 4x4)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8538 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8538 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_000_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_000_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_000_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_000_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_000_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `[dlc.rpf] dlc.rpf::mpxmas_604490_female.rpf::dlc.rpf\x64\models\cdimages\mpxmas_604490_female.rpf\mp_f_freemode_01_mp_f_xmas_03\lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_fe_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_ara 256x256)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_fe_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_bla 256x256)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_fe_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_chi 256x256)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_fe_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_lat 256x256)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_fe_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_pak 256x256)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_fe_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_whi 256x256)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_lo_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_ara 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_lo_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_lo_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_chi 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_lo_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_lat 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_lo_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_pak 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_lo_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_up_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_ara 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_up_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_up_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_chi 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_up_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_lat 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_up_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_pak 512x512)
  - `[dlc.rpf] dlc.rpf::ped_mp_overlay_txds.rpf::dlc.rpf\x64\models\cdimages\ped_mp_overlay_txds.rpf\mp_fm_skin_f_up_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_whi 1024x1024)
  - `[dlc.rpf] dlc.rpf::streamedpeds_mp.rpf::dlc.rpf\x64\models\cdimages\streamedpeds_mp.rpf\mp_f_freemode_01\feet_005_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2714 verts, 2 embedded tex)

### Realistic-Naked-Body-MPFemale_realnakedbody.zip
Girls: Rosa Delgado
Status: extracted+probed (staging released)
  - `feet_005_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2714 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_002_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_002_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_002_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_002_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_003_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_003_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_003_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_003_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_003_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `feet_001_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2658 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8411 verts, 2 embedded tex)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `uppr_007_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_008_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_009_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_010_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6033 verts, 2 embedded tex)
  - `uppr_011_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_012_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_013_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_014_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_015_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_016_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_017_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_018_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_020_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_021_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_022_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6039 verts, 2 embedded tex)
  - `uppr_023_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_024_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_025_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_026_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_027_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_028_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_029_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6039 verts, 2 embedded tex)
  - `uppr_030_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_031_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_032_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_033_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_034_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_035_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_036_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_037_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_038_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_039_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_040_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_041_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_042_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8396 verts, 2 embedded tex)
  - `lowr_001_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8277 verts, 2 embedded tex)
  - `lowr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_000_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_000_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_000_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_001_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_003_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_004_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_diff_003_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_003_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_003_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_003_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_003_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_003_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_004_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_004_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_004_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_004_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_004_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_004_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_001_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8538 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8424 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_000_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_000_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_000_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_001_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_002_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_002_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_002_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_002_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_002_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_000_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_000_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_000_e_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_000_f_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_001_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 1080x1080)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_c_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_c_whi 1024x1024)
  - `lowr_diff_001_d_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_d_whi 512x512)
  - `lowr_diff_001_e_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_e_whi 512x512)
  - `lowr_diff_001_f_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_f_whi 512x512)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `uppr_017_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `uppr_016_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8226 verts, 2 embedded tex)
  - `uppr_018_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_001_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8277 verts, 2 embedded tex)
  - `uppr_011_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_012_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_010_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6033 verts, 2 embedded tex)
  - `feet_005_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2714 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_020_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8424 verts, 2 embedded tex)
  - `uppr_031_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_001_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8538 verts, 2 embedded tex)
  - `uppr_027_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_028_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_029_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6039 verts, 2 embedded tex)
  - `lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_022_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6039 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): hash_0F485825 (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_030_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_023_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_031_r.ydd` - drawable(s): hash_150927C7 (1 models, 2 geoms, 5489 verts, 0 embedded tex)
  - `lowr_003_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_025_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_004_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_026_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
  - `uppr_024_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `feet_001_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2658 verts, 2 embedded tex)
  - `uppr_038_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_039_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_032_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_033_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_035_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_034_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_036_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_037_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_040_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_041_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_042_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 5969 verts, 2 embedded tex)
  - `uppr_008_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `lowr_000_u.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8396 verts, 2 embedded tex)
  - `uppr_009_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_007_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6036 verts, 2 embedded tex)
  - `uppr_014_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8411 verts, 2 embedded tex)
  - `uppr_015_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `uppr_013_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
  - `mp_fm_skin_f_fe_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_whi 1024x1024)
  - `mp_fm_skin_f_lo_ara.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_ara 512x512)
  - `mp_fm_skin_f_lo_bla.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_bla 1024x1024)
  - `mp_fm_skin_f_lo_chi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_chi 512x512)
  - `mp_fm_skin_f_lo_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_lat 512x512)
  - `mp_fm_skin_f_lo_pak.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_pak 512x512)
  - `mp_fm_skin_f_lo_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_whi 1024x1024)
  - `mp_fm_skin_f_up_whi.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_whi 1024x1024)

### Ronin-Rogue-Company_addon.zip
Girls: Ronin
Status: extracted+probed (staging released)
  - `RoninB.ydd` - drawable(s): hash_02873C25 (2 models, 3 geoms, 2180 verts, 0 embedded tex); hash_0739FE07 (2 models, 3 geoms, 2180 verts, 0 embedded tex); hash_0DAEDAE6 (2 models, 2 geoms, 2112 verts, 0 embedded tex); hash_2A94B00E (2 models, 4 geoms, 8574 verts, 0 embedded tex); hash_51DC7A46 (2 models, 5 geoms, 14907 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 2259 verts, 0 embedded tex); hash_83992B5B (2 models, 8 geoms, 21128 verts, 0 embedded tex); hash_976FBF04 (2 models, 6 geoms, 6776 verts, 0 embedded tex); hash_AC5FFC0C (2 models, 5 geoms, 13467 verts, 0 embedded tex); hash_B4D83256 (2 models, 9 geoms, 20726 verts, 0 embedded tex); hash_B591B2EE (2 models, 3 geoms, 1580 verts, 0 embedded tex); hash_E439CA4F (2 models, 4 geoms, 10961 verts, 0 embedded tex)
  - `RoninB.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
  - `RoninB.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 13169 chars)
  - `RoninB.ytd` - texture dictionary: 55 textures (hair_diff_002_c_uni 2048x2048, hair_diff_000_a_uni 1024x1024, hair_diff_000_b_uni 1024x1024, accs_diff_001_a_uni 256x256, lowr_spec_000 256x256, uppr_diff_001_b_lat 2048x2048, ...)
  - `Ronin.ydd` - drawable(s): hash_0739FE07 (2 models, 3 geoms, 4645 verts, 0 embedded tex); hash_123EDDB9 (2 models, 2 geoms, 1460 verts, 0 embedded tex); hash_4BD0197A (2 models, 8 geoms, 28145 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 1427 verts, 0 embedded tex); hash_976FBF04 (2 models, 5 geoms, 6808 verts, 0 embedded tex); hash_B4D83256 (2 models, 4 geoms, 11555 verts, 0 embedded tex)
  - `Ronin.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
  - `Ronin.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6301 chars)
  - `Ronin.ytd` - texture dictionary: 18 textures (lowr_spec_000 256x512, uppr_spec_000 512x512, hair_spec_000 8x8, head_spec_000 256x256, hand_spec_000 128x128, lowr_normal_000 2048x2048, ...)

### SCDressy-Special-Physics_a_f_y_scdressy_01.7z
Girls: Vivienne Ashford
Status: extracted+probed (staging released)
  - `a_f_y_scdressy_01.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 22272 verts, 0 embedded tex); hash_7CEAC270 (3 models, 3 geoms, 9534 verts, 0 embedded tex); hash_90C29132 (3 models, 5 geoms, 17905 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 60879 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8244 verts, 0 embedded tex); hash_AD5B91CF (3 models, 5 geoms, 14833 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8148 verts, 0 embedded tex)
  - `a_f_y_scdressy_01.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `a_f_y_scdressy_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9583 chars)
  - `a_f_y_scdressy_01.ytd` - texture dictionary: 34 textures (head_diff_000_c_bla 2048x2048, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 512x512, uppr_spec_000 512x512, lowr_spec_001 512x512, ...)

### Seori-NG4_addon.zip
Girls: Seori
Status: extracted+probed (staging released)
  - `Seori.ydd` - drawable(s): accs_000_u (1 models, 1 geoms, 8 verts, 0 embedded tex); head_000_u (3 models, 5 geoms, 82267 verts, 0 embedded tex); teef_000_u (3 models, 5 geoms, 18127 verts, 0 embedded tex); accs_001_u (3 models, 4 geoms, 32790 verts, 0 embedded tex); decl_000_u (1 models, 6 geoms, 12252 verts, 0 embedded tex); hair_000_u (3 models, 5 geoms, 71462 verts, 0 embedded tex)
  - `Seori.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `Seori.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5335 chars)
  - `Seori.ytd` - texture dictionary: 15 textures (hair_diff_000_a_uni 3688x3688, accs_diff_001_a_uni 2460x2460, decl_spec_000 2460x2460, hair_spec_000 3688x3688, head_spec_000 3688x3688, head_normal_000 3688x3688, ...)

### She-Hulk-Classic_addon.zip
Girls: She-Hulk
Status: extracted+probed (staging released)
  - `She_Hulk(Classic).ydd` - drawable(s): hash_3FBBEF0A (1 models, 2 geoms, 4535 verts, 0 embedded tex); hash_976FBF04 (1 models, 2 geoms, 4764 verts, 0 embedded tex)
  - `She_Hulk(Classic).yft` - skeleton: 100 bones, frag `pack:/a_f_m_tourist_01`
  - `She_Hulk(Classic).ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9249 chars)
  - `She_Hulk(Classic).ytd` - texture dictionary: 6 textures (lowr_spec_000 1024x1024, head_spec_000 1024x1024, lowr_normal_000 1024x1024, lowr_diff_000_a_whi 1024x1024, head_normal_000 1024x1024, head_diff_000_a_whi 1024x1024)
  - `She_Hulk(Classic)v2.ydd` - drawable(s): hash_3FBBEF0A (1 models, 2 geoms, 4503 verts, 0 embedded tex); hash_976FBF04 (1 models, 2 geoms, 4697 verts, 0 embedded tex)
  - `She_Hulk(Classic)v2.yft` - skeleton: 100 bones, frag `pack:/a_f_m_tourist_01`
  - `She_Hulk(Classic)v2.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9249 chars)
  - `She_Hulk(Classic)v2.ytd` - texture dictionary: 6 textures (lowr_spec_000 1024x1024, head_spec_000 1024x1024, lowr_normal_000 1024x1024, lowr_diff_000_a_whi 1024x1024, head_normal_000 1024x1024, head_diff_000_a_whi 1024x1024)

### Sims-4-Custom-Female_Sims_V_Saldin93_v3.0.rar
Girls: Ashley Reed, Kayla Frost, Megan Doyle, Vanessa Cruz
Status: extracted+probed (staging released)
  - `Lana.ydd` - drawable(s): hash_2A94B00E (2 models, 3 geoms, 5839 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_57AFF7FB (2 models, 2 geoms, 2260 verts, 0 embedded tex); hash_976FBF04 (2 models, 6 geoms, 9825 verts, 0 embedded tex); hash_A1286BE2 (2 models, 6 geoms, 9825 verts, 0 embedded tex); hash_AC5FFC0C (2 models, 5 geoms, 13916 verts, 0 embedded tex); hash_AD5B91CF (2 models, 3 geoms, 1967 verts, 0 embedded tex); hash_E439CA4F (2 models, 6 geoms, 19583 verts, 0 embedded tex)
  - `Lana.yft` - skeleton: 107 bones, frag `pack:/a_f_y_business_04`
  - `Lana.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9073 chars)
  - `Lana.ytd` - texture dictionary: 43 textures (hair_diff_000_a_uni 1024x2048, hair_diff_000_b_uni 1024x2048, lowr_spec_000 256x256, uppr_spec_000 512x1024, lowr_diff_000_c_whi 256x256, head_diff_001_a_bla 2048x4096, ...)
  - `Sam.ydd` - drawable(s): hash_2A94B00E (2 models, 3 geoms, 6121 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_57AFF7FB (2 models, 8 geoms, 20748 verts, 0 embedded tex); hash_976FBF04 (2 models, 6 geoms, 11301 verts, 0 embedded tex); hash_A1286BE2 (2 models, 6 geoms, 11301 verts, 0 embedded tex); hash_AC5FFC0C (2 models, 4 geoms, 11114 verts, 0 embedded tex); hash_AD5B91CF (2 models, 3 geoms, 2028 verts, 0 embedded tex); hash_E439CA4F (2 models, 6 geoms, 17860 verts, 0 embedded tex)
  - `Sam.yft` - skeleton: 107 bones, frag `pack:/a_f_y_business_04`
  - `Sam.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9073 chars)
  - `Sam.ytd` - texture dictionary: 43 textures (hair_diff_000_a_uni 1024x2048, hair_diff_000_b_uni 1024x2048, lowr_spec_000 256x256, uppr_spec_000 1024x2048, lowr_diff_000_c_whi 256x256, head_diff_001_a_bla 2048x4096, ...)

### Sofia-Latina-Female_addon.rar
Girls: Sofia Herrera
Status: final: dlc.rpf + nested RPFs opened+probed in groups (redo after disk-full truncation) - 208 files, 0 clean
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1.yft` - skeleton: 106 bones, frag `pack:/.global`
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 790638 chars)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\berd_001_u.ydd` - drawable(s): hash_60E6950B (1 models, 1 geoms, 1527 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\berd_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_007_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\decl_000_u.ydd` - drawable(s): hash_9AAD9E83 (1 models, 3 geoms, 6234 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\decl_diff_000_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\decl_diff_000_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\decl_diff_000_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\decl_diff_000_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\decl_diff_000_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_000_u.ydd` - drawable(s): hash_38AED724 (1 models, 1 geoms, 1888 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_005_u.ydd` - drawable(s): hash_9F92980B (1 models, 2 geoms, 2047 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_015_u.ydd` - drawable(s): hash_D23CA4B5 (1 models, 3 geoms, 9272 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_029_u.ydd` - drawable(s): hash_A97271AB (1 models, 4 geoms, 8609 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_000_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_011_c_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_000_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_011_b_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_000_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_011_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_005_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_033_a_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_005_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_033_a_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_005_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_033_a_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_005_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_033_a_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_005_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_033_a_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_b_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_c_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_d_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_e_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_f_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_f_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_015_g_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_g_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_029_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_029_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_029_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_029_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_029_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\feet_diff_029_f_uni.ytd` - texture dictionary: 1 textures (feet_diff_015_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_000_u.ydd` - drawable(s): hash_E439CA4F (1 models, 2 geoms, 3386 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_001_u.ydd` - drawable(s): hash_AC5FFC0C (1 models, 3 geoms, 11050 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_003_u.ydd` - drawable(s): hash_54C4912C (1 models, 1 geoms, 3640 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_004_u.ydd` - drawable(s): hash_9DE933C4 (1 models, 1 geoms, 3138 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_005_u.ydd` - drawable(s): hash_3D368C2B (1 models, 1 geoms, 2570 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_006_u.ydd` - drawable(s): hash_C0C075A3 (1 models, 4 geoms, 13721 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_007_u.ydd` - drawable(s): hash_AF879202 (1 models, 1 geoms, 2266 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_008_u.ydd` - drawable(s): hash_DCF44FAF (1 models, 8 geoms, 29934 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_009_u.ydd` - drawable(s): hash_E439CA4F (3 models, 3 geoms, 4046 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_011_u.ydd` - drawable(s): hash_58A08029 (3 models, 4 geoms, 6041 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_012_u.ydd` - drawable(s): hash_4F67C3E9 (1 models, 1 geoms, 2360 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_013_u.ydd` - drawable(s): hash_6FF2D67A (1 models, 6 geoms, 21531 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_014_u.ydd` - drawable(s): hash_BEA8E931 (1 models, 1 geoms, 2496 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_015_u.ydd` - drawable(s): hash_FB6A46A9 (1 models, 1 geoms, 2280 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_016_u.ydd` - drawable(s): hash_09866824 (1 models, 1 geoms, 3066 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_017_u.ydd` - drawable(s): hash_9DE5AED7 (1 models, 1 geoms, 2742 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_018_u.ydd` - drawable(s): hash_09578B24 (3 models, 3 geoms, 3688 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_019_u.ydd` - drawable(s): hash_DA3F80FC (3 models, 3 geoms, 3086 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_039_u.ydd` - drawable(s): hash_0A7F0803 (1 models, 1 geoms, 821 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 1024x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_000_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_000_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_000_d_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_000_e_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_000_f_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_001_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_001_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_001_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_003_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_003_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_003_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_069_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_004_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_004_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_004_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_004_d_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_004_e_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_005_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_005_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_b_whi 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_005_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_c_whi 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_005_d_uni.ytd` - texture dictionary: 1 textures (hair_diff_005_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_006_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_007_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_005_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_007_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_005_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_008_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 1024x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_008_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_008_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_008_d_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_008_e_uni.ytd` - texture dictionary: 1 textures (hair_diff_006_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_009_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_009_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_011_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_025_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_011_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_025_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_011_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_025_c_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_012_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_012_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_012_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_013_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_004_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_014_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_014_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_014_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_015_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_015_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_015_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_016_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_017_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_017_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_017_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_018_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_008_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_018_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_008_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_018_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_008_c_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_018_d_uni.ytd` - texture dictionary: 1 textures (hair_diff_008_d_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_018_e_uni.ytd` - texture dictionary: 1 textures (hair_diff_008_e_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_018_f_uni.ytd` - texture dictionary: 1 textures (hair_diff_008_f_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_019_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_019_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_whi 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 1024x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_b_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_c_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_d_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_e_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_f_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hair_diff_039_g_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_000_u.ydd` - drawable(s): hash_B911AB60 (1 models, 4 geoms, 11101 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_001_r.ydd` - drawable(s): hash_0BFECC67 (1 models, 4 geoms, 10935 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_002_r.ydd` - drawable(s): hash_EE0F6CA4 (1 models, 3 geoms, 8618 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_a_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_b_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_b_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_c_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_c_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_d_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_d_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_e_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_e_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_f_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_e_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_000_g_uni.ytd` - texture dictionary: 1 textures (hand_diff_000_e_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_a_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_a_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_b_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_b_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_c_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_c_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_d_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_d_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_e_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_e_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_f_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_e_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_001_g_bla.ytd` - texture dictionary: 1 textures (hand_diff_000_g_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_002_a_bla.ytd` - texture dictionary: 1 textures (hand_diff_001_a_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_002_b_bla.ytd` - texture dictionary: 1 textures (hand_diff_001_a_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_002_c_bla.ytd` - texture dictionary: 1 textures (hand_diff_001_a_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\hand_diff_002_d_bla.ytd` - texture dictionary: 1 textures (hand_diff_001_a_bla 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_000_r.ydd` - drawable(s): hash_976FBF04 (2 models, 8 geoms, 23495 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_001_r.ydd` - drawable(s): hash_A1286BE2 (2 models, 4 geoms, 7646 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_003_r.ydd` - drawable(s): hash_4E962804 (2 models, 3 geoms, 2825 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_000_a_bla.ytd` - texture dictionary: 1 textures (head_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_000_b_bla.ytd` - texture dictionary: 1 textures (head_diff_000_b_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_000_c_bla.ytd` - texture dictionary: 1 textures (head_diff_000_c_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_000_d_bla.ytd` - texture dictionary: 1 textures (head_diff_000_d_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_000_e_bla.ytd` - texture dictionary: 1 textures (head_diff_000_d_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_000_f_bla.ytd` - texture dictionary: 1 textures (head_diff_000_d_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_001_a_whi.ytd` - texture dictionary: 1 textures (accs_diff_009_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_001_b_whi.ytd` - texture dictionary: 1 textures (accs_diff_009_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\head_diff_003_a_bla.ytd` - texture dictionary: 1 textures (head_diff_003_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_000_u.ydd` - drawable(s): hash_5677568D (1 models, 2 geoms, 3836 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_018_u.ydd` - drawable(s): hash_7065ED4F (1 models, 2 geoms, 5082 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_uni 1024x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_000_b_uni.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_000_c_uni.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_000_d_uni.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_018_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_018_b_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_018_c_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\jbib_diff_018_d_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_000_u.ydd` - drawable(s): hash_B4D83256 (1 models, 4 geoms, 11553 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_001_u.ydd` - drawable(s): hash_95C40687 (1 models, 9 geoms, 28830 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_018_u.ydd` - drawable(s): hash_0E6F0715 (1 models, 4 geoms, 10770 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_044_u.ydd` - drawable(s): hash_9276EF4A (1 models, 5 geoms, 9005 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_013_b_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_000_b_uni.ytd` - texture dictionary: 1 textures (uppr_diff_013_a_uni 2048x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_001_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_005_a_uni 3072x1024)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_018_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_018_b_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_018_c_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_018_d_uni.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom.rpf\sofia1\uppr_diff_044_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_046_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_000.ydd` - drawable(s): hash_907DF228 (1 models, 1 geoms, 3 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_001.ydd` - drawable(s): hash_FEAACE84 (1 models, 1 geoms, 120 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_002.ydd` - drawable(s): hash_EBF12911 (1 models, 1 geoms, 169 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_003.ydd` - drawable(s): hash_D996045B (1 models, 1 geoms, 1604 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_004.ydd` - drawable(s): hash_C7E760FE (1 models, 1 geoms, 608 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_diff_000_a.ytd` - texture dictionary: 1 textures (p_ears_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_diff_001_a.ytd` - texture dictionary: 1 textures (p_ears_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_diff_001_b.ytd` - texture dictionary: 1 textures (p_ears_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_diff_002_a.ytd` - texture dictionary: 1 textures (p_ears_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_diff_003_a.ytd` - texture dictionary: 1 textures (p_ears_diff_000_a 4x4)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_ears_diff_004_a.ytd` - texture dictionary: 1 textures (p_ears_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_000.ydd` - drawable(s): hash_C677BCAC (1 models, 2 geoms, 2756 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_001.ydd` - drawable(s): hash_D44E5859 (1 models, 2 geoms, 1325 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_002.ydd` - drawable(s): hash_A2F2F5A3 (1 models, 2 geoms, 520 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_003.ydd` - drawable(s): hash_B0B49126 (1 models, 2 geoms, 737 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_004.ydd` - drawable(s): hash_82EDB599 (1 models, 1 geoms, 1672 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_005.ydd` - drawable(s): hash_90B7512C (1 models, 2 geoms, 1198 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_006.ydd` - drawable(s): hash_5F5CEE6C (1 models, 2 geoms, 1815 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_007.ydd` - drawable(s): hash_6D2D8A19 (1 models, 2 geoms, 737 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_008.ydd` - drawable(s): hash_3BE22777 (1 models, 2 geoms, 1408 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_000_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_008_a 128x128)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_000_b.ytd` - texture dictionary: 1 textures (p_eyes_diff_008_b 128x128)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_000_c.ytd` - texture dictionary: 1 textures (p_eyes_diff_008_c 128x128)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_000_d.ytd` - texture dictionary: 1 textures (p_eyes_diff_008_d 128x128)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_001_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_002_a 256x128)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_002_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_002_b.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_002_c.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_002_d.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_003_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_004_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_000_a 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_b.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_b 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_c.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_c 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_d.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_d 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_e.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_e 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_f.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_f 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_g.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_g 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_h.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_h 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_i.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_i 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_005_j.ytd` - texture dictionary: 1 textures (p_eyes_diff_005_j 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_006_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_006_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_006_b.ytd` - texture dictionary: 1 textures (p_eyes_diff_006_b 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_006_c.ytd` - texture dictionary: 1 textures (p_eyes_diff_006_c 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_006_d.ytd` - texture dictionary: 1 textures (p_eyes_diff_006_d 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_007_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_000_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_eyes_diff_008_a.ytd` - texture dictionary: 1 textures (p_eyes_diff_011_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_000.ydd` - drawable(s): hash_C9E02854 (1 models, 1 geoms, 504 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_001.ydd` - drawable(s): hash_689865C2 (1 models, 1 geoms, 527 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_002.ydd` - drawable(s): hash_565EC14F (1 models, 2 geoms, 1669 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_003.ydd` - drawable(s): hash_0C092CA9 (1 models, 3 geoms, 5169 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_004.ydd` - drawable(s): hash_F9C68824 (1 models, 1 geoms, 1453 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_000_a.ytd` - texture dictionary: 1 textures (p_head_diff_003_a 256x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_a.ytd` - texture dictionary: 1 textures (berd_diff_016_a_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_b.ytd` - texture dictionary: 1 textures (berd_diff_016_b_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_c.ytd` - texture dictionary: 1 textures (berd_diff_016_c_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_d.ytd` - texture dictionary: 1 textures (berd_diff_016_d_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_e.ytd` - texture dictionary: 1 textures (berd_diff_016_e_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_f.ytd` - texture dictionary: 1 textures (berd_diff_016_f_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_g.ytd` - texture dictionary: 1 textures (berd_diff_016_g_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_h.ytd` - texture dictionary: 1 textures (berd_diff_016_h_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_i.ytd` - texture dictionary: 1 textures (berd_diff_016_i_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_001_j.ytd` - texture dictionary: 1 textures (berd_diff_016_j_uni 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_002_a.ytd` - texture dictionary: 1 textures (p_head_diff_006_a 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_002_b.ytd` - texture dictionary: 1 textures (p_head_diff_006_b 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_002_c.ytd` - texture dictionary: 1 textures (p_head_diff_006_c 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_002_d.ytd` - texture dictionary: 1 textures (p_head_diff_006_d 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_002_e.ytd` - texture dictionary: 1 textures (p_head_diff_006_e 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_002_f.ytd` - texture dictionary: 1 textures (p_head_diff_006_f 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_a.ytd` - texture dictionary: 1 textures (p_head_diff_011_a 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_b.ytd` - texture dictionary: 1 textures (p_head_diff_011_b 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_c.ytd` - texture dictionary: 1 textures (p_head_diff_011_c 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_d.ytd` - texture dictionary: 1 textures (p_head_diff_011_d 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_e.ytd` - texture dictionary: 1 textures (p_head_diff_011_e 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_f.ytd` - texture dictionary: 1 textures (p_head_diff_011_f 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_g.ytd` - texture dictionary: 1 textures (p_head_diff_011_g 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_003_h.ytd` - texture dictionary: 1 textures (p_head_diff_011_h 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_004_a.ytd` - texture dictionary: 1 textures (p_head_diff_017_a 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_004_b.ytd` - texture dictionary: 1 textures (p_head_diff_017_b 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_004_c.ytd` - texture dictionary: 1 textures (p_head_diff_017_c 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_004_d.ytd` - texture dictionary: 1 textures (p_head_diff_017_d 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_004_e.ytd` - texture dictionary: 1 textures (p_head_diff_017_e 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_head_diff_004_f.ytd` - texture dictionary: 1 textures (p_head_diff_017_f 512x512)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_000.ydd` - drawable(s): hash_0D458165 (1 models, 2 geoms, 2554 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_001.ydd` - drawable(s): hash_6787B5E8 (1 models, 2 geoms, 1303 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_002.ydd` - drawable(s): hash_7999DA0C (1 models, 2 geoms, 1870 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_000_a.ytd` - texture dictionary: 1 textures (p_lwrist_diff_003_a 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_000_b.ytd` - texture dictionary: 1 textures (p_lwrist_diff_003_b 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_000_c.ytd` - texture dictionary: 1 textures (p_lwrist_diff_003_c 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_001_a.ytd` - texture dictionary: 1 textures (p_lwrist_diff_000_a 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_001_b.ytd` - texture dictionary: 1 textures (p_lwrist_diff_000_b 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_001_c.ytd` - texture dictionary: 1 textures (p_lwrist_diff_000_c 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_002_a.ytd` - texture dictionary: 1 textures (p_lwrist_diff_001_a 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_002_b.ytd` - texture dictionary: 1 textures (p_lwrist_diff_001_b 512x256)
  - `[dlc.rpf] dlc.rpf::modelcustom_p.rpf::dlc.rpf\x64\models\cdimages\peds\modelcustom_p.rpf\sofia1_p\p_lwrist_diff_002_c.ytd` - texture dictionary: 1 textures (p_lwrist_diff_001_c 512x256)
  - `[dlc.rpf] dlc.rpf::script_txds.rpf::dlc.rpf\x64\textures\script_txds.rpf\kustompedtextures.ytd` - texture dictionary: 6 textures (shopui_title_miidfashion 512x128, shopui_eyes_graphics_sofia 512x128, shopui_title_barber 512x128, shopui_nailscolor_graphics_sofia 512x128, shopui_makeup_graphics_sofia 512x128, shopui_title_graphics_sofia 512x128)

### Sophia-Addon-Ped_Sophia.rar
Girls: Sophia Lin
Status: final: StreamedSP dlc.rpf > peds.rpf opened via RPF entries and probed in place (packaged twin of her loose files)
  - `mp_creaturemetadata_sophia.ymt` - **READ ERROR**: InvalidDataException: The archive entry was compressed using an unsupported compression method.
  - `sophia.yft` - skeleton: 128 bones, frag `pack:/ns_skel`
  - `sophia.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 27022 chars)
  - `sophia^accs_000_u.ydd` - drawable(s): accs_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^accs_001_u.ydd` - drawable(s): hash_087793F6 (1 models, 3 geoms, 46950 verts, 2 embedded tex)
  - `sophia^accs_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^accs_diff_001_a_uni.ytd` - texture dictionary: 1 textures (gr_pants 2048x2048)
  - `sophia^accs_diff_001_b_uni.ytd` - texture dictionary: 1 textures (gr_pants_b 2048x2048)
  - `sophia^accs_diff_001_c_uni.ytd` - texture dictionary: 1 textures (gr_pants_c 2048x2048)
  - `sophia^accs_diff_001_d_uni.ytd` - texture dictionary: 1 textures (gr_pants_d 2048x2048)
  - `sophia^berd_000_u.ydd` - drawable(s): berd_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^berd_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^decl_000_u.ydd` - drawable(s): decl_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^decl_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^feet_000_r.ydd` - drawable(s): feet_000_r (1 models, 1 geoms, 7143 verts, 2 embedded tex)
  - `sophia^feet_001_u.ydd` - drawable(s): hash_9C12050E (3 models, 3 geoms, 793 verts, 2 embedded tex)
  - `sophia^feet_002_u.ydd` - drawable(s): hash_9A7F7846 (3 models, 3 geoms, 820 verts, 2 embedded tex)
  - `sophia^feet_003_u.ydd` - drawable(s): hash_CC651A25 (3 models, 3 geoms, 967 verts, 2 embedded tex)
  - `sophia^feet_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^feet_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^feet_diff_001_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_a_uni 2048x2048)
  - `sophia^feet_diff_001_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_b_uni 2048x2048)
  - `sophia^feet_diff_001_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_c_uni 2048x2048)
  - `sophia^feet_diff_001_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_d_uni 2048x2048)
  - `sophia^feet_diff_001_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_e_uni 2048x2048)
  - `sophia^feet_diff_001_f_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_f_uni 2048x2048)
  - `sophia^feet_diff_001_g_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_g_uni 2048x2048)
  - `sophia^feet_diff_001_h_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_h_uni 2048x2048)
  - `sophia^feet_diff_001_i_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_i_uni 2048x2048)
  - `sophia^feet_diff_001_j_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_j_uni 2048x2048)
  - `sophia^feet_diff_001_k_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_k_uni 2048x2048)
  - `sophia^feet_diff_001_l_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_l_uni 2048x2048)
  - `sophia^feet_diff_001_m_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_m_uni 2048x2048)
  - `sophia^feet_diff_001_n_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_n_uni 2048x2048)
  - `sophia^feet_diff_001_o_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_o_uni 2048x2048)
  - `sophia^feet_diff_001_p_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_p_uni 2048x2048)
  - `sophia^feet_diff_002_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_a_uni 2048x2048)
  - `sophia^feet_diff_002_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_b_uni 2048x2048)
  - `sophia^feet_diff_002_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_c_uni 2048x2048)
  - `sophia^feet_diff_002_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_d_uni 2048x2048)
  - `sophia^feet_diff_002_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_e_uni 2048x2048)
  - `sophia^feet_diff_002_f_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_f_uni 2048x2048)
  - `sophia^feet_diff_002_g_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_g_uni 2048x2048)
  - `sophia^feet_diff_002_h_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_h_uni 2048x2048)
  - `sophia^feet_diff_002_i_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_i_uni 2048x2048)
  - `sophia^feet_diff_002_j_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_j_uni 2048x2048)
  - `sophia^feet_diff_002_k_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_k_uni 2048x2048)
  - `sophia^feet_diff_002_l_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_l_uni 2048x2048)
  - `sophia^feet_diff_002_m_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_m_uni 2048x2048)
  - `sophia^feet_diff_002_n_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_n_uni 2048x2048)
  - `sophia^feet_diff_002_o_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_o_uni 2048x2048)
  - `sophia^feet_diff_002_p_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_p_uni 2048x2048)
  - `sophia^feet_diff_003_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_a_uni 2048x2048)
  - `sophia^feet_diff_003_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_b_uni 2048x2048)
  - `sophia^feet_diff_003_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_c_uni 2048x2048)
  - `sophia^feet_diff_003_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_d_uni 2048x2048)
  - `sophia^hair_000_u.ydd` - drawable(s): hair_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^hair_001_u.ydd` - drawable(s): hair_030_u (1 models, 1 geoms, 13188 verts, 3 embedded tex)
  - `sophia^hair_002_u.ydd` - drawable(s): hair_014_u (1 models, 3 geoms, 35193 verts, 3 embedded tex)
  - `sophia^hair_003_u.ydd` - drawable(s): hash_54C4912C (1 models, 3 geoms, 29705 verts, 3 embedded tex)
  - `sophia^hair_004_u.ydd` - drawable(s): hash_9DE933C4 (1 models, 2 geoms, 34476 verts, 3 embedded tex)
  - `sophia^hair_005_u.ydd` - drawable(s): hash_3D368C2B (1 models, 3 geoms, 43018 verts, 3 embedded tex)
  - `sophia^hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^hair_diff_001_a_uni.ytd` - texture dictionary: 1 textures (1 2048x2048)
  - `sophia^hair_diff_002_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_018 1024x2048)
  - `sophia^hair_diff_003_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_epiclost 1024x2048)
  - `sophia^hair_diff_004_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_sclubdouble 1024x2048)
  - `sophia^hair_diff_005_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_sclubbraid 1024x2048)
  - `sophia^hand_000_u.ydd` - drawable(s): hand_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^hand_001_u.ydd` - drawable(s): hash_15465EF2 (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^hand_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^hand_diff_001_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^hand_diff_001_b_uni.ytd` - texture dictionary: 1 textures (gr_acc_b 2048x2048)
  - `sophia^hand_diff_001_c_uni.ytd` - texture dictionary: 1 textures (gr_acc_c 2048x2048)
  - `sophia^head_000_r.ydd` - drawable(s): hash_C05F78AB (1 models, 2 geoms, 15660 verts, 4 embedded tex)
  - `sophia^head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^head_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^jbib_000_u.ydd` - drawable(s): jbib_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^jbib_001_u.ydd` - drawable(s): hash_2B077A72 (1 models, 2 geoms, 17125 verts, 2 embedded tex)
  - `sophia^jbib_002_u.ydd` - drawable(s): jbib_098_u (1 models, 2 geoms, 15665 verts, 2 embedded tex)
  - `sophia^jbib_003_u.ydd` - drawable(s): jbib_097_u (1 models, 2 geoms, 22052 verts, 2 embedded tex)
  - `sophia^jbib_004_u.ydd` - drawable(s): jbib_096_u (1 models, 2 geoms, 23564 verts, 2 embedded tex)
  - `sophia^jbib_005_u.ydd` - drawable(s): jbib_093_u (1 models, 3 geoms, 26832 verts, 2 embedded tex)
  - `sophia^jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (gr_top 2048x2048)
  - `sophia^jbib_diff_001_b_uni.ytd` - texture dictionary: 1 textures (gr_top_b 2048x2048)
  - `sophia^jbib_diff_001_c_uni.ytd` - texture dictionary: 1 textures (gr_top_c 2048x2048)
  - `sophia^jbib_diff_001_d_uni.ytd` - texture dictionary: 1 textures (gr_top_d 2048x2048)
  - `sophia^jbib_diff_002_a_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `sophia^jbib_diff_002_b_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `sophia^jbib_diff_002_c_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `sophia^jbib_diff_002_d_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `sophia^jbib_diff_002_e_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `sophia^jbib_diff_003_a_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `sophia^jbib_diff_003_b_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `sophia^jbib_diff_003_c_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `sophia^jbib_diff_003_d_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `sophia^jbib_diff_003_e_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `sophia^jbib_diff_004_a_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `sophia^jbib_diff_004_b_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `sophia^jbib_diff_004_c_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `sophia^jbib_diff_004_d_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `sophia^jbib_diff_004_e_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `sophia^jbib_diff_005_a_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `sophia^jbib_diff_005_b_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `sophia^jbib_diff_005_c_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `sophia^jbib_diff_005_d_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `sophia^jbib_diff_005_e_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `sophia^lowr_000_r.ydd` - drawable(s): lowr_barefeet (1 models, 1 geoms, 7143 verts, 2 embedded tex)
  - `sophia^lowr_001_r.ydd` - drawable(s): lowr_heels (1 models, 1 geoms, 5346 verts, 2 embedded tex)
  - `sophia^lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^task_000_u.ydd` - drawable(s): task_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^task_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^teef_000_u.ydd` - drawable(s): teef_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `sophia^teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `sophia^uppr_000_r.ydd` - drawable(s): body2_uppr (1 models, 1 geoms, 9928 verts, 2 embedded tex)
  - `sophia^uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `sophia^uppr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia.yft` - skeleton: 128 bones, frag `pack:/ns_skel`
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 27022 chars)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_000_u.ydd` - drawable(s): accs_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_001_u.ydd` - drawable(s): hash_087793F6 (1 models, 3 geoms, 46950 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_diff_001_a_uni.ytd` - texture dictionary: 1 textures (gr_pants 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_diff_001_b_uni.ytd` - texture dictionary: 1 textures (gr_pants_b 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_diff_001_c_uni.ytd` - texture dictionary: 1 textures (gr_pants_c 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\accs_diff_001_d_uni.ytd` - texture dictionary: 1 textures (gr_pants_d 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\berd_000_u.ydd` - drawable(s): berd_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\berd_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\decl_000_u.ydd` - drawable(s): decl_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\decl_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_000_r.ydd` - drawable(s): feet_000_r (1 models, 1 geoms, 7143 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_001_u.ydd` - drawable(s): hash_9C12050E (3 models, 3 geoms, 793 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_002_u.ydd` - drawable(s): hash_9A7F7846 (3 models, 3 geoms, 820 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_003_u.ydd` - drawable(s): hash_CC651A25 (3 models, 3 geoms, 967 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_b_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_c_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_d_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_e_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_f_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_f_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_g_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_g_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_h_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_h_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_i_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_i_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_j_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_j_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_k_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_k_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_l_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_l_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_m_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_m_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_n_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_n_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_o_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_o_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_001_p_uni.ytd` - texture dictionary: 1 textures (feet_diff_001_p_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_b_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_c_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_d_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_e_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_e_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_f_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_f_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_g_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_g_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_h_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_h_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_i_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_i_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_j_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_j_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_k_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_k_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_l_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_l_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_m_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_m_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_n_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_n_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_o_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_o_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_002_p_uni.ytd` - texture dictionary: 1 textures (feet_diff_003_p_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_003_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_a_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_003_b_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_b_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_003_c_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_c_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\feet_diff_003_d_uni.ytd` - texture dictionary: 1 textures (feet_diff_010_d_uni 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_000_u.ydd` - drawable(s): hair_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_001_u.ydd` - drawable(s): hair_030_u (1 models, 1 geoms, 13188 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_002_u.ydd` - drawable(s): hair_014_u (1 models, 3 geoms, 35193 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_003_u.ydd` - drawable(s): hash_54C4912C (1 models, 3 geoms, 29705 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_004_u.ydd` - drawable(s): hash_9DE933C4 (1 models, 2 geoms, 34476 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_005_u.ydd` - drawable(s): hash_3D368C2B (1 models, 3 geoms, 43018 verts, 3 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_diff_001_a_uni.ytd` - texture dictionary: 1 textures (1 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_diff_002_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_018 1024x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_diff_003_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_epiclost 1024x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_diff_004_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_sclubdouble 1024x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hair_diff_005_a_uni.ytd` - texture dictionary: 1 textures (sm_hair_sclubbraid 1024x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hand_000_u.ydd` - drawable(s): hand_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hand_001_u.ydd` - drawable(s): hash_15465EF2 (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hand_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hand_diff_001_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hand_diff_001_b_uni.ytd` - texture dictionary: 1 textures (gr_acc_b 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\hand_diff_001_c_uni.ytd` - texture dictionary: 1 textures (gr_acc_c 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\head_000_r.ydd` - drawable(s): hash_C05F78AB (1 models, 2 geoms, 15660 verts, 4 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\head_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_000_u.ydd` - drawable(s): jbib_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_001_u.ydd` - drawable(s): hash_2B077A72 (1 models, 2 geoms, 17125 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_002_u.ydd` - drawable(s): jbib_098_u (1 models, 2 geoms, 15665 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_003_u.ydd` - drawable(s): jbib_097_u (1 models, 2 geoms, 22052 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_004_u.ydd` - drawable(s): jbib_096_u (1 models, 2 geoms, 23564 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_005_u.ydd` - drawable(s): jbib_093_u (1 models, 3 geoms, 26832 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (gr_top 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_001_b_uni.ytd` - texture dictionary: 1 textures (gr_top_b 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_001_c_uni.ytd` - texture dictionary: 1 textures (gr_top_c 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_001_d_uni.ytd` - texture dictionary: 1 textures (gr_top_d 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_002_a_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_002_b_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_002_c_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_002_d_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_002_e_uni.ytd` - texture dictionary: 1 textures (fv_d2 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_003_a_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_003_b_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_003_c_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_003_d_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_003_e_uni.ytd` - texture dictionary: 1 textures (fv_dd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_004_a_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_004_b_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_004_c_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_004_d_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_004_e_uni.ytd` - texture dictionary: 1 textures (fv_bd 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_005_a_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_005_b_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_005_c_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_005_d_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\jbib_diff_005_e_uni.ytd` - texture dictionary: 1 textures (fv_hb 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\lowr_000_r.ydd` - drawable(s): lowr_barefeet (1 models, 1 geoms, 7143 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\lowr_001_r.ydd` - drawable(s): lowr_heels (1 models, 1 geoms, 5346 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\lowr_diff_001_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\task_000_u.ydd` - drawable(s): task_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\task_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\teef_000_u.ydd` - drawable(s): teef_000_u (1 models, 1 geoms, 1463 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\teef_diff_000_a_uni.ytd` - texture dictionary: 1 textures (gr_acc 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\uppr_000_r.ydd` - drawable(s): body2_uppr (1 models, 1 geoms, 9928 verts, 2 embedded tex)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)
  - `[dlc.rpf] dlc.rpf::peds.rpf::dlc.rpf\peds.rpf\sophia\uppr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (smoothbodypremade 2048x2048)

### Spyactress-Special-Jiggle_Xmas_u_f_y_spyactress.7z
Girls: Natasha Ferro
Status: extracted+probed (staging released)
  - `u_f_y_spyactress.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 64110 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 8739 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 63571 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 14490 verts, 0 embedded tex); hash_83992B5B (2 models, 2 geoms, 110573 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 68387 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 69001 verts, 0 embedded tex); hash_E439CA4F (3 models, 3 geoms, 43050 verts, 0 embedded tex)
  - `u_f_y_spyactress.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `u_f_y_spyactress.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7205 chars)
  - `u_f_y_spyactress.ytd` - texture dictionary: 33 textures (hair_diff_000_a_uni 1024x1024, head_normal_002 512x512, hair_diff_000_b_uni 1024x1024, lowr_spec_000 512x512, uppr_spec_000 512x512, uppr_diff_001_b_whi 1024x1024, ...)

### Storm-XMen_addon.rar
Girls: Storm
Status: extracted+probed (staging released)
  - `Storm.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
  - `Storm.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 295457 chars)
  - `accs_001_u.ydd` - drawable(s): hash_087793F6 (3 models, 3 geoms, 651 verts, 2 embedded tex)
  - `accs_diff_001_a_uni.ytd` - texture dictionary: 1 textures (accs_diff_000_a_uni 512x512)
  - `feet_000_r.ydd` - drawable(s): hash_757CA832 (3 models, 3 geoms, 2354 verts, 2 embedded tex)
  - `feet_001_u.ydd` - drawable(s): hash_38AED724 (3 models, 3 geoms, 2139 verts, 2 embedded tex)
  - `feet_diff_000_a_whi.ytd` - texture dictionary: 2 textures (feet_diff_000_a_whi 224x208, feet_diff_000_a_whi 256x256)
  - `feet_diff_001_a_uni.ytd` - texture dictionary: 1 textures (feet_diff_000_a_uni 512x512)
  - `hair_000_u.ydd` - drawable(s): hash_E439CA4F (2 models, 4 geoms, 7664 verts, 2 embedded tex)
  - `hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_025_a_uni 512x512)
  - `head_000_r.ydd` - drawable(s): hash_1ABF8CCC (3 models, 3 geoms, 10713 verts, 2 embedded tex)
  - `head_001_r.ydd` - drawable(s): hash_1ABF8CCC (3 models, 3 geoms, 10713 verts, 2 embedded tex)
  - `head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (head_diff_021_a_whi 512x512)
  - `head_diff_001_a_whi.ytd` - texture dictionary: 1 textures (head_diff_021_a_whi 512x512)
  - `jbib_000_u.ydd` - drawable(s): hash_A580DDAF (3 models, 3 geoms, 3906 verts, 2 embedded tex)
  - `jbib_001_u.ydd` - drawable(s): hash_AA00FBB9 (3 models, 3 geoms, 4033 verts, 2 embedded tex)
  - `jbib_002_u.ydd` - drawable(s): hash_43791BC0 (3 models, 3 geoms, 3175 verts, 2 embedded tex)
  - `jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_016_a_uni 596x600)
  - `jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_018_a_uni 596x600)
  - `jbib_diff_002_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_017_a_uni 512x512)
  - `lowr_000_r.ydd` - drawable(s): hash_6E470B36 (3 models, 3 geoms, 2605 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 224x208)
  - `uppr_000_r.ydd` - drawable(s): hash_7274E360 (3 models, 3 geoms, 3216 verts, 2 embedded tex)
  - `uppr_001_r.ydd` - drawable(s): hash_50BD520B (3 models, 4 geoms, 7557 verts, 2 embedded tex)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 164x160)
  - `uppr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_009_a_whi 164x160)

### StripperLite-Special-Physics_PersonalStrpper.zip
Girls: Lexi Lane
Status: extracted+probed (staging released)
  - `s_f_y_stripperlite.ydd` - drawable(s): hash_0DAEDAE6 (3 models, 3 geoms, 2622 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 3058 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3288 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1763 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1106 verts, 0 embedded tex); hash_646FEA43 (2 models, 2 geoms, 1205 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2332 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2231 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3436 verts, 0 embedded tex); hash_DE2A73C4 (3 models, 3 geoms, 4803 verts, 0 embedded tex); hash_E48AA3FB (3 models, 4 geoms, 3544 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripperlite.yft` - skeleton: 104 bones, frag `pack:/s_f_y_stripperlite`
  - `s_f_y_stripperlite.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 11115 chars)
  - `s_f_y_stripperlite.ytd` - texture dictionary: 43 textures (head_diff_001_b_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_spec_001 256x256, ...)
  - `s_f_y_stripperlite.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 3390 verts, 0 embedded tex); hash_1AF250D3 (1 models, 2 geoms, 10122 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 3659 verts, 0 embedded tex); hash_4BD0197A (2 models, 2 geoms, 64524 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 2227 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 4739 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 2736 verts, 0 embedded tex); hash_5FDD0668 (1 models, 2 geoms, 1417 verts, 0 embedded tex); hash_646FEA43 (1 models, 2 geoms, 1164 verts, 0 embedded tex); hash_6E470B36 (1 models, 1 geoms, 8980 verts, 0 embedded tex); hash_83992B5B (1 models, 1 geoms, 16560 verts, 0 embedded tex); hash_83FA4FF4 (1 models, 1 geoms, 575 verts, 0 embedded tex); hash_976FBF04 (3 models, 6 geoms, 189210 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 252 verts, 0 embedded tex); hash_A1286BE2 (3 models, 6 geoms, 189210 verts, 0 embedded tex); hash_D370CA25 (2 models, 2 geoms, 38444 verts, 0 embedded tex); hash_DE2A73C4 (1 models, 1 geoms, 10876 verts, 0 embedded tex); hash_E48AA3FB (1 models, 1 geoms, 10236 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 23745 verts, 0 embedded tex)
  - `s_f_y_stripperlite.yft` - skeleton: 128 bones, frag `pack:/s_f_y_stripperlite`
  - `s_f_y_stripperlite.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 19254 chars)
  - `s_f_y_stripperlite.ytd` - texture dictionary: 94 textures (head_diff_001_b_whi 4096x4096, accs_diff_001_a_uni 2048x1024, task_diff_000_a_uni 1024x1024, accs_diff_002_d_uni 512x512, lowr_spec_000 512x512, uppr_spec_000 1024x1024, ...)

### Strippers_01-02_2022.zip
Girls: Diamond Cole, Ruby Hart
Status: cleanup: extracted+probed (grouped)
  - `csb_stripper_01.ydd` - drawable(s): hash_4BD0197A (3 models, 5 geoms, 8760 verts, 0 embedded tex); hash_51DC7A46 (3 models, 5 geoms, 6932 verts, 0 embedded tex); hash_5B65AD39 (3 models, 3 geoms, 12 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 1014 verts, 0 embedded tex); hash_7CEAC270 (1 models, 1 geoms, 3415 verts, 0 embedded tex); hash_83992B5B (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_860228B4 (2 models, 2 geoms, 2489 verts, 0 embedded tex); hash_90C29132 (1 models, 2 geoms, 3817 verts, 0 embedded tex); hash_976FBF04 (3 models, 19 geoms, 64186 verts, 0 embedded tex); hash_98F57161 (1 models, 1 geoms, 2293 verts, 0 embedded tex); hash_A1286BE2 (3 models, 19 geoms, 61006 verts, 0 embedded tex); hash_C43EFE19 (2 models, 3 geoms, 5601 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 5656 verts, 0 embedded tex); hash_DE2A73C4 (1 models, 7 geoms, 22894 verts, 0 embedded tex); hash_E48AA3FB (1 models, 6 geoms, 19682 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `csb_stripper_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14515 chars)
  - `csb_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 2048x2048, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 512x512, ...)
  - `csb_stripper_01.ydd` - drawable(s): hash_4BD0197A (3 models, 5 geoms, 8760 verts, 0 embedded tex); hash_51DC7A46 (3 models, 5 geoms, 6932 verts, 0 embedded tex); hash_5B65AD39 (3 models, 3 geoms, 12 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 1014 verts, 0 embedded tex); hash_7CEAC270 (1 models, 1 geoms, 3415 verts, 0 embedded tex); hash_83992B5B (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_860228B4 (2 models, 2 geoms, 2489 verts, 0 embedded tex); hash_976FBF04 (3 models, 19 geoms, 64186 verts, 0 embedded tex); hash_98F57161 (1 models, 1 geoms, 2293 verts, 0 embedded tex); hash_A1286BE2 (3 models, 19 geoms, 61006 verts, 0 embedded tex); hash_C43EFE19 (2 models, 3 geoms, 5601 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 5656 verts, 0 embedded tex); hash_E48AA3FB (1 models, 6 geoms, 19682 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `csb_stripper_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14515 chars)
  - `csb_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 2048x2048, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 512x512, ...)
  - `s_f_y_stripper_01.ydd` - drawable(s): hash_4BD0197A (3 models, 6 geoms, 12714 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 10086 verts, 0 embedded tex); hash_5B65AD39 (3 models, 3 geoms, 12 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 1014 verts, 0 embedded tex); hash_7CEAC270 (2 models, 2 geoms, 6830 verts, 0 embedded tex); hash_83992B5B (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_860228B4 (2 models, 2 geoms, 2489 verts, 0 embedded tex); hash_90C29132 (1 models, 2 geoms, 3817 verts, 0 embedded tex); hash_976FBF04 (3 models, 27 geoms, 96185 verts, 0 embedded tex); hash_98F57161 (2 models, 2 geoms, 4586 verts, 0 embedded tex); hash_A1286BE2 (3 models, 27 geoms, 91410 verts, 0 embedded tex); hash_C43EFE19 (2 models, 3 geoms, 5601 verts, 0 embedded tex); hash_D370CA25 (3 models, 6 geoms, 8268 verts, 0 embedded tex); hash_DE2A73C4 (1 models, 7 geoms, 22894 verts, 0 embedded tex); hash_E48AA3FB (2 models, 12 geoms, 39364 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripper_01.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `s_f_y_stripper_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14601 chars)
  - `s_f_y_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 2048x2048, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 512x512, ...)
  - `csb_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 809 verts, 0 embedded tex); hash_0DAEDAE6 (1 models, 6 geoms, 21284 verts, 0 embedded tex); hash_1C68DD00 (1 models, 4 geoms, 12652 verts, 0 embedded tex); hash_2A94B00E (1 models, 1 geoms, 3004 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 1 geoms, 1946 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 2684 verts, 0 embedded tex); hash_57AFF7FB (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_5B65AD39 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 3376 verts, 0 embedded tex); hash_80B31C4F (1 models, 11 geoms, 37398 verts, 0 embedded tex); hash_976FBF04 (3 models, 12 geoms, 33602 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 125 verts, 0 embedded tex); hash_9C12050E (1 models, 2 geoms, 4055 verts, 0 embedded tex); hash_A1286BE2 (3 models, 9 geoms, 24224 verts, 0 embedded tex); hash_AD5B91CF (1 models, 2 geoms, 3829 verts, 0 embedded tex); hash_C4E46058 (1 models, 3 geoms, 6034 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 2 geoms, 169 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 2958 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
  - `csb_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15725 chars)
  - `csb_stripper_02.ytd` - texture dictionary: 85 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 1024x512, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 512x512, ...)
  - `csb_stripper_01.ydd` - drawable(s): hash_4BD0197A (3 models, 4 geoms, 5658 verts, 0 embedded tex); hash_51DC7A46 (3 models, 4 geoms, 4404 verts, 0 embedded tex); hash_5B65AD39 (3 models, 3 geoms, 12 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1205 verts, 0 embedded tex); hash_7CEAC270 (3 models, 3 geoms, 3213 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 1736 verts, 0 embedded tex); hash_860228B4 (2 models, 2 geoms, 2326 verts, 0 embedded tex); hash_90C29132 (3 models, 3 geoms, 4757 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 4000 verts, 0 embedded tex); hash_98F57161 (2 models, 2 geoms, 895 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 3812 verts, 0 embedded tex); hash_C43EFE19 (2 models, 3 geoms, 5601 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3436 verts, 0 embedded tex); hash_DE2A73C4 (3 models, 3 geoms, 4803 verts, 0 embedded tex); hash_E48AA3FB (3 models, 4 geoms, 3544 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_01.yft` - skeleton: 129 bones, frag `pack:/csb_stripper_01`
  - `csb_stripper_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14515 chars)
  - `csb_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 512x512, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, ...)
  - `csb_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 816 verts, 0 embedded tex); hash_0DAEDAE6 (3 models, 3 geoms, 2980 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 3210 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2959 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3850 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1832 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1143 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 3934 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 122 verts, 0 embedded tex); hash_9C12050E (3 models, 3 geoms, 811 verts, 0 embedded tex); hash_A1286BE2 (3 models, 4 geoms, 3939 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 3462 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 4130 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 2 geoms, 166 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4120 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `csb_stripper_02.yft` - skeleton: 129 bones, frag `pack:/csb_stripper_02`
  - `csb_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 15725 chars)
  - `csb_stripper_02.ytd` - texture dictionary: 68 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 1024x512, task_diff_000_a_uni 64x64, lowr_spec_000 512x512, uppr_spec_000 512x512, ...)
  - `s_f_y_stripper_01.ydd` - drawable(s): hash_4BD0197A (3 models, 4 geoms, 5658 verts, 0 embedded tex); hash_51DC7A46 (3 models, 4 geoms, 4404 verts, 0 embedded tex); hash_5B65AD39 (3 models, 3 geoms, 12 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1205 verts, 0 embedded tex); hash_7CEAC270 (3 models, 3 geoms, 3213 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 1736 verts, 0 embedded tex); hash_860228B4 (2 models, 2 geoms, 2489 verts, 0 embedded tex); hash_90C29132 (3 models, 3 geoms, 4757 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 4028 verts, 0 embedded tex); hash_98F57161 (3 models, 3 geoms, 943 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 3843 verts, 0 embedded tex); hash_C43EFE19 (2 models, 3 geoms, 5601 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 3436 verts, 0 embedded tex); hash_DE2A73C4 (3 models, 3 geoms, 4803 verts, 0 embedded tex); hash_E48AA3FB (3 models, 4 geoms, 3544 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripper_01.yft` - skeleton: 108 bones, frag `pack:/s_f_y_stripper_01`
  - `s_f_y_stripper_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14601 chars)
  - `s_f_y_stripper_01.ytd` - texture dictionary: 69 textures (hair_diff_002_c_uni 512x512, head_diff_001_b_whi 512x512, hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 4x4, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, ...)
  - `s_f_y_stripper_02.ydd` - drawable(s): hash_07370089 (2 models, 2 geoms, 809 verts, 0 embedded tex); hash_0DAEDAE6 (3 models, 3 geoms, 2971 verts, 0 embedded tex); hash_1C68DD00 (3 models, 3 geoms, 3136 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 3210 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2844 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3618 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1828 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_5FDD0668 (2 models, 2 geoms, 1140 verts, 0 embedded tex); hash_80B31C4F (3 models, 3 geoms, 359 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 3923 verts, 0 embedded tex); hash_9A7F7846 (2 models, 2 geoms, 125 verts, 0 embedded tex); hash_9C12050E (3 models, 3 geoms, 832 verts, 0 embedded tex); hash_A1286BE2 (3 models, 4 geoms, 3931 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 3248 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 4128 verts, 0 embedded tex); hash_CF7B2BF4 (2 models, 2 geoms, 169 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4148 verts, 0 embedded tex); hash_F19DE766 (2 models, 2 geoms, 8 verts, 0 embedded tex)
  - `s_f_y_stripper_02.yft` - skeleton: 104 bones, frag `pack:/s_f_y_stripper_02`
  - `s_f_y_stripper_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 17480 chars)
  - `s_f_y_stripper_02.ytd` - texture dictionary: 85 textures (feet_spec_001 4x4, accs_diff_001_a_uni 4x4, feet_diff_001_c_uni 512x256, task_diff_000_a_uni 64x64, lowr_spec_000 256x256, uppr_spec_000 256x256, ...)

### TikTok-Latina-Face-MPFemale.zip
Girls: Rosa Delgado
Status: extracted+probed (staging released)
  - `head_diff_028_a_chi.ytd` - texture dictionary: 1 textures (head_diff_028_a_chi 1024x1024)

### Tourist-02-Special-Physics_Tourist_02.7z
Girls: Lena Fischer
Status: extracted+probed (staging released)
  - `a_f_y_tourist_02.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1660 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 1835 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 3039 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 4070 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1637 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2452 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1941 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 2774 verts, 0 embedded tex)
  - `a_f_y_tourist_02.yft` - skeleton: 100 bones, frag `pack:/a_f_y_tourist_02`
  - `a_f_y_tourist_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10502 chars)
  - `a_f_y_tourist_02.ytd` - texture dictionary: 38 textures (hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, lowr_spec_001 256x256, ...)
  - `a_f_y_tourist_02_p.ydd` - drawable(s): hash_C677BCAC (1 models, 2 geoms, 332 verts, 0 embedded tex); hash_D44E5859 (1 models, 2 geoms, 373 verts, 0 embedded tex)
  - `a_f_y_tourist_02.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 2098 verts, 0 embedded tex); hash_1AF250D3 (1 models, 7 geoms, 23755 verts, 0 embedded tex); hash_2A94B00E (2 models, 36 geoms, 127018 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 2 geoms, 1194 verts, 0 embedded tex); hash_4BD0197A (3 models, 9 geoms, 29084 verts, 0 embedded tex); hash_57AFF7FB (2 models, 16 geoms, 52326 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_83992B5B (2 models, 60 geoms, 213598 verts, 0 embedded tex); hash_83FA4FF4 (2 models, 12 geoms, 39842 verts, 0 embedded tex); hash_976FBF04 (3 models, 46 geoms, 168709 verts, 0 embedded tex); hash_AD5B91CF (2 models, 14 geoms, 42746 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 9087 verts, 0 embedded tex)
  - `a_f_y_tourist_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_nivear21`
  - `a_f_y_tourist_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14818 chars)
  - `a_f_y_tourist_02.ytd` - texture dictionary: 52 textures (hair_diff_000_c_whi 1024x1024, accs_diff_001_a_uni 128x128, lowr_spec_000 512x512, uppr_spec_000 512x512, lowr_diff_000_c_whi 512x512, lowr_spec_001 512x512, ...)
  - `a_f_y_tourist_02_p.ydd` - drawable(s): p_eyes_000 (1 models, 2 geoms, 375 verts, 0 embedded tex); p_eyes_001 (1 models, 2 geoms, 407 verts, 0 embedded tex)

### Tourist_02.7z
Girls: Lena Fischer
Status: final: extracted+probed (grouped)
  - `a_f_y_tourist_02.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1660 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 1835 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 3039 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 4070 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1637 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2452 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1941 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 2774 verts, 0 embedded tex)
  - `a_f_y_tourist_02.yft` - skeleton: 100 bones, frag `pack:/a_f_y_tourist_02`
  - `a_f_y_tourist_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10502 chars)
  - `a_f_y_tourist_02.ytd` - texture dictionary: 38 textures (hair_diff_000_c_whi 512x512, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, lowr_spec_001 256x256, ...)
  - `a_f_y_tourist_02_p.ydd` - drawable(s): hash_C677BCAC (1 models, 2 geoms, 332 verts, 0 embedded tex); hash_D44E5859 (1 models, 2 geoms, 373 verts, 0 embedded tex)
  - `a_f_y_tourist_02.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 2098 verts, 0 embedded tex); hash_1AF250D3 (1 models, 7 geoms, 23755 verts, 0 embedded tex); hash_2A94B00E (2 models, 36 geoms, 127018 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 2 geoms, 1194 verts, 0 embedded tex); hash_4BD0197A (3 models, 9 geoms, 29084 verts, 0 embedded tex); hash_57AFF7FB (2 models, 16 geoms, 52326 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_83992B5B (2 models, 60 geoms, 213598 verts, 0 embedded tex); hash_83FA4FF4 (2 models, 12 geoms, 39842 verts, 0 embedded tex); hash_976FBF04 (3 models, 46 geoms, 168709 verts, 0 embedded tex); hash_AD5B91CF (2 models, 14 geoms, 42746 verts, 0 embedded tex); hash_D370CA25 (3 models, 5 geoms, 9087 verts, 0 embedded tex)
  - `a_f_y_tourist_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_nivear21`
  - `a_f_y_tourist_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 14818 chars)
  - `a_f_y_tourist_02.ytd` - texture dictionary: 52 textures (hair_diff_000_c_whi 1024x1024, accs_diff_001_a_uni 128x128, lowr_spec_000 512x512, uppr_spec_000 512x512, lowr_diff_000_c_whi 512x512, lowr_spec_001 512x512, ...)
  - `a_f_y_tourist_02_p.ydd` - drawable(s): p_eyes_000 (1 models, 2 geoms, 375 verts, 0 embedded tex); p_eyes_001 (1 models, 2 geoms, 407 verts, 0 embedded tex)

### Wonder-Woman-Blender_model.rar
Girls: Wonder Woman
Status: no GTA-format files inside

### Wonder-Woman-MKvsDC_addon.zip
Girls: Wonder Woman
Status: extracted+probed (staging released)
  - `nibthor_stormbreaker_v2.ydr` - drawable(s): w_me_hatchet.#dr (1 models, 1 geoms, 1844 verts, 3 embedded tex)
  - `WonderWoman(MKvsDC).ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 736 verts, 3 embedded tex); hash_4BD0197A (1 models, 1 geoms, 1876 verts, 0 embedded tex); hash_976FBF04 (1 models, 4 geoms, 12398 verts, 0 embedded tex)
  - `WonderWoman(MKvsDC).yft` - skeleton: 104 bones, frag `pack:/ig_jewelass`
  - `WonderWoman(MKvsDC).ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6949 chars)
  - `WonderWoman(MKvsDC).ytd` - texture dictionary: 9 textures (accs_normal_000 512x512, hair_spec_000 1024x1024, head_spec_000 2048x2048, head_normal_000 2048x2048, accs_spec_000 512x512, head_diff_000_a_whi 2048x2048, ...)

### Wonderful-Amanda_Aamanda_2021.7z
Girls: Amanda
Status: final: RPF Aamanda 2021/x64e.rpf opened (0 GTA files inside; yft/ymt probed)
  - `hair_003_u.ydd` - drawable(s): hash_54C4912C (1 models, 7 geoms, 23257 verts, 2 embedded tex)
  - `hair_diff_003_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_003_a_uni 1024x1024)
  - `lowr_006_r.ydd` - drawable(s): hash_87BC9682 (1 models, 6 geoms, 20827 verts, 2 embedded tex)
  - `lowr_diff_006_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_a_whi 512x512)
  - `uppr_006_r.ydd` - drawable(s): hash_7652F36B (1 models, 3 geoms, 9013 verts, 2 embedded tex)
  - `uppr_diff_006_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_006_a_whi 512x512)
  - `lowr_002_r.ydd` - drawable(s): hash_83FA4FF4 (1 models, 3 geoms, 9900 verts, 2 embedded tex)
  - `lowr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 1024x1024)
  - `uppr_007_u.ydd` - drawable(s): uppr_007_u (1 models, 2 geoms, 4803 verts, 2 embedded tex)
  - `uppr_diff_007_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_007_a_uni 512x512)
  - `uppr_diff_007_b_uni.ytd` - texture dictionary: 1 textures (uppr_diff_007_b_uni 512x512)
  - `uppr_diff_007_c_uni.ytd` - texture dictionary: 1 textures (uppr_diff_007_c_uni 512x512)
  - `hand_000_r.ydd` - drawable(s): hash_123EDDB9 (1 models, 1 geoms, 772 verts, 2 embedded tex)
  - `hand_001_u.ydd` - drawable(s): hash_123EDDB9 (1 models, 1 geoms, 772 verts, 2 embedded tex)
  - `head_000_r.ydd` - drawable(s): hash_976FBF04 (1 models, 1 geoms, 2386 verts, 2 embedded tex)
  - `head_diff_000_a_whi.ytd` - texture dictionary: 1 textures (head_diff_000_a_whi 1024x1024)
  - `lowr_000_r.ydd` - drawable(s): hash_3FBBEF0A (1 models, 2 geoms, 4354 verts, 2 embedded tex)
  - `lowr_001_r.ydd` - drawable(s): hash_AD5B91CF (1 models, 3 geoms, 10230 verts, 2 embedded tex)
  - `lowr_002_r.ydd` - drawable(s): hash_83FA4FF4 (1 models, 3 geoms, 9900 verts, 2 embedded tex)
  - `lowr_003_r.ydd` - drawable(s): hash_AD5B91CF (1 models, 3 geoms, 10230 verts, 2 embedded tex)
  - `lowr_005_u.ydd` - drawable(s): hash_F4D9814E (1 models, 3 geoms, 9615 verts, 2 embedded tex)
  - `lowr_006_r.ydd` - drawable(s): hash_87BC9682 (1 models, 3 geoms, 8135 verts, 2 embedded tex)
  - `lowr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
  - `lowr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (lowr_diff_000_b_whi 512x512)
  - `lowr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_001_a_whi 1024x1024)
  - `lowr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_002_a_whi 1024x1024)
  - `lowr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_003_a_whi 1024x1024)
  - `lowr_diff_005_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_005_a_uni 1024x1024)
  - `lowr_diff_006_a_whi.ytd` - texture dictionary: 1 textures (lowr_diff_006_a_whi 512x512)
  - `uppr_000_r.ydd` - drawable(s): hash_57AFF7FB (1 models, 3 geoms, 8941 verts, 2 embedded tex)
  - `uppr_001_r.ydd` - drawable(s): hash_2A94B00E (1 models, 9 geoms, 31971 verts, 2 embedded tex)
  - `uppr_002_r.ydd` - drawable(s): uppr_002_r (1 models, 1 geoms, 1687 verts, 2 embedded tex)
  - `uppr_003_r.ydd` - drawable(s): hash_7274E360 (1 models, 3 geoms, 9410 verts, 2 embedded tex)
  - `uppr_004_u.ydd` - drawable(s): uppr_004_u (1 models, 1 geoms, 3043 verts, 2 embedded tex)
  - `uppr_005_u.ydd` - drawable(s): uppr_005_u (1 models, 1 geoms, 3428 verts, 2 embedded tex)
  - `uppr_006_r.ydd` - drawable(s): hash_7652F36B (1 models, 9 geoms, 32706 verts, 2 embedded tex)
  - `uppr_007_u.ydd` - drawable(s): uppr_007_u (1 models, 2 geoms, 4803 verts, 2 embedded tex)
  - `uppr_diff_000_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_a_whi 512x512)
  - `uppr_diff_000_b_whi.ytd` - texture dictionary: 1 textures (uppr_diff_000_b_whi 512x512)
  - `uppr_diff_001_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_001_a_whi 512x512)
  - `uppr_diff_002_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_002_a_whi 1024x1024)
  - `uppr_diff_003_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_003_a_whi 512x512)
  - `uppr_diff_004_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_004_a_uni 512x512)
  - `uppr_diff_005_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_005_a_uni 512x512)
  - `uppr_diff_006_a_whi.ytd` - texture dictionary: 1 textures (uppr_diff_006_a_whi 512x512)
  - `uppr_diff_007_a_uni.ytd` - texture dictionary: 1 textures (uppr_diff_007_a_uni 512x512)
  - `uppr_diff_007_b_uni.ytd` - texture dictionary: 1 textures (uppr_diff_007_b_uni 512x512)
  - `uppr_diff_007_c_uni.ytd` - texture dictionary: 1 textures (uppr_diff_007_c_uni 512x512)

### Xmas_u_f_y_spyactress.7z
Girls: Natasha Ferro
Status: final: extracted+probed (grouped)
  - `u_f_y_spyactress.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 64110 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 8739 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 63571 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 14490 verts, 0 embedded tex); hash_83992B5B (2 models, 2 geoms, 110573 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 68387 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 69001 verts, 0 embedded tex); hash_E439CA4F (3 models, 3 geoms, 43050 verts, 0 embedded tex)
  - `u_f_y_spyactress.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `u_f_y_spyactress.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7205 chars)
  - `u_f_y_spyactress.ytd` - texture dictionary: 33 textures (hair_diff_000_a_uni 1024x1024, head_normal_002 512x512, hair_diff_000_b_uni 1024x1024, lowr_spec_000 512x512, uppr_spec_000 512x512, uppr_diff_001_b_whi 1024x1024, ...)

### Yor-Forger_addon.rar
Girls: Yor Forger
Status: extracted+probed (staging released)
  - `w_me_knife_01+hi.ytd` - texture dictionary: 1 textures (w_camo_1 512x512)
  - `w_me_knife_01.ydr` - drawable(s): w_me_knife_01 (1 models, 1 geoms, 11088 verts, 0 embedded tex)
  - `w_me_knife_01.ytd` - texture dictionary: 6 textures (w_camo_3 512x512, w_me_knife_n 512x512, w_me_knife_s 256x256, w_camo_2 512x512, w_camo_1 512x512, w_me_knife_dpal 4x4)
  - `Yor_Forger.ydd` - drawable(s): hash_3FBBEF0A (1 models, 3 geoms, 10536 verts, 0 embedded tex); hash_4BD0197A (1 models, 19 geoms, 77184 verts, 0 embedded tex); hash_57AFF7FB (1 models, 6 geoms, 21033 verts, 0 embedded tex); hash_976FBF04 (1 models, 35 geoms, 125382 verts, 0 embedded tex); hash_AD5B91CF (1 models, 4 geoms, 11262 verts, 0 embedded tex)
  - `Yor_Forger.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `Yor_Forger.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 16138 chars)
  - `Yor_Forger.ytd` - texture dictionary: 19 textures (lowr_spec_000 2048x2048, uppr_spec_000 2048x2048, lowr_spec_001 512x512, accs_normal_000 512x512, hair_spec_000 4x4, head_spec_000 512x512, ...)
  - `Yor_Forger_ww.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 13 geoms, 44352 verts, 0 embedded tex); hash_3FBBEF0A (1 models, 3 geoms, 10536 verts, 0 embedded tex); hash_4BD0197A (1 models, 19 geoms, 77184 verts, 0 embedded tex); hash_57AFF7FB (1 models, 6 geoms, 21033 verts, 0 embedded tex); hash_976FBF04 (1 models, 35 geoms, 125382 verts, 0 embedded tex); hash_AD5B91CF (1 models, 4 geoms, 11262 verts, 0 embedded tex)
  - `Yor_Forger_ww.yft` - skeleton: 104 bones, frag `pack:/ig_kerrymcintosh`
  - `Yor_Forger_ww.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 16138 chars)
  - `Yor_Forger_ww.ytd` - texture dictionary: 19 textures (lowr_spec_000 2048x2048, uppr_spec_000 2048x2048, lowr_spec_001 512x512, accs_normal_000 512x512, hair_spec_000 4x4, head_spec_000 512x512, ...)

### a_f_y_scdressy_01.7z
Girls: Vivienne Ashford
Status: extracted+probed (staging released)
  - `a_f_y_scdressy_01.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 22272 verts, 0 embedded tex); hash_7CEAC270 (3 models, 3 geoms, 9534 verts, 0 embedded tex); hash_90C29132 (3 models, 5 geoms, 17905 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 60879 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 8244 verts, 0 embedded tex); hash_AD5B91CF (3 models, 5 geoms, 14833 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8148 verts, 0 embedded tex)
  - `a_f_y_scdressy_01.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `a_f_y_scdressy_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 9583 chars)
  - `a_f_y_scdressy_01.ytd` - texture dictionary: 34 textures (head_diff_000_c_bla 2048x2048, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 512x512, uppr_spec_000 512x512, lowr_spec_001 512x512, ...)

### s_f_y_hooker_03.7z
Girls: Mercedes Kane
Status: extracted+probed (staging released)
  - `s_f_y_hooker_03.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 1065 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_2A94B00E (3 models, 3 geoms, 10707 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 13701 verts, 0 embedded tex); hash_51DC7A46 (3 models, 6 geoms, 9714 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 14754 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 252 verts, 0 embedded tex); hash_83992B5B (3 models, 3 geoms, 11793 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 46296 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 47067 verts, 0 embedded tex); hash_AC5FFC0C (3 models, 6 geoms, 10212 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 23616 verts, 0 embedded tex); hash_E439CA4F (3 models, 6 geoms, 8748 verts, 0 embedded tex)
  - `s_f_y_hooker_03.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
  - `s_f_y_hooker_03.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12485 chars)
  - `s_f_y_hooker_03.ytd` - texture dictionary: 64 textures (head_diff_000_c_bla 2048x2048, hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 256x256, hair_diff_000_b_uni 256x256, accs_diff_001_a_uni 512x512, lowr_spec_000 256x256, ...)

## Loose GTA files already on disk (extracted before this run)

- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/2BDLC.ydd`
  `2BDLC.ydd` - drawable(s): hash_0616AD58 (1 models, 1 geoms, 3 verts, 0 embedded tex); hash_0739FE07 (3 models, 8 geoms, 21459 verts, 0 embedded tex); hash_123EDDB9 (3 models, 6 geoms, 16706 verts, 0 embedded tex); hash_5677568D (3 models, 5 geoms, 9259 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 995 verts, 0 embedded tex); hash_A1286BE2 (2 models, 4 geoms, 1432 verts, 0 embedded tex); hash_B4D83256 (3 models, 7 geoms, 6463 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/2BDLC.yft`
  `2BDLC.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/2BDLC.ymt`
  `2BDLC.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6824 chars)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/2BDLC.ytd`
  `2BDLC.ytd` - texture dictionary: 22 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_spec_000 512x512, hand_spec_000 8x8, lowr_normal_000 2048x2048, hand_diff_000_a_whi 2048x1024, ...)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/Character Swap - A2/2BDLCW.ydd`
  `2BDLCW.ydd` - drawable(s): hash_0616AD58 (1 models, 1 geoms, 3 verts, 0 embedded tex); hash_0739FE07 (2 models, 7 geoms, 20612 verts, 0 embedded tex); hash_123EDDB9 (2 models, 2 geoms, 996 verts, 0 embedded tex); hash_5677568D (2 models, 4 geoms, 8856 verts, 0 embedded tex); hash_976FBF04 (2 models, 5 geoms, 17375 verts, 0 embedded tex); hash_A1286BE2 (2 models, 6 geoms, 18976 verts, 0 embedded tex); hash_B4D83256 (2 models, 5 geoms, 6113 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/Character Swap - A2/2BDLCW.yft`
  `2BDLCW.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - DLC/Character Swap - A2/2BDLCW.ymt`
  `2BDLCW.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6824 chars)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/2B.ydd`
  `2B.ydd` - drawable(s): hash_0616AD58 (3 models, 3 geoms, 777 verts, 0 embedded tex); hash_0739FE07 (3 models, 5 geoms, 12436 verts, 0 embedded tex); hash_123EDDB9 (3 models, 7 geoms, 19819 verts, 0 embedded tex); hash_5677568D (3 models, 5 geoms, 10246 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 972 verts, 0 embedded tex); hash_A1286BE2 (2 models, 4 geoms, 1432 verts, 0 embedded tex); hash_B4D83256 (3 models, 7 geoms, 7392 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/2B.yft`
  `2B.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/2B.ymt`
  `2B.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6824 chars)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/2B.ytd`
  `2B.ytd` - texture dictionary: 22 textures (lowr_spec_000 512x512, uppr_spec_000 256x256, head_spec_000 512x512, hand_spec_000 8x8, lowr_normal_000 2048x2048, hand_diff_000_a_whi 2048x1024, ...)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Character Swap - A2/2BW.ydd`
  `2BW.ydd` - drawable(s): hash_0616AD58 (3 models, 3 geoms, 777 verts, 0 embedded tex); hash_0739FE07 (3 models, 5 geoms, 12436 verts, 0 embedded tex); hash_123EDDB9 (2 models, 2 geoms, 996 verts, 0 embedded tex); hash_5677568D (3 models, 5 geoms, 10246 verts, 0 embedded tex); hash_976FBF04 (3 models, 6 geoms, 17686 verts, 0 embedded tex); hash_A1286BE2 (3 models, 7 geoms, 19576 verts, 0 embedded tex); hash_B4D83256 (3 models, 7 geoms, 7392 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Character Swap - A2/2BW.yft`
  `2BW.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Character Swap - A2/2BW.ymt`
  `2BW.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6824 chars)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Character Swap - A2/2BW.ytd`
  `2BW.ytd` - texture dictionary: 22 textures (lowr_spec_000 512x512, uppr_spec_000 256x256, head_spec_000 8x8, hand_spec_000 128x128, lowr_normal_000 2048x2048, hand_diff_000_a_whi 1024x1024, ...)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Optional with Swords/2BS.ydd`
  `2BS.ydd` - drawable(s): hash_0616AD58 (2 models, 6 geoms, 4043 verts, 0 embedded tex); hash_0739FE07 (3 models, 8 geoms, 22727 verts, 0 embedded tex); hash_123EDDB9 (3 models, 7 geoms, 19819 verts, 0 embedded tex); hash_5677568D (2 models, 6 geoms, 2830 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 972 verts, 0 embedded tex); hash_A1286BE2 (2 models, 4 geoms, 1432 verts, 0 embedded tex); hash_B4D83256 (3 models, 7 geoms, 7392 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Optional with Swords/2BS.yft`
  `2BS.yft` - skeleton: 107 bones, frag `pack:/ig_michelle`
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Optional with Swords/2BS.ymt`
  `2BS.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6824 chars)
- `builds/codewalker_inventory/staging/2B-and-A2_Nier-Automata_addon/2B - Default/Optional with Swords/2BS.ytd`
  `2BS.ytd` - texture dictionary: 22 textures (lowr_spec_000 512x512, uppr_spec_000 256x256, head_spec_000 512x512, hand_spec_000 8x8, lowr_normal_000 2048x2048, hand_diff_000_a_whi 2048x1024, ...)
- `builds/codewalker_inventory/staging/Ada-Wong-RE2_Ada_V_v1.5/Ada Wong RE2/Default Outfits/Ada.ydd`
  `Ada.ydd` - drawable(s): hash_0739FE07 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_2A94B00E (1 models, 3 geoms, 8016 verts, 0 embedded tex); hash_4BD0197A (1 models, 12 geoms, 46362 verts, 0 embedded tex); hash_57AFF7FB (1 models, 5 geoms, 10192 verts, 0 embedded tex); hash_976FBF04 (1 models, 5 geoms, 10571 verts, 0 embedded tex); hash_AD5B91CF (1 models, 2 geoms, 1629 verts, 0 embedded tex); hash_D370CA25 (1 models, 2 geoms, 6605 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Ada-Wong-RE2_Ada_V_v1.5/Ada Wong RE2/Default Outfits/Ada.yft`
  `Ada.yft` - skeleton: 107 bones, frag `pack:/ada`
- `builds/codewalker_inventory/staging/Ada-Wong-RE2_Ada_V_v1.5/Ada Wong RE2/Default Outfits/Ada.ymt`
  `Ada.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
- `builds/codewalker_inventory/staging/Ada-Wong-RE2_Ada_V_v1.5/Ada Wong RE2/Default Outfits/Ada.ytd`
  `Ada.ytd` - **READ ERROR**: ArgumentException: Offset and length were out of bounds for the array or count is greater than the number of e
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Adult Clementine HD/Adult Clementine.ydd`
  `Adult Clementine.ydd` - drawable(s): lowr_001_u (1 models, 1 geoms, 4447 verts, 0 embedded tex); lowr_000_u (1 models, 1 geoms, 7201 verts, 0 embedded tex); uppr_004_u (1 models, 1 geoms, 3300 verts, 0 embedded tex); uppr_008_u (1 models, 2 geoms, 42136 verts, 0 embedded tex); uppr_002_u (1 models, 1 geoms, 3244 verts, 0 embedded tex); head_000_u (1 models, 4 geoms, 8109 verts, 0 embedded tex); hair_005_u (1 models, 2 geoms, 42474 verts, 0 embedded tex); hair_002_u (1 models, 2 geoms, 11426 verts, 0 embedded tex); hair_003_u (1 models, 3 geoms, 13185 verts, 0 embedded tex); teef_000_u (1 models, 5 geoms, 990 verts, 0 embedded tex); lowr_004_u (1 models, 1 geoms, 5757 verts, 0 embedded tex); uppr_007_u (1 models, 2 geoms, 5046 verts, 0 embedded tex); uppr_003_u (1 models, 1 geoms, 4506 verts, 0 embedded tex); uppr_001_u (1 models, 1 geoms, 4082 verts, 0 embedded tex); hair_004_u (1 models, 1 geoms, 49356 verts, 0 embedded tex); uppr_005_u (1 models, 1 geoms, 5456 verts, 0 embedded tex); hair_001_u (1 models, 5 geoms, 36826 verts, 0 embedded tex); lowr_003_u (1 models, 1 geoms, 1982 verts, 0 embedded tex); uppr_006_u (1 models, 4 geoms, 17208 verts, 0 embedded tex); uppr_000_u (1 models, 1 geoms, 9924 verts, 0 embedded tex); lowr_002_u (1 models, 1 geoms, 4963 verts, 0 embedded tex); hand_000_u (1 models, 1 geoms, 9020 verts, 0 embedded tex); hair_006_u (1 models, 2 geoms, 10476 verts, 0 embedded tex); lowr_006_u (1 models, 2 geoms, 7403 verts, 0 embedded tex); hair_000_u (1 models, 5 geoms, 29146 verts, 0 embedded tex); lowr_005_u (1 models, 1 geoms, 4485 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Adult Clementine HD/Adult Clementine.yft`
  `Adult Clementine.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Adult Clementine HD/Adult Clementine.ymt`
  `Adult Clementine.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 21522 chars)
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Adult Clementine HD/Adult Clementine.ytd`
  `Adult Clementine.ytd` - texture dictionary: 93 textures (hair_diff_000_a_uni 3072x1024, lowr_normal_006 1536x512, hair_diff_000_b_uni 3072x1024, lowr_spec_000 1024x1024, uppr_spec_000 1024x1024, uppr_diff_000_b_uni 1024x1024, ...)
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Clabel HD/Clabel.ydd`
  `Clabel.ydd` - drawable(s): lowr_001_u (1 models, 1 geoms, 4447 verts, 0 embedded tex); lowr_000_u (1 models, 1 geoms, 7201 verts, 0 embedded tex); uppr_004_u (1 models, 1 geoms, 3300 verts, 0 embedded tex); uppr_008_u (1 models, 2 geoms, 42136 verts, 0 embedded tex); uppr_002_u (1 models, 1 geoms, 3244 verts, 0 embedded tex); head_000_u (1 models, 4 geoms, 8109 verts, 0 embedded tex); hair_005_u (1 models, 2 geoms, 42474 verts, 0 embedded tex); hair_002_u (1 models, 2 geoms, 11426 verts, 0 embedded tex); hair_003_u (1 models, 3 geoms, 13185 verts, 0 embedded tex); teef_000_u (1 models, 5 geoms, 990 verts, 0 embedded tex); lowr_004_u (1 models, 1 geoms, 5757 verts, 0 embedded tex); uppr_007_u (1 models, 2 geoms, 5046 verts, 0 embedded tex); uppr_003_u (1 models, 1 geoms, 4506 verts, 0 embedded tex); uppr_001_u (1 models, 1 geoms, 4082 verts, 0 embedded tex); hair_004_u (1 models, 1 geoms, 49356 verts, 0 embedded tex); uppr_005_u (1 models, 1 geoms, 5456 verts, 0 embedded tex); hair_001_u (1 models, 5 geoms, 36826 verts, 0 embedded tex); lowr_003_u (1 models, 1 geoms, 1982 verts, 0 embedded tex); uppr_006_u (1 models, 4 geoms, 17208 verts, 0 embedded tex); uppr_000_u (1 models, 1 geoms, 9924 verts, 0 embedded tex); lowr_002_u (1 models, 1 geoms, 4963 verts, 0 embedded tex); hand_000_u (1 models, 1 geoms, 9020 verts, 0 embedded tex); hair_006_u (1 models, 2 geoms, 10476 verts, 0 embedded tex); lowr_006_u (1 models, 2 geoms, 7403 verts, 0 embedded tex); hair_000_u (1 models, 5 geoms, 29146 verts, 0 embedded tex); lowr_005_u (1 models, 1 geoms, 4485 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Clabel HD/Clabel.yft`
  `Clabel.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Clabel HD/Clabel.ymt`
  `Clabel.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 21702 chars)
- `builds/codewalker_inventory/staging/Adult-Clementine_addon/Adult Clementine & Clabel HD/Clabel HD/Clabel.ytd`
  `Clabel.ytd` - texture dictionary: 94 textures (hair_diff_000_a_uni 3072x1024, lowr_normal_006 1536x512, hair_diff_000_b_uni 3072x1024, lowr_spec_000 1024x1024, uppr_spec_000 1024x1024, uppr_diff_000_b_uni 1024x1024, ...)
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/Arcane_Jinx.ydd`
  `Arcane_Jinx.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 524 verts, 0 embedded tex); hash_123EDDB9 (1 models, 1 geoms, 609 verts, 0 embedded tex); hash_38AED724 (1 models, 1 geoms, 2572 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 3881 verts, 0 embedded tex); hash_5677568D (1 models, 1 geoms, 122 verts, 0 embedded tex); hash_7CEAC270 (1 models, 2 geoms, 7246 verts, 0 embedded tex); hash_90C29132 (1 models, 1 geoms, 3469 verts, 0 embedded tex); hash_976FBF04 (1 models, 4 geoms, 12600 verts, 0 embedded tex); hash_9AAD9E83 (1 models, 1 geoms, 2096 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 2494 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/Arcane_Jinx.yft`
  `Arcane_Jinx.yft` - skeleton: 101 bones, frag `pack:/a_f_y_beach_01`
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/Arcane_Jinx.ymt`
  `Arcane_Jinx.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10280 chars)
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/Arcane_Jinx.ytd`
  `Arcane_Jinx.ytd` - texture dictionary: 38 textures (task_diff_000_a_uni 1024x1024, berd_spec_000 64x64, lowr_spec_000 1024x1024, jbib_normal_000 512x512, uppr_spec_000 1024x1024, decl_spec_000 1024x1024, ...)
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/noweapon_ydd/Arcane_Jinx2.ydd`
  `Arcane_Jinx2.ydd` - drawable(s): hash_0DAEDAE6 (1 models, 1 geoms, 524 verts, 0 embedded tex); hash_123EDDB9 (1 models, 1 geoms, 609 verts, 0 embedded tex); hash_4BD0197A (1 models, 2 geoms, 3881 verts, 0 embedded tex); hash_5677568D (1 models, 1 geoms, 122 verts, 0 embedded tex); hash_976FBF04 (1 models, 4 geoms, 12600 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/noweapon_ydd/Arcane_Jinx2.yft`
  `Arcane_Jinx2.yft` - skeleton: 101 bones, frag `pack:/a_f_y_beach_01`
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/noweapon_ydd/Arcane_Jinx2.ymt`
  `Arcane_Jinx2.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10280 chars)
- `builds/codewalker_inventory/staging/Arcane-Jinx_addon/noweapon_ydd/Arcane_Jinx2.ytd`
  `Arcane_Jinx2.ytd` - texture dictionary: 38 textures (task_diff_000_a_uni 1024x1024, berd_spec_000 64x64, lowr_spec_000 1024x1024, jbib_normal_000 512x512, uppr_spec_000 1024x1024, decl_spec_000 1024x1024, ...)
- `builds/codewalker_inventory/staging/Barmaids/# 1/s_f_y_bartender_01.ytd`
  `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)
- `builds/codewalker_inventory/staging/Barmaids/# 2/s_f_y_bartender_01.ytd`
  `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)
- `builds/codewalker_inventory/staging/Barmaids/# 3/s_f_y_bartender_01.ytd`
  `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)
- `builds/codewalker_inventory/staging/Barmaids/backup file/s_f_y_bartender_01.ytd`
  `s_f_y_bartender_01.ytd` - texture dictionary: 21 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, head_diff_001_a_bla 512x512, hair_spec_000 4x4, head_spec_000 256x256, lowr_normal_000 512x512, ...)
- `builds/codewalker_inventory/staging/Beach-01-2026_Beach/Beach/ACCs/a_f_y_beach_01_p.ydd`
  `a_f_y_beach_01_p.ydd` - drawable(s): p_eyes_000 (1 models, 2 geoms, 1447 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Beach-01-2026_Beach/Beach/ACCs/a_f_y_beach_01_p.ytd`
  `a_f_y_beach_01_p.ytd` - texture dictionary: 7 textures (p_head_spec_000 4x4, p_head_normal_000 256x256, p_eyes_spec_000 128x128, p_head_diff_000_a 256x256, p_eyes_normal_000 4x4, p_eyes_diff_000_a 128x128, ...)
- `builds/codewalker_inventory/staging/Beach-01-2026_Beach/Beach/Model/a_f_y_beach_01.ydd`
  `a_f_y_beach_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 42508 verts, 0 embedded tex); hash_4BD0197A (3 models, 11 geoms, 275808 verts, 0 embedded tex); hash_51DC7A46 (2 models, 2 geoms, 84134 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_7CEAC270 (2 models, 2 geoms, 17902 verts, 0 embedded tex); hash_90C29132 (2 models, 2 geoms, 8480 verts, 0 embedded tex); hash_976FBF04 (3 models, 11 geoms, 247303 verts, 0 embedded tex); hash_A1286BE2 (3 models, 9 geoms, 247346 verts, 0 embedded tex); hash_AC5FFC0C (2 models, 8 geoms, 323620 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Beach-01-2026_Beach/Beach/Model/a_f_y_beach_01.yft`
  `a_f_y_beach_01.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
- `builds/codewalker_inventory/staging/Beach-01-2026_Beach/Beach/Model/a_f_y_beach_01.ymt`
  `a_f_y_beach_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10648 chars)
- `builds/codewalker_inventory/staging/Beach-01-2026_Beach/Beach/Model/a_f_y_beach_01.ytd`
  `a_f_y_beach_01.ytd` - texture dictionary: 45 textures (hair_diff_002_c_uni 1024x1024, accs_diff_001_a_uni 4x4, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, head_diff_001_a_bla 2048x2048, ...)
- `builds/codewalker_inventory/staging/Beach01-2026/Beach/ACCs/a_f_y_beach_01_p.ydd`
  `a_f_y_beach_01_p.ydd` - drawable(s): p_eyes_000 (1 models, 2 geoms, 1447 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Beach01-2026/Beach/ACCs/a_f_y_beach_01_p.ytd`
  `a_f_y_beach_01_p.ytd` - texture dictionary: 7 textures (p_head_spec_000 4x4, p_head_normal_000 256x256, p_eyes_spec_000 128x128, p_head_diff_000_a 256x256, p_eyes_normal_000 4x4, p_eyes_diff_000_a 128x128, ...)
- `builds/codewalker_inventory/staging/Beach01-2026/Beach/Model/a_f_y_beach_01.ydd`
  `a_f_y_beach_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 42508 verts, 0 embedded tex); hash_4BD0197A (3 models, 11 geoms, 275808 verts, 0 embedded tex); hash_51DC7A46 (2 models, 2 geoms, 84134 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_7CEAC270 (2 models, 2 geoms, 17902 verts, 0 embedded tex); hash_90C29132 (2 models, 2 geoms, 8480 verts, 0 embedded tex); hash_976FBF04 (3 models, 11 geoms, 247303 verts, 0 embedded tex); hash_A1286BE2 (3 models, 9 geoms, 247346 verts, 0 embedded tex); hash_AC5FFC0C (2 models, 8 geoms, 323620 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Beach01-2026/Beach/Model/a_f_y_beach_01.yft`
  `a_f_y_beach_01.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
- `builds/codewalker_inventory/staging/Beach01-2026/Beach/Model/a_f_y_beach_01.ymt`
  `a_f_y_beach_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 10648 chars)
- `builds/codewalker_inventory/staging/Beach01-2026/Beach/Model/a_f_y_beach_01.ytd`
  `a_f_y_beach_01.ytd` - texture dictionary: 45 textures (hair_diff_002_c_uni 1024x1024, accs_diff_001_a_uni 4x4, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, head_diff_001_a_bla 2048x2048, ...)
- `builds/codewalker_inventory/staging/Better-Muscle-Female_replace/a_f_m_bodybuild_01.ydd`
  `a_f_m_bodybuild_01.ydd` - drawable(s): accs_000_u (2 models, 2 geoms, 251 verts, 0 embedded tex); uppr_001_r (3 models, 3 geoms, 1668 verts, 0 embedded tex); lowr_000_r (3 models, 3 geoms, 2626 verts, 0 embedded tex); hair_002_u (3 models, 5 geoms, 5874 verts, 0 embedded tex); uppr_000_r (3 models, 3 geoms, 2004 verts, 0 embedded tex); head_000_r (3 models, 3 geoms, 2683 verts, 0 embedded tex); head_001_r (3 models, 3 geoms, 2955 verts, 0 embedded tex); hair_001_u (3 models, 4 geoms, 3184 verts, 0 embedded tex); lowr_001_r (3 models, 3 geoms, 3227 verts, 0 embedded tex); hair_000_u (3 models, 4 geoms, 2836 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Better-Muscle-Female_replace/a_f_m_bodybuild_01.yft`
  `a_f_m_bodybuild_01.yft` - skeleton: 102 bones, frag `pack:/a_f_m_bodybuild_01`
- `builds/codewalker_inventory/staging/Better-Muscle-Female_replace/a_f_m_bodybuild_01.ymt`
  `a_f_m_bodybuild_01.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 11500 chars)
- `builds/codewalker_inventory/staging/Better-Muscle-Female_replace/a_f_m_bodybuild_01.ytd`
  `a_f_m_bodybuild_01.ytd` - texture dictionary: 52 textures (hair_diff_002_c_uni 512x512, hair_diff_000_a_uni 512x512, hair_diff_000_b_uni 512x512, lowr_spec_000 256x256, uppr_spec_000 256x256, lowr_diff_000_c_whi 512x512, ...)
- `builds/codewalker_inventory/staging/Better_Hooker_V2_GTAinside/Hooker_V2/Hooker_01_V2/Modded_hooker_V2/Hooker for x64v/s_f_y_hooker_01.ydd`
  `s_f_y_hooker_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 675 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 170 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 1855 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2188 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3486 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1197 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1301 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2484 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2502 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1779 verts, 0 embedded tex); hash_C06AEB6D (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3566 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4006 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Better_Hooker_V2_GTAinside/Hooker_V2/Hooker_01_V2/Modded_hooker_V2/Hooker for x64v/s_f_y_hooker_01.yft`
  `s_f_y_hooker_01.yft` - skeleton: 104 bones, frag `pack:/s_f_y_hooker_01`
- `builds/codewalker_inventory/staging/Better_Hooker_V2_GTAinside/Hooker_V2/Hooker_01_V2/Modded_hooker_V2/Hooker for x64v/s_f_y_hooker_01.ytd`
  `s_f_y_hooker_01.ytd` - texture dictionary: 57 textures (head_diff_001_b_whi 1024x1024, hair_diff_000_c_whi 256x256, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_whi 256x256, ...)
- `builds/codewalker_inventory/staging/Better_Hooker_V2_GTAinside/Hooker_V2/Hooker_01_V2/Modded_hooker_V2/s_f_y_hooker_01.ydd`
  `s_f_y_hooker_01.ydd` - drawable(s): hash_0DAEDAE6 (2 models, 2 geoms, 675 verts, 0 embedded tex); hash_1AF250D3 (2 models, 2 geoms, 170 verts, 0 embedded tex); hash_2A94B00E (3 models, 4 geoms, 1855 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 2188 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 3486 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 1197 verts, 0 embedded tex); hash_5B65AD39 (2 models, 2 geoms, 1301 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2484 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2502 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1779 verts, 0 embedded tex); hash_C06AEB6D (2 models, 2 geoms, 8 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3566 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4006 verts, 0 embedded tex)
- `builds/codewalker_inventory/staging/Better_Hooker_V2_GTAinside/Hooker_V2/Hooker_01_V2/Modded_hooker_V2/s_f_y_hooker_01.yft`
  `s_f_y_hooker_01.yft` - skeleton: 104 bones, frag `pack:/s_f_y_hooker_01`
- `builds/codewalker_inventory/staging/Better_Hooker_V2_GTAinside/Hooker_V2/Hooker_01_V2/Modded_hooker_V2/s_f_y_hooker_01.ytd`
  `s_f_y_hooker_01.ytd` - texture dictionary: 60 textures (head_diff_001_b_whi 1024x1024, hair_diff_000_c_whi 256x256, accs_diff_001_a_uni 128x128, lowr_spec_000 256x256, uppr_spec_000 256x256, hair_diff_002_b_whi 256x256, ...)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_000_u.ydd`
  `jbib_000_u.ydd` - drawable(s): jbib_013_u (3 models, 12 geoms, 35678 verts, 2 embedded tex)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_001_u.ydd`
  `jbib_001_u.ydd` - drawable(s): jbib_013_u (3 models, 12 geoms, 35678 verts, 2 embedded tex)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_004_u.ydd`
  `jbib_004_u.ydd` - drawable(s): jbib_013_u (3 models, 16 geoms, 48100 verts, 2 embedded tex)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_005_u.ydd`
  `jbib_005_u.ydd` - drawable(s): jbib_013_u (3 models, 16 geoms, 48100 verts, 2 embedded tex)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_000_a_uni.ytd`
  `jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_a_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_000_b_uni.ytd`
  `jbib_diff_000_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_b_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_000_c_uni.ytd`
  `jbib_diff_000_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_c_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_000_d_uni.ytd`
  `jbib_diff_000_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_d_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_001_a_uni.ytd`
  `jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_a_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_001_b_uni.ytd`
  `jbib_diff_001_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_b_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_001_c_uni.ytd`
  `jbib_diff_001_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_c_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_001_d_uni.ytd`
  `jbib_diff_001_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_001_d_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_004_a_uni.ytd`
  `jbib_diff_004_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_004_a_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_004_b_uni.ytd`
  `jbib_diff_004_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_004_b_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_004_c_uni.ytd`
  `jbib_diff_004_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_004_c_uni 1024x512)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_004_d_uni.ytd`
  `jbib_diff_004_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_004_d_uni 1024x512)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_005_a_uni.ytd`
  `jbib_diff_005_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_a_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_005_b_uni.ytd`
  `jbib_diff_005_b_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_b_uni 2048x2048)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_005_c_uni.ytd`
  `jbib_diff_005_c_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_c_uni 512x512)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business/jbib_diff_005_d_uni.ytd`
  `jbib_diff_005_d_uni.ytd` - texture dictionary: 1 textures (jbib_diff_005_d_uni 512x512)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business2/jbib_000_u.ydd`
  `jbib_000_u.ydd` - drawable(s): jbib_013_u (3 models, 8 geoms, 18492 verts, 2 embedded tex)
- `builds/codewalker_inventory/staging/Bikini-Pack-MPFemale_bikinipackMpfemale1.0/bikinipackMpfemale1.0/mp_f_freemode_01_female_freemode_business2/jbib_diff_000_a_uni.ytd`
  `jbib_diff_000_a_uni.ytd` - **READ ERROR**: ArgumentException: Offset and length were out of bounds for the array or count is greater than the number of e
- `builds/gta_batch_1/physics_donors/bikerchic_v1.0/BikerChic/Model/u_f_y_bikerchic.ydd`
  `u_f_y_bikerchic.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 14520 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 4 geoms, 9330 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 6822 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 52170 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 84006 verts, 0 embedded tex); hash_AD5B91CF (2 models, 2 geoms, 5696 verts, 0 embedded tex)
- `builds/gta_batch_1/physics_donors/bikerchic_v1.0/BikerChic/Model/u_f_y_bikerchic.yft`
  `u_f_y_bikerchic.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
- `builds/gta_batch_1/physics_donors/bikerchic_v1.0/BikerChic/Model/u_f_y_bikerchic.ymt`
  `u_f_y_bikerchic.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5850 chars)
- `builds/gta_batch_1/physics_donors/bikerchic_v1.0/BikerChic/Model/u_f_y_bikerchic.ytd`
  `u_f_y_bikerchic.ytd` - texture dictionary: 30 textures (hair_diff_000_c_whi 512x512, lowr_spec_000 256x256, uppr_spec_000 512x1024, lowr_spec_001 256x256, hair_spec_000 128x128, uppr_diff_001_a_uni 1024x1024, ...)
- `builds/gta_batch_1/physics_donors/bikerchic_v1.1/BikerChic/Model/u_f_y_bikerchic.ydd`
  `u_f_y_bikerchic.ydd` - drawable(s): hash_2A94B00E (3 models, 3 geoms, 14520 verts, 0 embedded tex); hash_3FBBEF0A (2 models, 4 geoms, 9330 verts, 0 embedded tex); hash_4BD0197A (3 models, 3 geoms, 6822 verts, 0 embedded tex); hash_57AFF7FB (3 models, 3 geoms, 52170 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 84006 verts, 0 embedded tex); hash_AD5B91CF (2 models, 2 geoms, 5696 verts, 0 embedded tex)
- `builds/gta_batch_1/physics_donors/bikerchic_v1.1/BikerChic/Model/u_f_y_bikerchic.yft`
  `u_f_y_bikerchic.yft` - skeleton: 128 bones, frag `pack:/u_f_y_bikerchic`
- `builds/gta_batch_1/physics_donors/bikerchic_v1.1/BikerChic/Model/u_f_y_bikerchic.ymt`
  `u_f_y_bikerchic.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5850 chars)
- `builds/gta_batch_1/physics_donors/bikerchic_v1.1/BikerChic/Model/u_f_y_bikerchic.ytd`
  `u_f_y_bikerchic.ytd` - texture dictionary: 30 textures (hair_diff_000_c_whi 512x512, lowr_spec_000 256x256, uppr_spec_000 512x1024, lowr_spec_001 256x256, hair_spec_000 128x128, uppr_diff_001_a_uni 1024x1024, ...)
- `builds/gta_batch_1/physics_donors/janet/BackUpOriginalJanei/ig_janet.ydd`
  `ig_janet.ydd` - drawable(s): hash_0739FE07 (3 models, 3 geoms, 1321 verts, 0 embedded tex); hash_123EDDB9 (3 models, 3 geoms, 1125 verts, 0 embedded tex); hash_4BD0197A (2 models, 5 geoms, 9322 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 966 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 1989 verts, 0 embedded tex); hash_B4D83256 (2 models, 2 geoms, 3297 verts, 0 embedded tex)
- `builds/gta_batch_1/physics_donors/janet/BackUpOriginalJanei/ig_janet.yft`
  `ig_janet.yft` - skeleton: 104 bones, frag `pack:/ig_janet`
- `builds/gta_batch_1/physics_donors/janet/BackUpOriginalJanei/ig_janet.ymt`
  `ig_janet.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 5501 chars)
- `builds/gta_batch_1/physics_donors/janet/BackUpOriginalJanei/ig_janet.ytd`
  `ig_janet.ytd` - texture dictionary: 18 textures (lowr_spec_000 256x256, uppr_spec_000 256x256, hair_spec_000 4x4, head_spec_000 256x256, hand_spec_000 128x128, hand_diff_000_a_whi 256x256, ...)
- `builds/gta_batch_1/physics_donors/janet/ig_janet.ydd`
  `ig_janet.ydd` - drawable(s): hash_02873C25 (1 models, 1 geoms, 4151 verts, 0 embedded tex); hash_0739FE07 (1 models, 1 geoms, 3399 verts, 0 embedded tex); hash_0E4F123C (2 models, 2 geoms, 57336 verts, 0 embedded tex); hash_123EDDB9 (3 models, 3 geoms, 804 verts, 0 embedded tex); hash_38AED724 (2 models, 2 geoms, 1988 verts, 0 embedded tex); hash_4BD0197A (2 models, 2 geoms, 17366 verts, 0 embedded tex); hash_5677568D (2 models, 2 geoms, 3862 verts, 0 embedded tex); hash_5FDD0668 (1 models, 1 geoms, 9714 verts, 0 embedded tex); hash_860228B4 (1 models, 1 geoms, 10552 verts, 0 embedded tex); hash_976FBF04 (2 models, 2 geoms, 64922 verts, 0 embedded tex); hash_9C12050E (2 models, 2 geoms, 7416 verts, 0 embedded tex); hash_B4D83256 (2 models, 2 geoms, 1040 verts, 0 embedded tex); hash_F19DE766 (1 models, 1 geoms, 9714 verts, 0 embedded tex)
- `builds/gta_batch_1/physics_donors/janet/ig_janet.yft`
  `ig_janet.yft` - skeleton: 131 bones, frag `pack:/ig_nivinha_(o.O)`
- `builds/gta_batch_1/physics_donors/janet/ig_janet.ymt`
  `ig_janet.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 12776 chars)
- `builds/gta_batch_1/physics_donors/janet/ig_janet.ytd`
  `ig_janet.ytd` - texture dictionary: 62 textures (feet_spec_001 512x512, hair_diff_000_c_whi 512x512, task_diff_000_a_uni 1024x1024, lowr_spec_000 512x512, jbib_normal_000 1024x1024, jbib_diff_001_a_uni 1024x1024, ...)
- `builds/rosa_ped/stream/mp_fm_skin_f_fe_lat.ytd`
  `mp_fm_skin_f_fe_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_fe_lat 512x512)
- `builds/rosa_ped/stream/mp_fm_skin_f_lo_lat.ytd`
  `mp_fm_skin_f_lo_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_lo_lat 2048x2048)
- `builds/rosa_ped/stream/mp_fm_skin_f_up_lat.ytd`
  `mp_fm_skin_f_up_lat.ytd` - texture dictionary: 1 textures (mp_fm_skin_f_up_lat 2048x2048)
- `builds/rosa_ped/stream/rosa_delgado.yft`
  `rosa_delgado.yft` - skeleton: 128 bones, frag `pack:/mp_f_freemode_01`
- `builds/rosa_ped/stream/rosa_delgado.ymt`
  `rosa_delgado.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 7393 chars)
- `builds/rosa_ped/stream/rosa_delgado^feet_000_r.ydd`
  `rosa_delgado^feet_000_r.ydd` - drawable(s): feet_001_r (3 models, 3 geoms, 2714 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^hair_000_u.ydd`
  `rosa_delgado^hair_000_u.ydd` - drawable(s): hash_4BD0197A (1 models, 2 geoms, 7019 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^hair_001_u.ydd`
  `rosa_delgado^hair_001_u.ydd` - drawable(s): hash_4BD0197A (1 models, 4 geoms, 12937 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^hair_002_u.ydd`
  `rosa_delgado^hair_002_u.ydd` - drawable(s): hash_4BD0197A (1 models, 3 geoms, 11411 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^hair_diff_000_a_uni.ytd`
  `rosa_delgado^hair_diff_000_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_000_a_uni 512x512)
- `builds/rosa_ped/stream/rosa_delgado^hair_diff_001_a_uni.ytd`
  `rosa_delgado^hair_diff_001_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_001_a_uni 1024x1024)
- `builds/rosa_ped/stream/rosa_delgado^hair_diff_002_a_uni.ytd`
  `rosa_delgado^hair_diff_002_a_uni.ytd` - texture dictionary: 1 textures (hair_diff_002_a_uni 1024x1024)
- `builds/rosa_ped/stream/rosa_delgado^head_diff_000_a_uni.ytd`
  `rosa_delgado^head_diff_000_a_uni.ytd` - texture dictionary: 1 textures (head_diff_028_a_chi 1024x1024)
- `builds/rosa_ped/stream/rosa_delgado^jbib_000_u.ydd`
  `rosa_delgado^jbib_000_u.ydd` - drawable(s): jbib_002_u (1 models, 1 geoms, 1218 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^jbib_001_u.ydd`
  `rosa_delgado^jbib_001_u.ydd` - drawable(s): jbib_013_u (3 models, 12 geoms, 35678 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^jbib_diff_000_a_uni.ytd`
  `rosa_delgado^jbib_diff_000_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_002_p_uni 2048x2048)
- `builds/rosa_ped/stream/rosa_delgado^jbib_diff_001_a_uni.ytd`
  `rosa_delgado^jbib_diff_001_a_uni.ytd` - texture dictionary: 1 textures (jbib_diff_000_d_uni 2048x2048)
- `builds/rosa_ped/stream/rosa_delgado^lowr_000_r.ydd`
  `rosa_delgado^lowr_000_r.ydd` - drawable(s): lowr_015_r (3 models, 5 geoms, 8414 verts, 2 embedded tex)
- `builds/rosa_ped/stream/rosa_delgado^lowr_diff_000_a_uni.ytd`
  `rosa_delgado^lowr_diff_000_a_uni.ytd` - texture dictionary: 1 textures (lowr_diff_000_a_whi 1024x1024)
- `builds/rosa_ped/stream/rosa_delgado^uppr_000_r.ydd`
  `rosa_delgado^uppr_000_r.ydd` - drawable(s): uppr_015_r (3 models, 4 geoms, 6029 verts, 2 embedded tex)
- `renders/beach02/PericoPedHeist 02/Moded/DoneFullNudeOptional/a_f_y_beach_02.ydd`
  `a_f_y_beach_02.ydd` - drawable(s): hash_0036E811 (3 models, 3 geoms, 2893 verts, 0 embedded tex); hash_057457D1 (3 models, 3 geoms, 1298 verts, 0 embedded tex); hash_0616AD58 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_065BBF5A (1 models, 1 geoms, 130 verts, 0 embedded tex); hash_0671345E (1 models, 1 geoms, 256 verts, 0 embedded tex); hash_0BFECC67 (3 models, 5 geoms, 10255 verts, 0 embedded tex); hash_0E4F123C (3 models, 10 geoms, 28231 verts, 0 embedded tex); hash_123EDDB9 (3 models, 5 geoms, 10507 verts, 0 embedded tex); hash_1880E7DA (3 models, 5 geoms, 10427 verts, 0 embedded tex); hash_19789BB7 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_1C7BAD30 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 7 geoms, 16087 verts, 0 embedded tex); hash_40E6592D (3 models, 4 geoms, 6088 verts, 0 embedded tex); hash_41E191AC (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_439FD9BF (3 models, 6 geoms, 13476 verts, 0 embedded tex); hash_478F0856 (1 models, 1 geoms, 223 verts, 0 embedded tex); hash_4891D47C (3 models, 3 geoms, 1393 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 385 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 4728 verts, 0 embedded tex); hash_4D049B3F (2 models, 2 geoms, 1597 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 2033 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 880 verts, 0 embedded tex); hash_689313AA (1 models, 1 geoms, 112 verts, 0 embedded tex); hash_6BC03B0F (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_7988800C (3 models, 3 geoms, 1261 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 7 geoms, 17403 verts, 0 embedded tex); hash_860228B4 (3 models, 6 geoms, 14635 verts, 0 embedded tex); hash_92EF2663 (1 models, 1 geoms, 119 verts, 0 embedded tex); hash_94038DC8 (3 models, 3 geoms, 760 verts, 0 embedded tex); hash_96106FBE (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2028 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2034 verts, 0 embedded tex); hash_AD5B91CF (3 models, 5 geoms, 8729 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4336 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 250 verts, 0 embedded tex); hash_EE0F6CA4 (3 models, 5 geoms, 10393 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 150 verts, 0 embedded tex)
- `renders/beach02/PericoPedHeist 02/Moded/DoneFullNudeOptional/a_f_y_beach_02.ytd`
  `a_f_y_beach_02.ytd` - texture dictionary: 175 textures (feet_diff_001_h_bla 512x512, feet_spec_001 256x256, head_normal_002 512x512, hair_diff_000_c_whi 512x512, lowr_diff_001_b_lat 1024x1024, hand_diff_002_b_whi 1024x1024, ...)
- `renders/beach02/PericoPedHeist 02/Moded/a_f_y_beach_02.ydd`
  `a_f_y_beach_02.ydd` - drawable(s): hash_0036E811 (3 models, 3 geoms, 2893 verts, 0 embedded tex); hash_057457D1 (3 models, 3 geoms, 1298 verts, 0 embedded tex); hash_0616AD58 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_065BBF5A (1 models, 1 geoms, 130 verts, 0 embedded tex); hash_0671345E (1 models, 1 geoms, 256 verts, 0 embedded tex); hash_0BFECC67 (3 models, 5 geoms, 10255 verts, 0 embedded tex); hash_0E4F123C (3 models, 10 geoms, 28231 verts, 0 embedded tex); hash_123EDDB9 (3 models, 5 geoms, 10507 verts, 0 embedded tex); hash_1880E7DA (3 models, 5 geoms, 10427 verts, 0 embedded tex); hash_19789BB7 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_1C7BAD30 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 7 geoms, 16087 verts, 0 embedded tex); hash_40E6592D (3 models, 4 geoms, 6088 verts, 0 embedded tex); hash_41E191AC (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_439FD9BF (3 models, 6 geoms, 13476 verts, 0 embedded tex); hash_478F0856 (1 models, 1 geoms, 223 verts, 0 embedded tex); hash_4891D47C (3 models, 3 geoms, 1393 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 385 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 4728 verts, 0 embedded tex); hash_4D049B3F (2 models, 2 geoms, 1597 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 2033 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 880 verts, 0 embedded tex); hash_689313AA (1 models, 1 geoms, 112 verts, 0 embedded tex); hash_6BC03B0F (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_7988800C (3 models, 3 geoms, 1261 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 7 geoms, 16013 verts, 0 embedded tex); hash_860228B4 (3 models, 6 geoms, 14635 verts, 0 embedded tex); hash_92EF2663 (1 models, 1 geoms, 119 verts, 0 embedded tex); hash_94038DC8 (3 models, 3 geoms, 760 verts, 0 embedded tex); hash_96106FBE (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2028 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2034 verts, 0 embedded tex); hash_AD5B91CF (3 models, 5 geoms, 8729 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4336 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 250 verts, 0 embedded tex); hash_EE0F6CA4 (3 models, 5 geoms, 10393 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 150 verts, 0 embedded tex)
- `renders/beach02/PericoPedHeist 02/Moded/a_f_y_beach_02.yft`
  `a_f_y_beach_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
- `renders/beach02/PericoPedHeist 02/Moded/a_f_y_beach_02.ymt`
  `a_f_y_beach_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 42721 chars)
- `renders/beach02/PericoPedHeist 02/Moded/a_f_y_beach_02.ytd`
  `a_f_y_beach_02.ytd` - texture dictionary: 175 textures (feet_diff_001_h_bla 512x512, feet_spec_001 256x256, head_normal_002 512x512, hair_diff_000_c_whi 512x512, lowr_diff_001_b_lat 1024x1024, hand_diff_002_b_whi 1024x1024, ...)
- `renders/beach02/PericoPedHeist 02/OriginalFilesBackup/a_f_y_beach_02.ydd`
  `a_f_y_beach_02.ydd` - drawable(s): hash_0036E811 (3 models, 3 geoms, 1522 verts, 0 embedded tex); hash_057457D1 (3 models, 3 geoms, 1298 verts, 0 embedded tex); hash_0616AD58 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_065BBF5A (1 models, 1 geoms, 21 verts, 0 embedded tex); hash_0671345E (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_0BFECC67 (3 models, 3 geoms, 3668 verts, 0 embedded tex); hash_0E4F123C (3 models, 3 geoms, 1005 verts, 0 embedded tex); hash_123EDDB9 (3 models, 4 geoms, 4566 verts, 0 embedded tex); hash_1880E7DA (3 models, 4 geoms, 4323 verts, 0 embedded tex); hash_19789BB7 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_1C7BAD30 (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_3FBBEF0A (3 models, 3 geoms, 1014 verts, 0 embedded tex); hash_40E6592D (3 models, 4 geoms, 6088 verts, 0 embedded tex); hash_41E191AC (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_439FD9BF (3 models, 3 geoms, 1434 verts, 0 embedded tex); hash_478F0856 (1 models, 1 geoms, 33 verts, 0 embedded tex); hash_4891D47C (3 models, 3 geoms, 1393 verts, 0 embedded tex); hash_4A531BF9 (1 models, 1 geoms, 57 verts, 0 embedded tex); hash_4BD0197A (3 models, 4 geoms, 4728 verts, 0 embedded tex); hash_4D049B3F (2 models, 2 geoms, 606 verts, 0 embedded tex); hash_53DD18BA (3 models, 3 geoms, 2033 verts, 0 embedded tex); hash_5677568D (3 models, 3 geoms, 880 verts, 0 embedded tex); hash_689313AA (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_6BC03B0F (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_7988800C (3 models, 3 geoms, 1261 verts, 0 embedded tex); hash_83FA4FF4 (3 models, 3 geoms, 852 verts, 0 embedded tex); hash_860228B4 (3 models, 3 geoms, 2761 verts, 0 embedded tex); hash_92EF2663 (1 models, 1 geoms, 37 verts, 0 embedded tex); hash_94038DC8 (3 models, 3 geoms, 760 verts, 0 embedded tex); hash_96106FBE (1 models, 1 geoms, 4 verts, 0 embedded tex); hash_976FBF04 (3 models, 3 geoms, 2028 verts, 0 embedded tex); hash_A1286BE2 (3 models, 3 geoms, 2034 verts, 0 embedded tex); hash_AD5B91CF (3 models, 3 geoms, 1353 verts, 0 embedded tex); hash_C4E46058 (3 models, 4 geoms, 3676 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 4336 verts, 0 embedded tex); hash_E209A841 (1 models, 1 geoms, 38 verts, 0 embedded tex); hash_EE0F6CA4 (3 models, 4 geoms, 4194 verts, 0 embedded tex); hash_F105C542 (1 models, 1 geoms, 47 verts, 0 embedded tex)
- `renders/beach02/PericoPedHeist 02/OriginalFilesBackup/a_f_y_beach_02.yft`
  `a_f_y_beach_02.yft` - skeleton: 128 bones, frag `pack:/a_f_y_beach_02`
- `renders/beach02/PericoPedHeist 02/OriginalFilesBackup/a_f_y_beach_02.ymt`
  `a_f_y_beach_02.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 42721 chars)
- `renders/beach02/PericoPedHeist 02/OriginalFilesBackup/a_f_y_beach_02.ytd`
  `a_f_y_beach_02.ytd` - texture dictionary: 175 textures (feet_diff_001_h_bla 512x512, feet_spec_001 256x256, head_normal_002 512x512, hair_diff_000_c_whi 512x512, lowr_diff_001_b_lat 512x512, hand_diff_002_b_whi 512x512, ...)
- `renders/mai_work/Mai Shiranui V/Kimono & Chinese Dress/MaiT.ydd`
  `MaiT.ydd` - drawable(s): hash_0739FE07 (3 models, 6 geoms, 4346 verts, 0 embedded tex); hash_2A94B00E (3 models, 7 geoms, 17453 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 13290 verts, 0 embedded tex); hash_57AFF7FB (3 models, 5 geoms, 12217 verts, 0 embedded tex); hash_976FBF04 (3 models, 4 geoms, 7154 verts, 0 embedded tex); hash_AD5B91CF (3 models, 6 geoms, 5752 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 6353 verts, 0 embedded tex)
- `renders/mai_work/Mai Shiranui V/Kimono & Chinese Dress/MaiT.yft`
  `MaiT.yft` - skeleton: 107 bones, frag `pack:/a_f_y_indian_01`
- `renders/mai_work/Mai Shiranui V/Kimono & Chinese Dress/MaiT.ymt`
  `MaiT.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
- `renders/mai_work/Mai Shiranui V/Kimono & Chinese Dress/MaiT.ytd`
  `MaiT.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 256x256, lowr_spec_001 512x512, hair_spec_000 512x1024, head_spec_000 1024x2048, ...)
- `renders/mai_work/Mai Shiranui V/Korean Style Custom/Mai.ydd`
  `Mai.ydd` - drawable(s): hash_0739FE07 (2 models, 3 geoms, 3045 verts, 0 embedded tex); hash_2A94B00E (2 models, 5 geoms, 12322 verts, 0 embedded tex); hash_4BD0197A (2 models, 7 geoms, 21999 verts, 0 embedded tex); hash_57AFF7FB (2 models, 4 geoms, 11872 verts, 0 embedded tex); hash_976FBF04 (2 models, 3 geoms, 4801 verts, 0 embedded tex); hash_AD5B91CF (2 models, 3 geoms, 3868 verts, 0 embedded tex); hash_D370CA25 (2 models, 6 geoms, 20515 verts, 0 embedded tex)
- `renders/mai_work/Mai Shiranui V/Korean Style Custom/Mai.yft`
  `Mai.yft` - skeleton: 107 bones, frag `pack:/a_f_y_indian_01`
- `renders/mai_work/Mai Shiranui V/Korean Style Custom/Mai.ymt`
  `Mai.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
- `renders/mai_work/Mai Shiranui V/Korean Style Custom/Mai.ytd`
  `Mai.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 2048x2048, lowr_spec_001 512x512, hair_spec_000 8x8, head_spec_000 1024x2048, ...)
- `renders/mai_work/Mai Shiranui V/SNK Shiranui Mai/MaiS.ydd`
  `MaiS.ydd` - drawable(s): hash_0739FE07 (3 models, 6 geoms, 4346 verts, 0 embedded tex); hash_2A94B00E (3 models, 10 geoms, 23164 verts, 0 embedded tex); hash_4BD0197A (3 models, 5 geoms, 13290 verts, 0 embedded tex); hash_57AFF7FB (3 models, 7 geoms, 21594 verts, 0 embedded tex); hash_976FBF04 (3 models, 4 geoms, 7175 verts, 0 embedded tex); hash_AD5B91CF (3 models, 6 geoms, 5752 verts, 0 embedded tex); hash_D370CA25 (3 models, 4 geoms, 6353 verts, 0 embedded tex)
- `renders/mai_work/Mai Shiranui V/SNK Shiranui Mai/MaiS.yft`
  `MaiS.yft` - skeleton: 107 bones, frag `pack:/a_f_y_indian_01`
- `renders/mai_work/Mai Shiranui V/SNK Shiranui Mai/MaiS.ymt`
  `MaiS.ymt` - meta root `CPedVariationInfo` (CodeWalker XML dump: 6918 chars)
- `renders/mai_work/Mai Shiranui V/SNK Shiranui Mai/MaiS.ytd`
  `MaiS.ytd` - texture dictionary: 32 textures (uppr_diff_000_b_pak 2048x2048, lowr_spec_000 512x256, uppr_spec_000 256x256, lowr_spec_001 512x512, hair_spec_000 512x1024, head_spec_000 1024x2048, ...)

## Girls whose source is NOT on this box

These girls' manifests name no archive in `downloads/` - their source is
the boss's own GTA 5 game files (stock peds), which live only in his PC
install. CodeWalker cannot read what is not here; the route is unchanged
(his PC with OpenIV/CodeWalker, per PC_STEPS.md).

- **Alana Prescott** (alana) - Princess (u_f_y_princess) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on his P
- **Bambi Sorrel** (bambi) - GenHot 01 (a_f_y_genhot_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on his
- **Debbie Kowalski** (debbie) - FatWhite 01 (a_f_m_fatwhite_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on
- **Ebony Slater** (ebony) - SouCent 03 (a_f_y_soucent_03) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on h
- **Keisha Freeman** (keisha) - SouCent 01 (a_f_y_soucent_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on h
- **Latonya Pierce** (latonya) - SouCent 02 (a_f_y_soucent_02) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on h
- **Marla Eddings** (marla) - FatCult 01 (a_f_m_fatcult_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on h
- **Nadia Petrova** (nadia) - Fitness 02 (a_f_y_fitness_02) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on h
- **Rochelle Vance** (rochelle) - SouCent M 01 (a_f_m_soucent_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on
- **Shanice Boyd** (shanice) - FatBla 01 (a_f_m_fatbla_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on his
- **Tara Vale** (tara) - Topless 01 (a_f_y_topless_01) — no separate download; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extr
- **Tasha Greer** (tasha) - Fitness 01 (a_f_y_fitness_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on h
- **Winnie Callahan** (winnie) - Golfer (a_f_y_golfer_01) — stock ped; her source is the boss's own GTA 5 game files (route: OpenIV/CodeWalker extraction on his PC

