# FREE GETS LANDING REPORT — the five RenderHub free gets of 2026-12-08

Scope: Arzu, Nanami, Meena (G8F characters) + Gymbo Fantasy FBB and Gymbo Female Bodybuilder (G8F morph components), downloaded free from RenderHub on 2026-12-08. Eirie not touched (her download-watch cron owns her). In-engine fix-pass queue not touched.

## A. Extraction + inventory + D0 (file-level)

All five zips extracted under `~/workspace/xxxsl-acquisition/<slug>/`; full machine inventory per pack saved as `PACK_INVENTORY.json` in each folder.

### Arzu (GordoElcorado) — 85 files, 75.2 MB extracted
- Morphs: `Arzu Body.dsf` + `Arzu Head.dsf` — full-delta morphs against the Genesis 8 Female base geometry (parent `Genesis8Female.dsf`, vertex_count 16556, deltas for all 16556 verts, parsed from the files). Eyebrow geometry .dsf with skin-binding.
- Presets (18 .duf): Body/Head Apply+Remove, wearable brows; materials: Skin, Eyebrows, Eyelashes, Eyes ×3, Lips ×4, Makeup ×4.
- Textures (33): face/torso/arms/legs/mouth diffuse+bump+normal+specular, 27 at 4096×4096; eyes/lashes/lip/makeup variants at 2000²/2048².
- **Clothing: NONE. Hair: NONE.**
- **D0 verdict:** no body mesh in the pack — the bare body is the G8F base figure with her morphs applied: complete nude base by construction, nothing fused, nothing worn. **Bare base PASS by construction.** Anatomy: filename scan + full .duf/.dsf content scan = **zero** genital/anatomy content in the pack; anatomy comes from the DAZ G8F Anatomical Elements add-on at port time (same status as the Shinteo girls). Licence: RenderHub Extended Use, $0.00.

### Nanami (Voyage) — 86 files, 94.5 MB extracted
- Morphs: `Nanami Body.dsf` + `Nanami Head.dsf` (G8F base, 16556 verts); eyebrow geometry .dsf.
- Presets (17 .duf): Body/Head Apply+Remove, wearable brows; materials: Skin, Eyebrows, Eyelashes, Lips ×5, Makeup ×5.
- Textures (31): full skin set, 25 at 4096×4096, variants at 2048².
- **Clothing: NONE. Hair: NONE. D0 verdict: identical structure to Arzu — bare base PASS by construction; zero anatomy content in pack (gens at port via DAZ add-on).** Licence: RenderHub Extended Use, $0.00.

### Meena (zaap / ZaapZone) — 223 files, 122.0 MB extracted
- Character preset `MeenaG8F.duf` + Complete/Body/Head Apply+Remove.
- Morphs (152 .dsf): `ZZ Meena` combined + Body + Head; 4 JCMs (AbdomenUpper, ChestLower, ThighBend L/R); brow geometry; eyelash geometry with the full DAZ lash morph set (~20 bs_Eyelashes* dials) and the complete G8F FACS lash-follow set (facs_bs_*/facs_cbs_*); tear add-on geometry.
- Materials: Iray Uber skin MAT + Brows/Lashes/Tear MATs. Textures (18): 14 at 4096×4096 + eye/lash/tear maps.
- **Clothing: NONE. Hair: NONE. D0 verdict: same — bare base PASS by construction; zero anatomy content in pack.** Licence: RenderHub Extended Use, $0.00.

### Gymbo Fantasy Sized FBB Morph — component
- 1 full-delta body morph .dsf (16556 verts vs Genesis8Female base, parsed) + 1 .dhdm HD detail file. No textures, no presets. Additive dial, range 0–1.

### Gymbo Female Bodybuilder Morph — component
- 1 full-delta body morph .dsf (16556 verts) + 1 .dhdm HD detail file. No textures, no presets. Additive dial, range 0–1.

## B. Repo landing — ALL FIVE IN REPO, verified on origin/main

Original zips split into 20 MiB pieces + `manifest.json` (SHA-256 of the whole zip and of every piece), landed one by one via git plumbing (hash-object + mktree --missing + commit-tree; no force-push; each rebuilt on the then-current tip):

| Item | Commit | Pieces | Size | SHA-256 (whole zip) |
|---|---|---|---|---|
| arzu | `4348c27` | 4 | 64,355,616 B | ca8a1c8098d41a30e44734897832526bb5d079fb9853f538f440e9111312227e |
| nanami | `cb966dd` | 5 | 90,208,587 B | 325572b23da6a375e26eaea16a74cbbc1927ea5923a9fd80ce0483b2e6cba524 |
| meena | `e491f36` | 4 | 82,991,990 B | 4f7404b0da21989c87faa14527af211dffc715a70d2079a739d3e82730bcc47e |
| gymbo-fantasy-fbb | `19bde08` | 2 | 38,800,656 B | 655bc6b1e4c991f8ef45ef057323bb31af1253c0bc46749acb4e7d5fcf3fa148 |
| gymbo-female-bodybuilder | `0a0b4b1` | 2 | 38,771,703 B | a9650b6a855005560a247e7cf1c62a8154fd0431a65ac8f1eddd2ee2da00985e |

