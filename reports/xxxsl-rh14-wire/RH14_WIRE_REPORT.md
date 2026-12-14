# RH14 wire report (2026-12-14)
Five RenderHub free claims built via proven G8/G9 chains (Blender 5.3.1 + Diffeomorphic, morphs baked from pack .dsf deltas, Principled maker textures, Khronos GLB). No repo push; staged in ~/workspace/xxxsl-rh14-wire/, GLBs also copied to local game tree models/rh14_*.glb (not repo).

- Emma G8.1: out/emma.glb 8.1MB D0 tattooed skin, blue eyes; hair out/emma_hair.glb (640k verts, blond) + emma_with_hair.glb. Captures emma-front/threequarter/face inspected: textured, distinct, bald D0.
- Harley G8F: out/harley.glb 7.1MB D0, captures inspected textured distinct bald.
- Delphine G9: out/delphine_g9.glb 7.4MB D0 freckled skin; eyes dark (eye UV/material pass owed, named). Captures inspected.
- Zero Gravity Alien G9: out/alien_g9.glb 6.8MB D0 alien fem, black eyes, long limbs; hair alien_hair.glb + with_hair. Captures inspected.
- SCH hair: DAZ strand-based hair (dForce SBH), proprietary studio/node/strand_hair binary blob, zero polygon geometry in all 6 style .duf; Diffeomorphic imports empty mesh. No standard converter exists; pilot fit requires DAZ Studio strand export. Registered: 6 styles (asym, frizz, long, long weavy + G8 variants), shader presets, alpha/direction/normal textures, preview thumbs in captures/*.duf.png. sch_pilot_g8.glb is bare G8 pilot only, NOT hair-fitted — do not present as fitted.

Registry: registry_entries.json (5 entries, hashes, pictures). Build script build_rh14.py, shooter shoot_rh14.gd, proof project proof/.
Next: parent lands GLBs chunked + registry merge; Delphine eye fix; hair decimation for Emma/Alien hair (640k/284k verts heavy for game); SCH strand export route or hair-card recreation from alpha textures.
