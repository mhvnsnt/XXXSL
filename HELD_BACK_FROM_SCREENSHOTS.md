# Held-back work reconstructed from user screenshots 2026-12-06

## NOT in repo (verified 2026-12-06 via GitHub API)
- `bases/` — does NOT exist. Search code for Quaternius/MakeHuman/Genesis = 0 hits.
- `models-16-audit/` — does NOT exist. The screenshot even shows "Failed to download file" for it.
- So: three-bases job, 16-model audit job, rules+AGENTS.md+workflows job, and Stars kit v2 job were reported in chat (XSFL) but never pushed to mhvnsnt/XXXSL.

## Rules bar (from screenshots)
- Sketchfab bar: really good quality, rigged, nude-capable/bare-body default, all capabilities default models have or better. No statue, no unrigged, no low quality, especially not Sketchfab.
- Sources: SmutBase / Mustard and real game assets only for hero models.
- No concept images unless user asks, real 3D renders only, free first, pre-confirmed already-owned, part-to-asset map not combinations.
- Make real asset pieces from real game assets + Blender; pick closest real asset to each concept-art piece, retexture/fit/render in-game; only hand-tool/improvise what must be made.

## Three bases (reported, not in repo)
1. MakeHuman — DOWNLOADED ~1.3GB CC0 $0. 19,158 verts nude default, 163-bone rig (+53-bone game rig, Mixamo, Rigify), 1,258 morphs, 23 skins, 10 hairstyles, 19 plain clothing pieces. Exports obj/dae/fbx/bvh/stl/mhx2/glb via Blender. No XXXSL kits in box.
2. Quaternius Superhero Female — DOWNLOADED 122MB CC0 $0. 7,376 verts/12,812 tris, 1.77m, glTF Godot + FBX Unity, 65-joint rig, 2048 skins dark+light, 6 hairstyles. No animations (Quaternius Animation Library CC0 separate). Free pack only has male/female + 6 hairs; rest $19.99 source not bought. Catch: black bikini painted INTO skin texture — bare-body needs a 2D texture paint-over (CC0 allowed).
3. Genesis 9 Base Feminine — BLOCKED, no 3D files. In Genesis 9 Starter Essentials $0 SKU 86958. 143 bones, 753 texture maps, base bikini/bra etc, exactly 2 free hairstyles in pack (+2 free separate claims = 4 total). Blocked on Daz account + Install Manager login. LICENCE: $0 covers 2D renders only; shipping 3D mesh needs Interactive License $50 for Starter Essentials + $50 per other Daz product used. NOT bought.

## 16-model audit (reported, not in repo)
16: Bayonetta, Laura Matsuda, Marisa, Master Raven, Menat, Tifa Lockhart, Cammy, Day of the Dead Baker, Female Dark Esau, Hsien-Ko, Karlach, Lilith v2, Malevola, Mileena, Thrud, Selene
Verdict: "in-game" = exported once on builder's disk, manifest+receipt in repo. NOT in repo as .glb, not hashed on this machine, no physics, no verified toggles.
- No in-game physics for any of 16. Cloth/hair physics: none.
- No per-girl toggles verified. Separate meshes mean hide/swap is possible in principle in Godot; 38-slot layer system is spec, not verified wiring.
- Hair separate mesh: 14/16. Exceptions Lilith v2, Selene (no hair mesh in manifest).
- Hair counts: Master Raven 8, Tifa 5, Cammy bangs+7 layers, Marisa 2, Mileena 2, rest 1.
- Outfits: Tifa 12+, Master Raven 4, Thrud 5, Marisa 2, Cammy leotard+bikini+jacket; Karlach/Malevola/Mileena/Laura/Baker 1 each; Esau + Selene none separate (Esau fused into body, Selene bare body only, split into 55 body-part meshes).
- Nude-capable: 15/16 YES, Baker UNKNOWN.
- Defects: Master Raven missing spine_02/03; Tifa ~5,300 shape keys not exported (747MB write died, needs bigger RAM); Cammy pale/white material + two pelvis bones; Baker 25-bone stylised rig can't take shared clips; Esau size mismatch 36.5 vs 28.3 MB; Hsien-Ko two skeletons, 18/22 core bones; Lilith size 20.0 vs 41.1 MB + bone 698 vs 289 + arm textures absent; Malevola outfit texture missing; Thrud TorsoB texture not in .glb, big file import OOM unproven; Marisa costume light grey in check pic; Selene rig built Dec 4 from Poser, .glb+.import NOT in repo at last import pass.
- Unblock per girl: pull source .blend + exported .glb from builder disk to here/repo, SHA256 both in manifest, open in Blender/Godot verify hide/show + render bare+kit+swap, cloth/hair physics pass, push .glb to repo.