Verification: every remote manifest's SHA-256 matches the local zip's SHA-256 exactly; full remote reassembly proof on gymbo-female-bodybuilder (pieces concatenated from origin/main → a9650b6a…985e, exact match). Records commit (below) updates: `model-inventory/arzu.md`, `nanami.md`, `meena.md` (state → IN REPO + §6 file inventory + D0 verdict); `components/gymbo-fantasy-fbb.json` + `components/gymbo-female-bodybuilder.json` (status incoming → landed, dial file + verification recorded); game feed `builds/siren_league_game/league/data/components.json` (both Gymbo entries → landed with repo file refs — all 25 feed entries intact).

Process note: the first landing attempt used read-tree/write-tree in the blobless clone and stalled exactly as the Katarin landing memo described (write-tree lazy-fetch). Killed and re-done with the proven mktree --missing path; a stale `/tmp/idx-arzu.lock` from a service restart was the other failure, also cleared. No data was lost at any point; the zips never left disk.

## C. Renders — OWED, with the defect named plainly

**No D0 renders, no attire pictures, and no Gymbo dial-pair renders were produced in this pass. Reason, with evidence:**

All three character packs and both Gymbo morphs are *deltas against the Genesis 8 Female base figure geometry* (`Genesis8Female.dsf`, 16,556 verts). That base geometry file is **not on this machine** — verified by full-disk search (the only `Genesis8Female*` files in hand are FID identity stubs inside Meena's add-on folders). Diffeomorphic (import_daz v5.3.0, installed) cannot build any of these packs without it.

Workaround attempted and **rejected on evidence** (not guessed): the two in-hand candidate base meshes — the 17,801-vert "Base female" objects in the current Mandy working blends — were dumped and tested against the makers' own .dsf deltas:
- verts 16556+ form a small pelvis patch (the gens verts, 437 edges crossing into the body range), so the layout *looks* like base+gens;
- but applying Arzu Body / Gymbo deltas produced **edge-stretch p99 of 18× (max 581×)** and **negative mirror-symmetry scores (−0.58 / −0.10)** — their vertex order is NOT DAZ order. Building or rendering the girls on them would produce spiked, wrong bodies — exactly the stand-in the standards ban.

Also note: none of the three packs contains any clothing or hair, so "one picture per attire she comes with" = zero pack attires exist; their attire pictures come from the fitted team-kit/bikini variants once they are built (Section D).

**Named fix (one download closes the whole G8F lane):** the free **Genesis 8 Starter Essentials** from DAZ (user's DAZ account, Google sign-in route) — it contains `data/DAZ 3D/Genesis 8/Female/Genesis8Female.dsf`. The moment that file is in the DAZ content library: Diffeomorphic builds Arzu/Nanami/Meena exactly as authored, D0 renders + Gymbo dial 0/1 pairs + the Section D pilot all run in one pass. This needs a browser/account action, which this lane cannot perform.

## D. Fitting system

- **Documented and landed:** `docs/FITTING_SYSTEM.md` — the three commercial mechanisms (DAZ Auto-Follow shared-morph following; wrap/surface transfer via Surface Deform / Mesh Data Transfer; per-physique authored variants, WWE 2K-style), the 7-step league pipeline (measure → route → fit over dialed body → weight transfer → preservation hard gate → register as an additional variant in her attires data, original untouched → render proof), and the DAZ-native specifics for the G8F lane.
- **Pilot (bikini piece → Arzu, then Arzu + dankedoo + SY heavy stack): OWED**, blocked only on the same named prerequisite as Section C — Arzu's body cannot be built until the base geometry lands. The pilot is specified in the doc as a production run (Route 1 Auto-Follow), not an experiment; her attires-data fitted-variant entry is created when the pilot runs, not before (no fabricated registrations).

## Ranked next steps

1. **Parent agent: one browser task — download the free Genesis 8 Starter Essentials** into the DAZ content library. This single file unblocks: D0 renders for Arzu/Nanami/Meena, Gymbo dial 0/1 proof renders, the Arzu fitting pilot + heavy stack, AND the already-owed Shinteo pair / Eirie-class G8F ports. Highest leverage single action in the project right now.
2. On that file landing: run the G8F build pass (Diffeomorphic) for the three girls + Gymbo pairs + fitting pilot in one session, land renders + fitted variants + updated sheets.
3. Register Arzu/Nanami/Meena in the attire system data (D0 defaults + kit references) at build time, same pass as (2).
4. Tomorrow's RenderHub free-limit reset: pull the deferred free queue (Bimbo Lips, Mukta free G8 version only, Anemi, Zhi) and land them the same way.
