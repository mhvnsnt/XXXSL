# Batch C physics-playground fixes, 2026-12-15

14 entries, full-body front Godot 4.5.1 in-engine captures (720x1080) in
individuals/, eye-checked front (yaw 0/180 pair per model, front kept),
no black censor blocks, no hand-tooled clothes. Contact sheet:
batchC-sheet.jpg.

Sources: mhvnsnt/physics-playground-pwa served GLBs (examples/<dir>/),
re-fetched from the Pages deploy after the originals were swept off disk;
every file SHA-256 verified against physics-playground/shoot-manifest.json.
Capture build only: meshopt decode + dequantize (gltf-transform),
WebP->PNG/JPG max 640-1024, morph targets + animations stripped,
blown emissive (strength>1 / white emissive, no emissive texture) zeroed,
exotic material extensions stripped, duplicate skins deduped by
joints+inverse-bind hash, geometry simplified (weld+simplify 0.3) for
Melanie/Kasumi/Vielra/Da'ree capture builds only. Source files untouched.
Framing from posed bone bounds (median-centred), not bind AABB.

## Per model
- Kiriko (kiriko.png): front, teal hair/face restored. BASE BODY DEFAULT:
  source has body+hair+brows+lashes only, no outfit meshes, source
  nothing to restore.
- Kiriko full (kiriko-full.png): byte-identical duplicate of Kiriko.glb
  in the repo (same SHA-256 69cbf08e...), shown under both labels.
  Distinct full-textured build is not in the repo/deploy (record
  correction in content/models.json). BASE BODY DEFAULT, source nothing.
- Qhala complete (qhala-complete.png): front restored (old capture was
  rotated 180 to her back). Purple/black body texture, neon trim, claws.
  BASE BODY DEFAULT: body/head/claws/tongue only, no outfit/hair meshes.
- Daldri (daldri.png): front (was back/black face). Face material was
  wired to the near-black makeup mask texture; rewired to her own body
  skin texture. Purple skin is her source texture, white hair, Seamstress
  shirt/skirt/stockings/shoes, tail.
- Astra (astra.png): white fixed as far as source allows. Source is
  genuinely untextured: 0 images, vertex colours all white, materials
  carried white emissive at strength 25 blowing her flat white. Emissive
  removed; now shaded clay with hood/face/shirt/pants/vest/equipment
  readable. No textures exist in source to restore.
- Rahkasa (rahkasa.png): front, grey multi-arm body texture, white hair
  (hair material has no base colour/texture in source). BASE BODY
  DEFAULT: hair+body only, no outfit.
- Conduit (conduit.png): front, own armour kit/harness/hair/face
  textures readable.
- Melanie Hazelton (melanie-hazelton.png): white rectangle gone
  (Cube/Plane helper meshes hidden), one coherent own outfit kept
  (jacket + BB tee + shorts + sneakers + leg warmers + glasses);
  duplicate wardrobe variants (bikini, jeans, second tee, docs, rolled
  jacket) hidden. DEFECT REMAINING: hair still bald in Godot - her
  braids/bangs/ponytail/afro are separate hair rigs whose skinning
  collapses in Godot (afro lands at feet, ponytail as a huge cylinder);
  tried alpha-mode, UV channel and unskinning fixes, none restored it.
  Hair geometry/textures exist in source; needs hair-rig bake/retarget.
- Kasumi (kasumi.png): FAILED blank fixed. Root causes: all wardrobe
  layers visible at once + camera inside geometry. Kept one own outfit
  (Costume Classic 1 + Hair 1), hid Bunny/Dress/Lingerie/School/
  Swimsuit/Classic 2/katana pieces and the Classic_Stocking sash mesh
  whose skinning collapses into a huge white shape in Godot. Front,
  blue classic top, sash behind, boots; front hair reads lavender-blue.
- Chun-li Summer (chun-li-summer.png): front, Cay summer suit + stockings
  + hair buns/face; duplicate S4 suit set hidden.
- Vielra (vielra.png): front, maid set1 outfit, blue hair, elf face.
  One shoe only in capture (source shoes mesh renders one side).
- Mae Okyra (mae-okyra.png): front, horns/white hair/face, jacket/undie/
  boots; cs_cube/IK helper meshes hidden. No black block.
- Da'ree (da-ree.png): front, WaterCaste suit/leggings/gloves, grey
  braid hair, spotted legs; Goddess dress/swimsuit duplicates, COL_
  collision meshes and display plinth (Cylinder) hidden.
- Reptilian/Alien woman (reptilian-alien-woman.png): front, lizard-skin
  texture. BASE BODY DEFAULT: body+eyes only, no outfit/hair in source.

## Count
14/14 captured front full-body, eye-checked. 13 readable with own
hair/outfit/textures or labelled base-body-default; Melanie hair defect
and Astra untextured-source limit stated above. No repo landing.
