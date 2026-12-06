# San Antonio Stars — Full Kit Set (Dec 6, 2026)

Team: **San Antonio Stars**, San Antonio, Texas. Formerly Resident Evil Squad.
Captain Jill Valentine; Ada Wong, Claire Redfield, Ashley Graham, Sheva Alomar (in flight).
5/18, 13 spots open — thinnest team. Roster in repo still says "Resident Evil Squad".

## LOCKED colourway (Marquis, Dec 6, 2026)
- **S.T.A.R.S. in fancy curvy script cursive letters** (yellow script)
- **White MAIN, bright star-emoji yellow SECONDARY, teal seafoam blue-green TERTIARY**
- Small accent stars **multicoloured, different colour per star** — pink, blue, purple, red, green, etc.
- **Hot pastel neon pink accents around the edges**
- This supersedes the old PROPOSED black #0D0D0D / hazard-yellow #F2C200 / white.
  The old black/yellow logos still exist as earlier versions in
  `~/workspace/xxxsl/logos-generated/san-antonio-stars/` — do not use them as the jersey.

## LOCKED full jersey (Marquis: "Perfect jersey for them as a full jersey")
File: `san-antonio-stars-full-jersey.webp`
(copy of `~/workspace/xxxsl/logos-generated/san-antonio-stars/san-antonio-stars-jersey-pink-accents.webp`)

**Two flaws in that generated jersey image — fix in clean / 3D versions, do not copy:**
1. It carries a small **WNBA logo** on the chest. That is a real league mark — remove it.
   The real San Antonio Stars were also a WNBA team (2003–2017, now Las Vegas Aces) —
   the name itself is a real former WNBA name. Marquis picked it for XXXSL anyway; flag it,
   do not hide it, and do not copy any WNBA mark.
2. It says **"EST. 1997 • SAN ANTONIO, TX"** at the hem. 1997 was invented by the generator,
   not given by Marquis. Remove it, or replace with a date Marquis gives.

## 1. Variants — NEW images, fresh in this colourway (not recolors of old logos)
All 4 generated text-only, Dec 6, 2026. Visually checked: S.T.A.R.S. script reads
correctly, no WNBA mark, no invented dates.

| # | Variant | File | Alpha |
|---|---|---|---|
| a | **Crop top** — sleeveless crop + white shorts, S.T.A.R.S. script, SAN ANTONIO under it | `media-generation-san-antonio-stars-crop-top-0-381e87ca-687f-467a-9543-db1b8bd143f2.webp` | `…-crop-top-…-alpha.png`, 828×1272, 76.1% opaque |
| b | **Football cut** — jersey over shoulder pads, white pants, white helmet, teal facemask, yellow star | `media-generation-san-antonio-stars-football-cut-0-a365dad1-48a5-4496-8f00-915a47c49493.webp` | `…-football-cut-…-alpha.png`, 1788×1246, 57.3% opaque (wide layout, helmet + pants beside jersey) |
| c | **Basketball** — sleeveless jersey + shorts, stars down the sides and hem | `media-generation-san-antonio-stars-basketball-0-97c2637b-cd81-4a81-a4c0-c19d3adcd5b9.webp` | `…-basketball-…-alpha.png`, 719×1280, 69.1% opaque |
| d | **Bikini-base / sports-bra** — white sports-bra base + boy shorts, per XXXSL attire system (base body → bikini → kit) | `media-generation-san-antonio-stars-bikini-base-0-f1b4a49c-ea67-4e0f-9d90-f17b5377471f.webp` | `…-bikini-base-…-alpha.png`, 792×1265, 76.5% opaque |

**5th variant — NOT made (4-image limit in this round): (e) Warm-up / jacket.**
Next: white zip jacket, teal + hot-pink trim, multicolour stars down the sleeves,
S.T.A.R.S. script on the back, matching warm-up pants.

## 2. Accessories — HAVE vs NEED TO MAKE (same colourway)
" HAVE" = a real, free/open source file exists and can be retextured to this colourway.
"NEED" = no ready file found; make from that source's base, or build on the Godot/Blender
cloth base in §3. Nothing here is a proprietary Steam / commercial-game asset.
No files were downloaded in this job — links are the source to pull from.

