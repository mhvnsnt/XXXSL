# Source Floor Registry — INDEX

One entry per model, built FROM her source file (SOURCE_FLOOR_RULE.md). The floor is the source: all bones, all shape keys, all physics she came with. Fewer out than in = defect = REWORK.

**Entries written: 11** · Models owned: **202** · Models tracked (named): **288**. Of the 11: 10 complete entries (9 PASS + Karlach's REWORK entry, complete as an entry — her status is the open defect) and 1 partial (Harribel, AWAITING EXPORT — her entry is written, her export is not). The remaining owned models get entries as their source dumps run.

| Model | Bones (source) | Shape keys (source) | SHA-256 (short) | Gate status | Entry |
|---|---|---|---|---|---|
| Tier Harribel | 475 | 346 | `b53ccffde350…` | AWAITING EXPORT | [harribel.md](harribel.md) |
| Mileena | 705 | 82 | `9cdf5fd49464…` | PASS | [mileena.md](mileena.md) |
| Day of the Dead Baker (Paloma Duarte) | 25 | 0 | `f437c0a81b87…` | REMOVED-LOW-QUALITY 2026-12-14 | [baker.md](baker.md) |
| Shadowheart | 516 | 754 unique / 3,486 instances | `0e1a064559ae…` | REPLACEMENT PREP (not in game) | [shadowheart.md](shadowheart.md) |
| Female Dark Esau (Shesau) | 213 | 231 | `b63adb9c1f3d…` | PASS | [esau.md](esau.md) |
| Hsien-Ko | 284 | 146 | `7c59b259164a…` | PASS | [hsien_ko.md](hsien_ko.md) |
| Karlach | 496 | 6687 | `6f8bdc0851c3…` | REWORK | [karlach.md](karlach.md) |
| Laura Matsuda | 200 | 0 | `403e40af4d1f…` | PASS | [laura_matsuda.md](laura_matsuda.md) |
| Lilith | 697 | 64 | `b72a60d8361b…` | PASS | [lilith.md](lilith.md) |
| Selene | 55 | 0 | `ee7c84ef8ab9…` | PASS | [selene.md](selene.md) |
| Marisa | 877 | 18 | `e1d1193a50d8…` | PASS | [marisa.md](marisa.md) |
| Megami (Parvati) | 469 | 474 | `d0a51630ad49…` | PASS (source master) | [megami.md](megami.md) |

Notes on method: bone/key name lists were dumped from the source files themselves (headless Blender 5.0.1 on copies in /tmp; Baker from her source GLB's skin). Bone groups and key groups are assigned by name-token heuristics (core body / face / fingers / hair / skirt+cloth / tail+wings+fantasy / physics helpers / rig helpers; body / bust / face / anatomy / other) — the full name lists are in each entry, so any grouping call can be checked against the names themselves. Shape-key totals are summed per mesh; a key block shared by duplicate meshes (e.g. SFM-port clamped copies) is counted once per mesh that carries it.

**First-batch finding (2026-12-05):** Karlach's shipped GLB passes the gate only against the smaller prep copy it was exported from (`karlach_rb.blend`, 180 bones / 0 keys). Dumped from the maker's full blend in the chunk store, her floor is **496 bones / 6,687 keys** — she is flagged **REWORK** in her entry until a standard export from the full source passes. The other six shipped girls' entries record the same kind of counting notes where the gate record and the full-file dump differ (armature scope, duplicate meshes) — in their cases out ≥ in holds.