## Stars kit v2 (big 3D parts job, six tracks, reported)
Real body (Vinish Gymnast, rigged) + real parts fitted at real scale — passes that.
NOT industry-standard yet: white-on-white washout, helmet oversized/ball-like, knee brace huge canister, NO decals hooked up (S-T-A-R-S wordmark/numbers/badge PNGs exist, not applied), brown skin shows through thigh gaps, flat-lay reads white tubes/rings. Needs fit/polish pass.

## WWE 2K / Tekken request (user, 2026-12-06)
Get all hairstyles + pieces: hair, arms L/R, hands/fingers, wrist, elbow pads, pants/shorts, bras/underwear, outfits, helmets, sports gear — plus open-source sports games. Catalog how WWE 2K and Tekken label/organise slots.
Repo rule in PUSH_BINARIES.md: do NOT add WWE 2K26 commercial files, Tekken 7 commercial GLBs, or any commercial rip to the repo.

## Stars kit v2 details (batch 3 screenshots + actual renders user sent)
- Renders sent directly: flat-lay of parts, front worn, side/three-quarter worn. User verdict: likes it as ONE option/style, but coverage is too much vs his references, everything looks oversized, and this is only 1 of thousands of varying outfits needed.
- Base: Vinish Gymnast (Woman) CC BY 4.0, 13,096 tris, scaled 1.70m, 17-bone rig. Quaternius at that time still BLOCKED (itch $0 flow, zips on phone); Bannon templates UNREACHABLE (>1MB connector limit).
- san-antonio-stars-kit-v2.glb: 208,959 tris, 36 meshes, 6.0 MB + .blend master. 20 worn + 12 flat-lay alternates. Five Team* role materials = palette swap for new teams.
- Team variants (same geometry, locked palettes, in team-kits/): Cairo, Florida, Beach Queens, Cutters.
- Game-assets extraction: 47 parts verified, ~/workspace/xxxsl/in-game-assets/game-assets/, every .glb+png, Blender 4.0.2 headless, 385,727 tris, EXTRACTION.md.
- Gap pieces: 34 parts retextured, GAP_PIECES.md.
- Recolor: RECOLOR_TABLE.md, 68 .glb in parts/ (34 Stars + 34 generic), SLOT_* materials, picker recolors live = 901 combinations claim is combinations of parts, NOT 901 built things.
- Part-to-asset map: 35 parts, 34 HAVE / 1 BLOCKED, PART_TO_ASSET_MAP.csv. Cairo recolor pass still owed (no Cairo .glb yet).
- FIXES.md in game-assets folder.
- All above lived in ~/workspace/xxxsl/ on builder machine, NOT confirmed in GitHub repo.