| Accessory | Status | Source / how to make it |
|---|---|---|
| Helmet + visor | **HAVE base** | Sketchfab CC BY — Football Helmet by Saidrax, 34.9k tris, game-ready: https://sketchfab.com/3d-models/football-helmet-511c9263ce4f406cb3c144d3a12cb51f — retexture white shell, teal facemask, yellow star decal. Also CC BY American Football Helmet by Ergin ERYILDIR: https://sketchfab.com/3d-models/american-football-helmet-aa779ac1b7d8459496d92e116b460ab6 ; vinish.dev CC BY 4.0 GLB football helmet: https://vinish.dev/free-3d-models/helmets — Visor = clear visor mesh, add as a transparent plane on the helmet, no separate source needed. |
| Shoulder pads | **HAVE base** | Sketchfab — Football Shoulder Pads by Daniel Louis, based on Riddell Phenom SK: https://sketchfab.com/3d-models/87ca132a18284690aeed65bc28e57016 (download status not re-verified — check the page before use). Low-poly fallback, CC0-style: 3DAssets.dev American Football Stadium Kit, shoulder-pad assembly + cleats + helmet + wrist playbook, free GLB: https://3dassets.dev/assets?style=low-poly&page=111 |
| Gloves | **NEED TO MAKE** | No free football-glove model found in this pass. Make from a CC0 hand/glove base (Quaternius Universal Base Characters hands, CC0) + white/teal/pink texture, or from the Kenney Character Assets gloves (CC0, see §3). |
| Elbow / knee pads | **NEED TO MAKE** | No ready free pad set found. Same route as gloves: simple padded shells on the 22-bone rig, retextured white/teal/pink. Do not lift from a commercial game. |
| Cleats / boots | **HAVE base** | 3DAssets.dev Football Stadium Kit — pair of football cleats, low-poly GLB, free: https://3dassets.dev/assets?style=low-poly&page=111 — retexture white/teal/pink. Also Mint Soccer Cleats (CC0, static) from earlier attire research — check fit before use. |
| Socks | **NEED TO MAKE** | Socks were never specced in the repo (see §3). Make as a texture + short tube mesh on the leg, white with teal/pink star band. No source file to download. |
| Wristbands | **NEED TO MAKE** | No ready model found. Simple band mesh on the wrist bone, white/teal/pink with a star. Trivial mesh, real geometry, not a texture fake. |
| Belt / harness | **NEED TO MAKE** | No ready model found. Simple belt mesh, white with yellow buckle star. |
| Hair ties / headband | **HAVE base** | Headband: use the hair/head slot system in CLOTHING_AND_HAIR_LAYERS.md (GTA slots: hair 2, hat/helmet prop). No separate download needed — a band mesh on the head, teal with a yellow star. Hair ties: same, small torus on the ponytail bone. |
| Sports bra (bikini-base top) | **HAVE base** | Sketchfab CC BY — Sport Bra by Virtual Pandora, made in CLO3D, 10.4k tris: https://sketchfab.com/3d-models/sport-bra-473d0ab58a594ff7aa7729ae1b816fcb — retexture to this colourway. Also Female Gym Outfit (sports bra + leggings) by kane_sk06, CC BY: https://sketchfab.com/3d-models/female-gym-outfit-sports-bra-and-leggins-34c0179c3be84bbdaa339b73145384c8 |
| Numbers / name decals | **NEED TO MAKE** | 0 produced in the repo (jerseys still carry placeholder "LEONARD 2"). Make as decals on the jersey texture: name + number in yellow script / white, teal outline, per the kit spec. |

## 3. 3D asset version with REAL cloth physics — spec, not a hand-tooled fake

