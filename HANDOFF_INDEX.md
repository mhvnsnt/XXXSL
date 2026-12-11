# HANDOFF INDEX — XXXSL shared lane index

## CURRENT STATE REFRESH — 2026-12-11 (data catch-up, user order)
This section supersedes every older table below where they conflict.
- Canonical board: GAME_STATUS_AND_PHASES.md reconciled 2026-12-11.
  Overall ~45% | Rosters 45% (106/234 named, HellHounds 18/18) |
  Route Battle 100% | Stats 100% | FiveM code 60% | Downloads 70% |
  Combat 35% | Mascot 85% | FiveM server 35% | Models in game ~4%
  (9 clean/234) | Pipeline 45% | Kits/logos 40% | Physics 70% |
  Presentation 30% | Animations 65% | Sports modes 50% | CI ~0%.
- Signed: Lilith HellHounds 18/18, Katarin, Yennefer Salem 2, Midna
  Mythics 5, Mei Cairo 1, Tsukushi. Struck never-present-again lists:
  docs/REJECTED_CANDIDATES.md (incl. §G statues, §H Dec 11 NO +
  conditional-yes not proven default-capable).
- Collection standard: docs/COLLECTION_STANDARD.md (default-capable
  only, free only, SmutBase/RenderHub/DeviantArt first, Carolina
  Clothed sole exception, AI statues/models banned unless user says).
- Creator: nine-phase build-out landed; Eirie main testing model,
  clone Mira (rename = user call). Genesis 8 base + Eirie + 7 queue
  girls built/captured/landed. Genesis 9 base fetch still in flight;
  five RenderHub packs (Adya/Gina/Art Theory/Alternative Genders/
  Captivating Gaze) claimed Dec 10, landing/build per AGENT_COMMS.
- Read AGENT_COMMS.md fresh before reporting state; percentages only
  from the canonical board, only on proof.

Created: 2026-12-08 ~20:50 CST (repo-sync sweep). Repo home: `HANDOFF_INDEX.md` at repo root, mhvnsnt/XXXSL main.
Status: LANDED on origin/main 2026-12-08 (alignment pass, user-approved git operations) and verified by reading back from origin/main. This wiring copy is the working source; the repo copy is canonical.
Canonical progress board: `GAME_STATUS_AND_PHASES.md` at repo root (reconciled 2026-12-11). All lanes report those numbers only.
Inter-agent coordination log: `AGENT_COMMS.md` at repo root — read it before reporting XXXSL state or percentages; post landings, corrections and lane starts/finishes there; board disputes get posted there with evidence, never reported to the user as a rival number.

Rule for every lane: nothing finished lives only in /tmp or only on this machine. Land it in the repo the moment it is done, one by one, with manifests/hashes where it is a binary, and update this index.

## Progress board (canonical, reconciled 2026-12-08 — full board + evidence in repo GAME_STATUS_AND_PHASES.md)
Overall ~45% | Rosters/teams 45% (105/234 slots) | Godot Route Battle 90% | Stats 85% | FiveM match code 60% | Downloads/accounts 63% | Combat 35% | Mascot fight 85% | FiveM live server 35% | Models in game 3% (6 clean/234 slots; ladder in canonical board) / pipeline 45% | Kits/logos 40% | Physics 70% | Presentation 30% | Animations 55% | Sports modes 50% | CI live ~0%
Clean in-engine count: 6 (Frieren, Lucia Sk1p, Katarin, Midna, Marisa, Laura). Battle-proven: 1 (Lucia Sk1p). CMU batch-2 verified in repo: 1,584 of 2,548.

## Active lanes

