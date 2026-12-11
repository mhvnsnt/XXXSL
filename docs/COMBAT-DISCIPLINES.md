# Combat disciplines — hunt, modes map, wireable now (2026-12-11 ~16:55 CST)
Jay: UFC, Fight Night, Pride, BJJ, amateur/Olympic wrestling, pro wrestling, boxing, Fighter3D, street — all different modes/types of fighting; animations, code, mechanic systems, assets decoded/decrypted/extracted, nothing from scratch.
Detail files: xxxsl-work/combat-disciplines/ HUNT-SOURCES.tsv/.md (47 rows), LOCAL-INVENTORY.tsv/.md (26 rows), MODES-MAP.md (9 modes, 161 animation family-slots).

## Modes (each its own mode, own rules)
Boxing 12 anim families · Fighter3D 16 · BJJ 18 (deepest ground) · Amateur folkstyle 14 · Pro wrestling 20 (all 7 physics systems) · Olympic freestyle/Greco 15 · UFC MMA 22 · Pride 24 (ring, 10-min 1st round, soccer kicks/stomps/grounded knees legal, elbows to head illegal, yellow cards, whole-fight judging — own mode, not UFC skin) · Street 20. Boxing suggested first ship (least physics, proves striking contact).

## In hand counted
Combat code 35%: moveset logic 120 checks pass, load 21/13 fail — fighter3d present but gutted (578 files, 98 scripts, 24 retarget profiles, 318 import stubs, 0 scenes/.tres; 365 LFS binaries stripped; restore from MIT/CC BY source clears 13 fails). Haymaker boxing 95 files stubs. BJJ grapple graph real: 14 positions/70 transitions/21 submissions. Laura moveset: 17 strikes/6 grapple/22 ground/13 wrestling. UAL1 46 clips (4 combat). CMU fight 148 catalogued, 0 wrestling/grapple. Move banks: wrestling 4,409, Tekken3 4,648, WMXIX 169, DOA 146, VF 144 (lists, no clips). UFC/Fight Night/Pride files locally: 0. Anatomy/injury design-complete, zero code. No combat clip proven on a girl yet; paired clips 0%.

## Hunt headline
Almost no ready-extracted animation packs exist. One decoded public-domain set: GrappleMap (BJJ, plain text, 2x23 joints) — pull first, tiny. Rest = raw disc/pkg + standard opener, inner animation format to decode; mechanics documented, no system needs scratch invention.
- Fight Night Champion prize: PS3 decrypted ISO 5.36G, QuickBMS fightnight.bms + DDS proven; Physics-Based Animation, Full Spectrum Punch Control, cuts/ref stoppages.
- EA UFC 4 pkg 23G+3.5G patch, LibOrbisPkg, .mcd/.gnf proven, animation format unpublished. UFC 5 Frostbite tools ready, one universal skeleton = easiest retarget, dump size conflicts verify first.
- Undisputed 3 iso 7.84G, ReX recomp + Reborn movesets, Pride mode inside. EA MMA 6.3G unverified. Pride FC PS2 7z size conflict 772M vs 967M verify.
- Def Jam FFNY/Vendetta 1.7G each, .viv solved, fighters/combos XML plain. Undisputed UE4 FModel route. Bloody Knuckles catalogue-only. Heavy Hands Godot physics reference.
- Amateur/Olympic: no dedicated 3D game; MatGrind 70MB systems taxonomy. Fire Pro logic only.
Retarget: FBX/BVH/PSK -> Blender, hips+rest pose, bone map, global-space transfer (movement-fix), bake, root/foot cleanup, standard exporter morphs on. Paired grapple clips need paired-root alignment.

## Wireable now (no fetching)
1. Restore fighter3d scene/.tres layer -> 13 fails clear, Laura playable. 2. Repo CMU punch/kick/fall onto Lucia via profiles. 3. Grapple graph state machine today (paired anim missing layer). 4. Move banks as discipline move lists. 5. Haymaker after stub re-materialize.
## Next pulls smallest first
GrappleMap -> docs/tools -> one 0.8-1.8G disc spike (Pride size-check/Def Jam/FN R3) -> FN Champion 5.4G -> UFC 4 with disc plan -> Undisputed 3 after Reborn size. Nothing downloaded this lane (0 B, catalogue-first, disc tight). Board unchanged: combat code 35% basis above.