### What already exists in mhvnsnt/XXXSL (from earlier audits; repo is paperwork, files on builder disk)
- **Attire system (ATTIRE_SYSTEM.md, Dec 4):** three separate on/off systems — 1) ATTIRE
  (uniform / bikini / nude), 2) ACCESSORIES (jewellery, wristbands, belts, glasses, hair),
  3) SPORTS GEAR (helmet, pads, gloves, boots, guards). Full outfit = saved combination.
  Football LFL stack: base body → bikini → pads + clear-visor helmet → printed kit.
  Basketball BBA: base body → bikini base → sports-bra / boy-shorts kit, no pads/helmet.
- **GTA slots (CLOTHING_AND_HAIR_LAYERS.md):** 0 head, 1 mask, 2 hair, 3 arms/torso,
  4 legs, 5 hands/gloves, 6 feet, 7 necklace, 8 undershirt, 9 armour/vest/pads,
  10 decals, 11 top/jacket. Props: hat/helmet, glasses, earrings, watch.
- **Wardrobe (WARDROBE_PROGRAM.md, Dec 4):** only Batch 1 produced (Alphas + HellHounds
  basketball home + bikini bases). Kit folders hold only KIT_README.md files — no texture /
  stream files. Basketball jersey home 12/12 texture-only (claimed, not file-seen);
  football-cut jersey + pants 0/72, helmet 0, shoulder pads 0, gloves 0, boots 0,
  socks 0 (not even specced), numbers/name decals 0. **San Antonio Stars has no kit
  in the repo at all yet — this kit set is the first.**
- **Godot game:** `builds/siren_league_game/` — 15 exported girls (~1.7 GB GLBs on disk),
  11/15 with the full 22-bone standard. Godot/Jolt active-ragdoll demo works on demo
  puppets only. Physics audit Dec 4: **35%**. CMU mocap 2,514 clips in, ZERO converted.
- **Physics-playground (Blender):** Wiggle 2, Bone Physics, Ragdoll Kitten, etc. on disk.
  **Wiggle 2 `bake()` has a Blender 4.0 fault — fix it before baking cloth/hair motion.**
  Repo order: prove on ONE girl first, then Match 1 cast, then per-girl physics team by team.
  Do NOT put all ~200 girls in at once.

### Real cloth — the tools to use (industry-standard, already made)
1. **Godot SoftBody3D + Jolt (built-in, free).** Godot docs: soft bodies simulate cloth;
   support is more robust in Jolt than GodotPhysics3D; Godot 4.6+ uses Jolt by default.
   A SoftBody3D node takes the garment mesh directly, no child collision shape.
   Pin the top edge to the body with BoneAttachment3D (e.g. neck / shoulder bones),
   set Simulation Precision above 5, raise Physics Ticks per Second for smoothness.
   Use for: crop-top hem, jersey skirt / loose hem, warm-up jacket, shorts waistband.
   Source: https://docs.godotengine.org/en/stable/tutorials/physics/soft_body.html
2. **Jolt Physics (MIT, built into Godot 4.4+, default 4.6).** Edge constraints,
   bending, volume preservation, rigid/soft collisions, skeletal mapping.
   Source: https://github.com/jrouwe/JoltPhysics (via Godot docs above).
3. **Blender cloth simulation (built-in, free).** For baking the garment once, before
   export: pin the shoulder / waistband vertices, run the cloth sim on the run cycle,
   bake to shape keys / keyframes, export as GLB. This is how the jersey, crop top
   and jacket get real drape without a live sim on every girl.
4. **Wiggle Bones / Jiggle Physics (Blender Extensions, GPL, free).** Wiggle 2 successor,
   for secondary motion on hair, loose sleeves, crop-top hem bones — NOT a substitute
   for cloth, a complement. Fix the `bake()` fault first (see above).
   Sources: https://extensions.blender.org/add-ons/wiggle-bones/ and
   https://extensions.blender.org/add-ons/jiggle-physics/
5. **Bone Physics (GPL, free).** Gravity Collider Bone Physics, for collider bones on
   pads / hair: https://github.com/MiniEval/Bone-Physics (via SWTOR-Slicers wiki).