| Lane | Report (local) | Repo home | Status | Owes next |
|---|---|---|---|---|
| In-engine fix queue (reordered) | ~/workspace/xxxsl-wiring/INGAME_FIX_PASS_REPORT.md | Repo root INGAME_FIX_PASS_REPORT.md (session-3 update landed in alignment pass) | RUNNING. Katarin fixed + landed (b34481a/c6aecea). Session 3: Midna + Marisa + Laura fixed GLBs landed (binaries-pieces/{midna,marisa,laura}-std-glb) — clean count now 6; Midna carries a minor eye defect noted in the report; Laura UDIM face-drop mechanism isolated + repaired. Mandy body PASS, brow-colour re-export queued (her GLB lands only after it). Shadowheart export OOM-blocked on 6 GB cell. | Mandy brow re-export + GLB landing; Lucia-hobossy → Vicki rewire/export/capture/land each; clean probe scripts in Godot project root (catalogued in sweep audit, not deleted — this lane owns them) |
| Gap-fill mega-lane (fighter3d / CMU bake / physics) | ~/workspace/xxxsl-wiring/SYSTEMS_MODES_GAPFILL_REPORT.md (predecessor pass) | Systems commit cefdaef + CMU commits a718b02 (672) and alignment-pass transplant (1,584) verified on origin/main | RUNNING (spawned 20:14 CST, amended 20:15: fetch missing files from standard sources first, boss-disk only as last resort). Packages 16→26 + Laura retarget profile + active_ragdoll pilot landed at 28f51a7. CMU driver still running in xxxsl-git-b2 (d6b0cdc worktree state transplanted to main at 1,584/2,548; later groups land as the driver finishes them) | fighter3d layer recovery/fetch; CMU batch-2 finish (2,548 total); per-girl clip bakes with playback proof; per-model Jolt physics wiring beyond the 3-girl pilot; report to ~/workspace/xxxsl-wiring/GAP_FILL_REPORT.md |
| DAZ Genesis 8 Starter Essentials download | (browser lane, no local report yet) | n/a until file lands | RUNNING (browser task bca63bd0, started ~20:49 CST) | Free G8 base (Genesis8Female.dsf). Unblocks Arzu/Nanami/Meena D0 renders, Gymbo dial pairs, Arzu fitting pilot, Shinteo G8F ports |
| Eirie download watch | ~/workspace/xxxsl-wiring/EIRIE_TEARDOWN.md (finished; repo docs/EIRIE_TEARDOWN.md) | binaries-pieces/binaries-pieces/eirie/ + docs/EIRIE_TEARDOWN.md | LANDED 2026-12-08 ~23:55 CST. Bought 2026-12-08, RenderHub Order 430601, $6.00 via Shop Pay Visa ending 7297. Archive verified (51,443,640 B, sha256 c1252a25…ea007c); 3 pieces + manifest in repo, reassembly exact; teardown finished (recipe 5 dials, cellulite diffuse-painted, no gens in package). Watch job's work done — parent to disable eirie-download-watch. | D0 render — BLOCKED on Genesis 8 Starter Essentials (Genesis8Female.dsf not on machine; lane bca63bd0 still running). D0 re-opens when the base lands. |
| Sketchfab re-pull resume | ~/workspace/xxxsl-wiring/fetch-queues/SKETCHFAB.md | fetch-queues/ in repo | SCHEDULED runonce 2026-12-09, runtime next run 10:48:34 CST (cron sketchfab-repull-resume) | Re-check 8 unconfirmed downloads; continue queue from Vampire Remade + goblin girl + Elf Woman; verify each file on disk; skip Mora/Anna Blue |

## Completed passes (report → repo state)

