# Per-Player Identity System (boss, 2026-12-06)

The league's look rule: a team shares its base (same colours, same jersey family), but **every player has her own identity inside the kit** — more individuality than real sports games allow, closer to street football / Blitz, where every player reads as a character, not a roster slot.

## The model

`team base kit` × `per-player variation` = her look. Variation is DATA on the player, not a new kit build. The 144 team kit designs stay the base; identity comes from the variation axes below, all using existing wardrobe/parts slots (see FITTING_AND_WARDROBE_SYSTEM.md).

## Variation axes (per player, mix freely)

- **Top style:** standard jersey / tied-up shirt / crop top / jersey over shoulder pads only / long sleeve / short sleeve
- **Bottom style:** shorts / short tights / leggings / pants — per player
- **Pads config:** full pads / shoulder pads only / no pads (per position and character)
- **Arm:** arm sleeve (left, right, both, none), gloves / no gloves, wrist tape, elbow pads
- **Head:** helmet type variants, visor / no visor, tinted visor, mouthpiece / no mouthpiece, different mouthpiece styles
- **Accessories:** chains, chokers, bracelets, earrings, eye-black, face paint (see the Onyx standard: face paint is an identity layer, swappable per player), hair style/colour variants
- **Bikini:** the bikini is its OWN attire/part set, swapped in like any other part — it is NOT the default and NOT a fixed underlayer. **DEFAULT (repo, parts-assets-hunt.md): bare body (layer 0) + hair + tattoos if present, everything else OFF, any part swappable in or out. Exception: Carolina Clothed's default WITH clothes, bikini is their secondary.** Candidate bikini-uniform base noted by the boss (2026-12-06): the OctoStash "Mandy Bikini" (SmutBase, modelled for Mandy, Blender 4.2+) as a base pattern for a bikini uniform.

## Rules

1. Team identity stays readable: colours and jersey family never vary per player.
2. Everything above the base is variation: two players on the same team should never be dressed identically unless the boss wants a matched pair.
3. Identity is recorded per player in roster data (a variation profile per girl), so renders, Godot and FiveM all read the same profile.
4. Variation uses parts that exist in the parts library; a wanted variation with no part yet becomes a parts-hunt item, not a procedural fake.
