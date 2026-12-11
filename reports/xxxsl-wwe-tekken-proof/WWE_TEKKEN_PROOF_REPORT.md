# WWE 2K + Tekken proof — 2026-12-11

## Held in repo, verified from origin/main, rendered by eye

### Tekken 7 parts shelf — 99 files, 34 mesh parts
31 HAIR, 2 FACE_HAIR, 1 FULL_HEAD (skull mask), 63 GLBs + 33 WebP textures,
30,684,706 B. Conversion: umodel PSK/TGA from game paks → Blender → GLB.
Catalogue: `in-game-assets/sources/tekken7/CATALOG.json`.

Hair proof renders (this lane, Blender from repo GLBs):
- Xiaoyu twin-tails `pictures/tekken7-xia-har-1p.png`
- Lili long hair `pictures/tekken7-lil-har-1p.png`
- Asuka `pictures/tekken7-asa-har-1p.png`
- Nina `pictures/tekken7-nin-har-1p.png`
- Eliza `pictures/tekken7-elz-har-1p.png`
- Kazumi `pictures/tekken7-kzm-har-1p.png`
Full 31-hair list in registry.json. Hair renders pink-tinted: source
material tint slot, recolorable in game (HSV per part, Tekken style).

### WWE 2K women — 10 default-attire GLBs, 90,831,176 B
Alexa Bliss 2019, Bianca Belair 2019 (x2), Chyna, Kelly Kelly (x2),
Lita, Stephanie McMahon (x2), Torrie Wilson.
Proof renders: `pictures/wwe2k-alexa_bliss_2019-default_attire.png`
(blonde pigtails, jacket, skirt, boots — clean), Bianca Belair attire.

### WWE 2K CAK catalogue — structure held
bakedfile02 catalogue 197 entries, 53 CAS entries incl. 50 CAS/jtables
part tables (ARM_ACCESSORY…ELBOW_PADS…FACE_PAINT…WRIST), 4 Orion
registry tables, CAS_Screens.jsfb; bakedfile50 89 audio refs.
Payloads not decoded; no meshes in bf02/bf50. Full extraction on
Oracle VM /data/2k/extracted/; source mhvnsnt/WWE-2k-repo, mirror Bannon.

## Modding community routes (free)
- CakeTools/CakeView (PWMods): opens bakedfile .cak, MDL extract,
  io_wwe_mdl Blender script. Free posts on Patreon PWMods; releases
  in PWMods Discord. Smacktalks CakeTools alpha thread.
- TekkenMods: free hairstyle mods with pictures — Lili Hair and
  Accessories #1/#2, Messy Bun All Girls, Alt hairs Kunimitsu/Xiaoyu,
  Anna/Nina/Zafina, Scarlet Set (already pulled). UE pak containers,
  decode before fitting.
- Browser jobs for parent (saved logins): TekkenMods hair downloads,
  Smacktalks/2kmodz WWE pieces, PWMods Discord CakeView.

## Next
1. Browser pulls: TekkenMods top hair sets, WWE CAS hair/face paint.
2. Fit 31 Tekken hairs per body (Eirie pilot), HSV recolor wiring.
3. CakeView on Oracle extraction → CAS part payloads decoded.
