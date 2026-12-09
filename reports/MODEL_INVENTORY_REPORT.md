# XXXSL MODEL INVENTORY — build report (2026-12-08)

Boss's order (10:57) + addendum (11:04): label, organize and document **every model** in the repo — what she has and comes with, what she doesn't, and what we hold that can be added (physics, clothes, hair, morphs/keys, face/features, makeup, tattoos, accessories), plus shipped animations/poses, shipped physics packages, held physics packages and their slated wiring, and a rig/toolchain line per model.

## What landed

Repo `model-inventory/` on main: **133 files** — `INDEX.md` + **132 per-model/component sheets**.

| Tier | Count | Contents |
|---|---|---|
| (a) Full entries — files in repo / in hand | 26 | Mei, Frieren, Midna, Laura, Marisa, Menat, Katarin, Yennefer, Gerudo pack (5 girls in one sheet), Master Raven (AD-8 port + Shinteo version as separate sheets), Urbosa (Shinteo), Caldreth, Lilith (Vana3D), Shadowheart, Female Draenei, Mandy, Lucia (hobossy), Vicki, Valentina, Lucia (Sk1p), Roku (gifdoozer), Roku (Cabot V2), Tsukushi, Mileena, Helen Parr |
| (b) Queued / in-flight gets (short entries) | 17 | Elena, Elf Woman, Fenwillow, slate goblin girl, Arzu, Nanami, Zhi, Yasmin, Meena, Mukta, Anemi, Eirie, She-Hulk, Power Girl, Assumi, Liara (Shinteo), TDA Onryou Luka (downloaded, unprocessed) |
| (c) Candidates (short entries) | 57 | Visual-sweep finds (Imseera, Taneesha, Yamely, Hikari, Fumiko 9), the Sketchfab-35 set, diversity-hunt candidates (Mustard/Shinteo girls, Aria, Malenia, Zarya), undecided (Dani Vega, Mora, Anna Blue), unobtainable (Claudia, E-Girl Vamp, Bloody Queen, Satanic Witch), Gloria |
| Rejected / background / paid-not-bought | 26 | Statue/fused rejects (kostikim Goblin, NOCTHERIA, Sylvera, NEXMORA, Amira), cannot-go-bare ports/peds/fixed outfits (Hitomi, Ronin, Mai GTA, Kameo, K/DA ×4, Pippa, Wren, Raven), boss NO/PASS (Zuri, Petra, Milagros, Larae, Elmina), paid-not-bought (Hadasha, Olla, Christabella, Caroline, DD Anita, Saki, HG Leticia) |
| Component entries (not models) | 6 | SY 200 G8 (in hand), SY Big Booty G9, Bimbo Lips, Gymbo Fantasy FBB, Gymbo Female Bodybuilder, dankedoo Obese Morph |

Every full sheet carries the 5 sections (Identity / Comes with / Doesn't have / Can be added / Spectrum filing) with the addendum folded in: a **Rig / toolchain** line, an **Animations / poses shipped** line naming clips (Midna's 4 baked actions, Yennefer's Standing/Laying poses, Roku's 12 actions), a **Physics package shipped** line, and a §4 **held physics packages** block (Jolt 5.5.0, Wiggle Bones, EXea Jiggle, Jiggle Physics, JiggleArmature, JiggleKit, Molecular+, MMD/mmd_tools, in-repo addons — slated for ALL league models per `ALL_MODELS_PHYSICS_RIGGING.md`, donor standard = Roku (gifdoozer)'s BoneDynamics).

Evidence discipline: facts come only from `D0_CHECKS.md`, `INTAKE_INSPECTION.md`, `DECISIONS.md`, hunt reports, repo manifests and attire data. Anything without evidence is written UNKNOWN. Attire/component sections that depend on lanes still in flight are marked PROVISIONAL (the repo component library `components/` + `components.json` is not landed yet; SY 200 G8 is in hand on this machine and pilot-proven on Katarin).

## Commits (main, mhvnsnt/XXXSL)

- `98adf48` — Mei, Frieren, Midna, Laura
- `555c6a8` — Marisa, Menat, Katarin, Yennefer
- `089c18c` — Gerudo pack, Master Raven ×2, Urbosa
- `a19132b` — Caldreth, Lilith, Shadowheart, Draenei + Mandy, Lucia (hobossy), Vicki, Valentina
- `31a7837` — Lucia (Sk1p), Roku ×2, Tsukushi, Mileena, Helen Parr
- `2cb2c62` — addendum pass over all 26 full sheets
- `18197fe` — 100 short entries + 6 component entries + INDEX

**Push confirmed:** the shared clone's bulk push (35 commits incl. other lanes' binaries) hung up at the remote, so the inventory was landed via a dedicated clean worktree: the 7 commits above were cherry-picked onto current origin/main, rebased once more over a concurrent lane push, and pushed clean. **Remote main = `b5a3a66`** (rebased commit ids: `e038283`, `a3ec229`, `d5d99bb`, `db86c77`, `cdbed2e`, `3e91da4`, `b5a3a66`); `git ls-tree origin/main model-inventory/` verifies all 133 files present. The original local commits also remain in the shared clone's stack for the other lanes' landing. Note for the parent: the commit directly under the inventory stack (`b55898f`) is another lane's "delete: Master Raven AD-8 port + Gerudo patch-body pack (boss order 2026-12-08)" — the inventory sheets for those two models document them as inspected/landed, so if that deletion reflects a newer boss ruling, those two sheets may need a follow-up correction.

