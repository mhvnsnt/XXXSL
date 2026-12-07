# Feature Harvest & Quality Labelling Standard (boss, 2026-12-06)

Every model that comes in gets inspected and **labelled by what it actually has**, then the best features in the whole library get harvested and carried to the other models. The point: no girl is stuck with a weak rig or a thin morph set just because her maker shipped her that way, when a better one already exists in our own library.

## Quality labels (per model, from the file, never the page)

Recorded for every model on inspection, in her ledger entry:
- **Rig**: type (MHX / ARP / Rigify / custom / none), bone count, face bones/controllers
- **Shape keys / morphs**: total count, body dial coverage vs MORPH_STANDARD, face/expression set size
- **Expressions**: count and list (FACS coverage, blinks, visemes if any)
- **Physics**: what shipped with her (hair, cloth, soft-body, collision) and its quality
- **Base**: bare body confirmed / anatomy layer needed / fused outfit (fails default test)
- **Package**: FULL_PACKAGE completeness (textures, outfits, hair, poses, materials)

Tier = the combination, e.g. "S: MHX rig + full dials + full expressions + physics" down to "statue: no rig, no keys" (Onyx class). Best-in-library per category is named (best rig, best body dial set, best expression set, best physics setup) and becomes the donor standard.

## Transfer rules (the physique lock)

1. **Physique is locked by default.** Harvested features transfer as ADDITIVE layers: expression sets, dial sets (mapped onto the target's own proportions as deltas), rig improvements, physics settings/colliders. Nothing about the target girl's body, face, bones, existing shape keys or physics identity changes in the transfer.
2. **A physique change happens only when the boss says so**, per girl, using her keys/morphs. "Let's change her physique" is an explicit instruction, never a side effect of a transfer.
3. Transfers follow the preservation rule from ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md: before/after sheet per model (bones, keys, morphs, physics), any unexplained delta = fail + rollback.
4. Donor features keep their provenance: her ledger records what came from which donor model and its licence, so a feature with a restrictive licence never silently spreads.

## First harvest set

The GTA VI / Roku intake (Dec 6, 2026): Sk1p Lucia (MHX rig, body morphs, genital shape keys, performance video), Valentina (Daz/MHX, body shape keys), Vicki (chest morph confirmed by maker), Roku Cabot (ARP rig, face controllers, rigged braids), Roku gifdoozer (DAZ/Diffeomorphic route), Mandy + Lucia hobossy (inspect on arrival). Each gets the full label sheet on inspection; best-in-set donors named in the same report.