### Garment bases to build on (CC0, already in the league's source library)
- **Quaternius Modular Character Outfits (CC0).** 12 outfits, 62 parts, Godot 4.3+ project
  included, FBX + glTF, humanoid rig, retargetable. Best free CC0 base for a modular
  top / shorts / jacket — retexture to the Stars colourway, do not use the fantasy
  textures as-is. https://quaternius.itch.io/modular-character-outfits-fantasy
  (also https://quaternius.com/packs/universalbasecharacters.html)
- **Quaternius Universal Base Characters (CC0).** 6 bases, 20 hairstyles, FBX + glTF.
- **Kenney Character Assets (CC0).** 4 models, 75 skins, 40 accessories, 17 animations,
  Blender source included. Accessories / gloves / boots bases.
  https://kenney.itch.io/kenney-character-assets
- **KayKit (CC0, itch.io, $0).** Character packs, single-atlas, Godot-friendly.
- **Sketchfab CC BY** sport bra (above) and football helmet (above) — credit the author
  in the game credits, as CC BY requires.
- **DAZ Genesis 9 — NOT free for game use.** $0 starter, but game use needs a
  $50 Interactive Licence per product. Do not use DAZ pieces in the Godot build
  without that licence.

### Godot-ready asset spec for this kit (what to build, in order)
1. **Texture set first (2D, from the images in this folder):** white base, yellow
   S.T.A.R.S. script, teal trim, hot-pink edge, multicolour star decals — one 2048²
   albedo per garment, plus a star-decal sheet (one star per colour, placed per girl).
   The 4 variant images + the locked jersey are the texture reference, not the texture.
2. **Jersey / crop top / basketball top:** one subdivided mesh per top, fitted to the
   22-bone rig (4 body types: Slim, Athletic-Buff, Curvy-Thick, Heavy-Fat).
   SoftBody3D in Godot, pinned at shoulders + waistband; Blender cloth bake for the
   export version. Prove on ONE girl first (Jill Valentine, captain, Athletic-Buff).
3. **Shorts / pants:** same mesh, same rig, SoftBody3D pinned at waistband only.
   Football pants: add the pad shells underneath as rigid meshes (see accessories).
4. **Bikini-base / sports bra:** the Sport Bra CC BY mesh above, retextured, fitted
   to the same rig — this is layer 2 in the attire stack, under every kit.
5. **Helmet / pads / gloves / cleats:** rigid meshes (no cloth), parented to head /
   shoulder / hand / foot bones. Helmet from the Saidrax CC BY base, retextured.
6. **Warm-up jacket (next image):** SoftBody3D, pinned at shoulders, sleeves as
   bone-driven tubes — the loosest garment, so the best cloth demo.
7. **Do NOT do:** do not paint cloth folds onto a flat texture and call it cloth;
   do not hand-model a "cloth-like" mesh with no sim; do not lift a commercial
   game's jersey mesh. If a piece cannot be made from the sources above, it stays
   in the NEED list in §2 until a source is found.

### What is NOT yet built (honest)
- No .glb / .tscn for this kit exists yet — the images in this folder are 2D design
  references, not 3D assets. The next step is a Blender/Godot build pass on Jill
  Valentine (one girl, one kit), using the spec above.
- No cloth sim has been run on any Stars garment yet. The 35% physics figure is
  league-wide, not this kit.
- The repo docs (ATTIRE_SYSTEM.md etc.) could not be re-read live in this run —
  the raw-GitHub fetch returned 404 on the `main` branch; the inventory above is
  from the earlier verified audits in the parent chat. Re-check the file paths
  before writing this kit into the repo.

## Files in this folder
- `san-antonio-stars-full-jersey.webp` — LOCKED full jersey (copy)
- `media-generation-san-antonio-stars-crop-top-…webp` + `-alpha.png`
- `media-generation-san-antonio-stars-football-cut-…webp` + `-alpha.png`
- `media-generation-san-antonio-stars-basketball-…webp` + `-alpha.png`
- `media-generation-san-antonio-stars-bikini-base-…webp` + `-alpha.png`
- `kit-set.md` — this file

Nothing written to GitHub. Next: (e) warm-up / jacket image, then the Jill Valentine
Godot/Blender build pass (one girl, one kit, real cloth), then numbers/name decals.