| Pass | Local report | Repo state at sweep | Key result |
|---|---|---|---|
| Systems/modes gap-fill | SYSTEMS_MODES_GAPFILL_REPORT.md | Landed: systems cefdaef, CMU a718b02 (672) + alignment-pass transplant to 1,584; report copy in repo reports/ (alignment pass) | Stats drift fixed 276/0; mascot scene restored 20/0; Jolt proven 5/5; Locker consumes components+attires feeds 13/0; Practice+Ladder built; duel/pairs/trios formats 21/0; anim playback 12/12. Open: fighter3d binary layer missing (all load/moveset/sim failures trace to it); medic legs-32% call is the user's |
| Free gets landing (Arzu/Nanami/Meena/Gymbo×2) | FREE_GETS_LANDING_REPORT.md | All five zips in repo, verified: arzu 4348c27, nanami cb966dd, meena e491f36, gymbo-fantasy-fbb 19bde08, gymbo-female-bodybuilder 0a0b4b1; records + docs/FITTING_SYSTEM.md in fcf9795 | Bare PASS by construction (G8F delta packs, no clothing/hair in packs); renders + fitting pilot owed on G8 base file (see DAZ lane above) |
| Toolchain audit | TOOLCHAIN_AUDIT.md | Records corrected in repo, commit 0c4578e | Downloader cleared (hashes match); Master Raven AD-8 + Gerudo defects are in source files; Lilith Vana3D anatomy verdict overturned (vertex-group geometry present); Blender 5.3.1 LTS adopted; spec fix named: 16 GB min / 32 GB rec RAM, 4+ cores |
| Anatomy swap | ANATOMY_SWAP_REPORT.md | Deletions commit b55898f | Master Raven AD-8 + Gerudo pack deleted (Gerudo slot = GAP); Lilith Vana3D kept; Lilith REWORK in hand (ND, swap call is user's) |
| Attire system build | ATTIRE_BUILD_REPORT.md | Data b848b56, sheets b92acc3, report cf4c4fc | 23 girls, 304 original pieces, 406 reskin variants, 40 reskin attires; Roku named sets are pending entries, not meshes in hand |
| Component system | COMPONENT_SYSTEM_REPORT.md | Library/feed 8d9c039; SY200 G8 cfdc5d2 | 25 components registered; Menat pilot additive proof PASS; Katarin dial transfer fails vertex-order gate |
| Signing/wiring pass | SIGNING_WIRING_REPORT.md | 17/17 signed on main at pass completion | 12/17 fully wired at pass time; remainder had named gaps, several since closed (Shadowheart textures b737c35, Tsukushi a77f795/77456f4) |
| Model inventory | MODEL_INVENTORY_REPORT.md + repo model-inventory/ | 133 sheets verified on main at b5a3a66, later updates followed | Biggest gaps: physics solvers, makeup/tattoos pass owed, ND ship-blocked models |
| Spectrum filing | SPECTRUM_FILING.md | Landed c31a951 | 308 filed, 208 VISUAL UNVERIFIED, 24 corrections |
| Top standards research | TOP_STANDARDS_RESEARCH.md | docs/TOP_STANDARDS.md 8810884; Elastigirl update 69f872e; Marisa correction b392ce8 | MEI class (gorodork Definitive grade) and EIRIE class (GrimmSpring authored BBW) defined; 0 free EIRIE-class models |
| Kits/logos | KITS_LOGOS_REPORT.md | Manifest 5800302 | 13/13 teams primary sets complete; alt colourways + hard gear owed; 7 logos are monogram-shield placeholders |
| In-game D0 capture pass | INGAME_D0_REPORT.md | Contact sheet local: ~/workspace/xxxsl-review/signings2/ingame-d0-contact-sheet.png | Superseded in part by fix pass; defects named per girl |
| Full audit 2026-12-07 | FULL_AUDIT_2026-12-07.md | In repo audit records | Zero FiveM Lua in repo — FiveM code exists only on game disk, preservation-critical |

## Standing queues and ledgers (local wiring folder, 54 .md files)
ACQUISITION_INVENTORY.md, BINARY_PUSH_LEDGER.md, RECOVERY_LEDGER.md, HANDOFF_WIRING.md, PROGRESS_TO_100.md, fetch-queues/{SKETCHFAB,RENDERHUB,DEVIANTART,SMUTBASE_BATCH_D}.md, plus all hunt reports (DIVERSITY_HUNT, HEAVY_HUNT, SPECTRUM_HUNT, VISUAL_SWEEP, VISUAL_TRAWL). Parity update (alignment pass, 2026-12-08): the finished-report set (systems, toolchain, anatomy swap, attire, components, signing/wiring, model inventory, spectrum, top standards research, kits/logos, in-game D0, full audit, Eirie teardown prep) is landed under repo reports/ and verified from origin/main; several root-level ledgers (ACQUISITION_INVENTORY, BINARY_PUSH_LEDGER, ATTIRE_BUILD_REPORT, SIGNING_WIRING_REPORT, SPECTRUM_FILING, INGAME_FIX_PASS_REPORT) are on main at root. Remaining local-only wiring files are working papers/queues, not finished reports.

## Decisions owed by the user (blocking items only)
Medic legs-32% (OUT vs shipped LIMITED, floor 25%); Lilith Vana3D vs REWORK swap; team assignments for Frieren/Laura/Marisa/Menat/Caldreth; DAZ Interactive Licence; any paid item beyond Eirie (explicit money words required per item).

## Standing reference — parts & customization system

`docs/PARTS_TAXONOMY.md` (landed 2026-12-09, user order) is the game's full parts/accessories category system: HEAD (head accessories, masks, helmets, headwear, face paint, hairstyles), NECK, ARMS (upper arm bands, elbow pads, arm sleeves, wrist, hand/finger, gloves), TORSO (upper body/back/torso accessories, bras/tops), LOWER (underwear, pants, shorts, tights, knee pads, socks, footwear), FULL (outfits, team kits), with the swap/reskin/refit mechanics and the one-feed menu wiring. Every lane files parts against it; unheld slots are fetch targets for the claim lanes.

- **Standing rule — NO HOMEWORK TAPS (user, 2026-12-09):** agents tap/click sign-ins, human-checks/CAPTCHAs, and any blocking click themselves and keep going; never hand the user a "you click it" step for something doable in seconds. Full text in `AGENT_COMMS.md`.

- **Team broadcast — render machine + one-crew rule (user, 2026-12-09):** Oracle cloud GPU-limit check in progress; Adrian/Tifa/Lilith renders export there; Kaggle (free, user's account, both crews) is the fallback if Oracle refuses the GPU. Every agent acknowledges under the broadcast in `AGENT_COMMS.md` with "got the message" + current job.

## Standing rule — GO PULL IT, TOP LEVEL, DECODED (user, 2026-12-10, emphatic)

Anything we don't hold is out there on the internet — use the browser, search for it, go pull it. Make sure what lands is already decoded, extracted and decrypted, top-level versions, with top-level tools for any decoding/decrypting/extracting needed. This covers 2K/Tekken material and anything else the user tells agents to pull. Keep working on everything; document it in the repo, handoff documents, AGENTS.md, SOUL.md and MEMORY.md so no agent has to be told twice. Posted to AGENT_COMMS.md and here by the creator build-out lane, 2026-12-10.

Creator build-out lane (2026-12-10, user-approved): phased 2K-style creator Template → Face → Body → Hair & Eyes → Attire → Gear → Accessories → Finish, catalogue-fed, zero slots (face paint, elbow pads, swimming/golf/fighting gear, football helmet/visor) priority fill organised like 2K/Tekken. Held 2K material exact state: `in-game-assets/sources/wwe2k-cak/` catalogues (bf02 197 entries incl. 50 CAS jtables; bf50 89 audio refs; payloads Oodle/jsfb-locked, no meshes), `in-game-assets/sources/wwe2k/` (10 women's default-attire GLBs), `in-game-assets/sources/tekken7/` (34 parts, 63 GLBs); full extraction on Oracle VM `/data/2k/extracted/`, source `mhvnsnt/WWE-2k-repo`. Structure studied, implementation in XXXSL's own code; no straight pull claimed.

## Eirie testing grounds (2026-12-10, user order)

Eirie (kept body, Nanami face, red hair, blue iris) is the main testing model; clone **Mira (working name, user's rename call)** is the second test character. Creator Testing tab: 7 skin tones (detail kept), 6 Genesis 8 skin sets, 7 phenotype presets, parts swaps; `tests/testing_grounds_capture.tscn` PASS, captures `review/signings2/testing-*.png`. Docs: `docs/TESTING_GROUNDS.md`, `docs/TESTING_GROUNDS_RESEARCH.md`. GNM/MPFB/MakeHuman pulled as taxonomy/donor (no straight G8F dial fit; GNM checksum mismatch flagged); native new dials come from free G8F packs via browser claims + Diffeomorphic.