## Biggest cross-model gaps the inventory exposes

Counted over the 26 full entries (30 girls — the Gerudo sheet covers 5):

1. **Physics is the thinnest layer in the library.** Only **1 of 26** full entries ships a real physics solver setup (Roku (gifdoozer)'s BoneDynamics + cloth). Four more ship partial hardware (Midna's and Shadowheart's collision cages, Draenei's breast bones, Caldreth's jigglebones, Cabot's 2 cloth meshes, Katarin's/Mandy-class key-baked jiggle). The other ~20 ship **no physics at all** — every one of them depends on the held-package wiring (Wiggle Bones / EXea / JiggleKit at build, Jolt at runtime) that has not been run yet.
2. **Anatomy gaps: 10 of 30 girls** need a gens/anatomy build before bare-default play: Gerudo ×5 (smooth bodies, zero keys), Lilith Fem (smooth), Master Raven AD-8 (no nude body), Master Raven Shinteo + Urbosa Shinteo (gens not in pack — DAZ add-on at port), Roku Cabot (zero anatomy keys/geometry — full layer build). Cleanest graft donor by licence: Yennefer's CC0 genital system.
3. **Ship-blocked on ND licences: 5 entries** — Menat, Master Raven (AD-8), Roku (gifdoozer), Roku (Cabot), Female Draenei. They wire and play locally only, pending maker permission. (The Shinteo Master Raven carries no ND clause — that's why she supersedes the port.)
4. **Textures outstanding on 4 signed/intake girls:** Valentina (0/58 packed — separate download pending), Lucia (Sk1p) (0/50 packed — pending), Marisa (**corrected 2026-12-08: her `esf017_*` set is NOT missing — all 26 maps verified present in her download; no re-pull owed**), Shadowheart (453.85 MB companion textures file not yet downloaded; Alpha 7 Patreon-gated).
5. **Expressions: 2 girls ship none** — Lucia (Sk1p) (bone-driven face only; the library's clearest donor recipient) and the Gerudo five (zero keys of any kind). Valentina (207 FACS) and Roku (205) are the donor standard; the hobossy base is the viseme/preset donor.
6. **Format conversions owed:** Caldreth + Helen Parr (SFM → Blender), both Shinteo packs (DAZ → Blender port). Nothing about them is engine-ready out of the box.
7. **Attire-system registration missing for 5 in-hand girls:** Shadowheart, Female Draenei, Tsukushi, Mileena, Roku (Cabot) have no attire JSON in the index yet (Menat/Roku (gifdoozer)/Master Raven/C aldreth are registered data-only under ND/format flags).
8. **Evidence gaps, stated plainly:** Mileena has never had a D0 inspection (manifest-level only); Tsukushi's PASS is listing/maker-level with her file on the boss's disk (mesh dump owed); ~100 candidate sheets are necessarily thin — the majority of the candidate pool has **never been bare-checked at file level**, which is exactly the boss's standing gate before any signing presentation.
9. **Record conflicts found while filing:** `roster.json` puts Laura/Marisa/Menat on Atlanta Alphas while D0_CHECKS + the attire lane file them on Florida Fighters (slots 3/4/5) — flagged in their sheets for the wiring lane to reconcile. Two D0 renders on file (`d0-gerudo.png`, `d0-master-raven.png`) are broken and unusable as evidence (per the spectrum-filing audit).
10. **Makeup/tattoo data is the least-recorded category overall** — most full entries record it as UNKNOWN because no inspection ever itemized it. If the boss wants that layer documented per girl, it needs a dedicated inspection pass over the in-hand files.
