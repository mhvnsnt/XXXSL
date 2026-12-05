# HellHounds — HOME kit (Batch 1)

Team colors: black `#101010` body · hellfire red `#E8381C` trim · bone `#EDE6D6` numbers/lettering.
Design language (locked by the boss, 2026-12-03): match the skeleton-dog logo — **spikes and bones, Legion of Doom / Demolition-style spiked pads and leather, mixed with BDSM leather and spikes.** Primary logo: the skeleton dog with horns breathing fire (black/white + fire orange/yellow/red).

## Files

### Basketball jersey (sports layer)
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_006_u.ydd`
  The jersey **mesh** (copy of the owned Basketball Jersey Pack 1.1 female mesh; missing `^` in the source filename restored on this copy).
- `stream/mp_f_freemode_01_mp_f_lowrider_02/mp_f_freemode_01_mp_f_lowrider_02^jbib_diff_006_b_uni.ytd`
  The **HOME jersey texture, slot `b`**: matte black body, bone numbers/lettering, hellfire-red trim stripe. Recolored from the pack's white master (variant `i`).
- Installs: `mp_f_freemode_01_mp_f_lowrider_02` clothing folder, jbib 006 top, texture slot b (slot `a` is the Atlanta Alphas' — both kits coexist in one resource).

### Bikini base layer (the layer under the jersey)
- `stream/mp_f_freemode_01_female_freemode_business/jbib_000_u.ydd` — bikini top mesh (copy from the owned MP Female Bikini Pack).
- `stream/mp_f_freemode_01_female_freemode_business/jbib_diff_000_b_uni.ytd`
  **Bikini texture, slot `b`**: charcoal-black lace with a **bone-white floral print** — the "black bikini with bone print" base from UNIFORM_WARDROBE §2b. Recolored from the pack's gray floral master (variant `d`), full mip chain regenerated.
- Installs: `mp_f_freemode_01_female_freemode_business` clothing folder, jbib 000 top, texture slot b.

### Previews (not game files)
- `preview_hellhounds_home_jersey.png` — the recolored jersey texture, flat.
- `preview_hellhounds_home_bikini_base.png` — the recolored bikini texture, flat.
- `preview_hellhounds_decal_placement.png` — **placement mock**: the skeleton-dog PRIMARY badge composited on the front chest so the art pass knows exactly where it goes. Preview only — the badge is NOT baked into the shipped `.ytd` yet.

## Decal placement (for the art pass — per UNIFORMS_FULL §2)
- **PRIMARY skeleton-dog badge: center of the front chest**, above the chest script — in this texture's space that's roughly x 1360–1690, y 560–890 of the 2048×2048 map (see the placement mock).
- **SECONDARY (skeleton head only):** left thigh of the shorts + side of the helmet — those textures are not in this batch (shorts/helmet pass comes with the football kit).
- **MONOCHROME glow-orange variant:** Halloween Special kit only.
- Era badges (1974–89 three-headed cartoon dog, 2011–12 cartoon dog, 2013–19 horned dog) belong on the throwback kits only — never on the home kit.
- Chest script + back name/number in this batch are the master's baked-in placeholder art; the art pass replaces them with the Metal Mania wordmark and per-girl names/numbers, and adds the ribcage-print + studded-harness detailing from the §2 home spec (texture-level print work, same recolor pipeline).