## Batch 4 (screenshots 30-39)
- WWE/Tekken hard truth (builder's own audit): 0/47 parts and 0/35 map rows came from WWE 2K26 or Tekken. On disk in user's other repos: whole commercial game only — 119 GB 2K26 in .cak archives + WWE2K26_x64.exe, Tekken 7 SK_CH_* whole-character GLBs, name-only CAW catalogues (2K26 CAW, Def Jam 2,624, Tekken 6 9,440, 1,200 WMXIX .ymg, no decoder in-session). No separable piece on disk. Parts actually came from Vinish (CC BY), 3DAssets (CC0), Mint (CC0), AshLane, Megami, KayKit.
- FIXES.md real fixes (9 files): chains were 13-19m off-origin, socks rescaled 1.90m -> 0.45m, knee brace 1.89m -> 0.35m, harness stripped of shop mannequin/stand (6,680 -> 1,908 tris), tank-top replaced, mouthguard tab joined. Remaining: chains oversized as modelled ~2.1 x 6.0m bbox, tank-top ~23 pinholes, crop-top hem notch, harness leg-loop gap. Icosphere "defect" was a false positive from Blender's glTF importer.
- => Oversized explanation is documented: source parts arrived at absurd scales (socks 1.9m tall, brace 1.89m, chains 6m) and the fit pass that rescaled the standalone parts was never fully re-applied to the assembled v2 kit (helmet/brace still oversized in renders).
- Still blocked/missing in v2: decals/numbers/wordmark/badge/eye-black/tattoos NOT on kit (PNGs exist, UV/material hookup not done); Lingerie L4/L5 .glbs exist but NOT fitted to v2 base; spiked pads = spikes baked into ONYX corset (separation job); clear/tinted visor not built; wrestling singlet sub-variant not built; Godot import test NOT done (Godot not installed on builder machine); Sketchfab cloth parts blocked; Quaternius blocked (zips on phone); 15 jobs in jobs.json spec'd never built (9 Cape Jones attire-2, KayKit barbarian/rogue bottoms, cape-knight, AshLane luchador/bandana, robe hood).
- Warm-up jacket = the 1 BLOCKED part in the 35-part map. No separable jacket mesh found anywhere.
- Models count corrected by builder: only 16 exported; 218/234 slots have no exported model. "240 named candidates" (200 + 37 gallery + 3 Gerudo) is names, not models.
- User's signing question (in screenshot): drafting/signing for missing team slots — did the new signings get into the repo? Still selecting candidates yes/no, need free substitutes for paid ones, user will re-send undecided candidate images and give yes/no + criteria.
- User complaint (final): socks in v2 don't look like socks; builder appears to have procedural-Blender-made some pieces instead of pulling real sock/gear assets, contrary to instruction to use real assets from 2K/Tekken/open-source/free games.

## Login/browser authorisation (user, 2026-12-06 18:25 CST)
User authorised: all logins for XXXSL sourcing, browser use, Google/Gmail sign-in to connect services, use top industry-standard 2026 agent/AI methods, log everything in repo AGENTS.md + handoff docs. Also directed: check all handoff docs, all git history, all branches, all PRs.
Branches verified 2026-12-06 (list_branches): lane-c-team-route-battle @4a24aae, lane-d/cmu-match-clips @3425570, main @1c7f12c (after wiring push), muse/ci-cascade-xxxsl @da9b4d6 (PR #1). PRs: only #1.

## Count correction (user, 2026-12-06 18:31 CST)
289 named tracked INCLUDES denied/rejected candidates who were explicitly said "we don't want that one" — they must not be counted or re-fetched. Wanted/pulling is at least ~240. Denied + undecided must be shown back to the user WITH PICTURES for his yes/no call, working through the git history/docs where the want/deny verdicts were recorded.

## Criteria clarification (user, 2026-12-06 18:40 CST)
Some exclusions were NOT about stated age: they were about adult body variance and realism across the size/stature/physique spectrum — a model whose proportions read young/teen in stature fails even if the character is canonically an adult. Marceline flagged by user as a borderline case ("not exactly teen coded like the rest"), user may still leave her out. Repo records NOTHING about Marceline's actual model (no maker/source/picture) beyond the one exclusion line "Marceline (teen-coded)" in VISUAL_HUNT_ALT_TEAMS.md Cutters exclusions.

## Correction (user, 2026-12-06 18:42 CST)
The hunt-stage "age-coded out" rejections were AI slop — the earlier agent's own blanket decision, NOT boss verdicts. Some of those models may be adult-coded bodies. Those entries are downgraded to UNVERIFIED AGENT CALLS pending boss re-review with pictures, judged by the boss's criterion: adult body variance/realism across the size/stature spectrum (reads young = out; adult-proportioned petite/slim = in). Characters who are actually minors stay out regardless.
