# BEST SHOWCASE CHARACTER — pick for showing ALL the animations on ONE girl

Date: Dec 6, 2026. Evidence from the repo at main (MODEL_AUDIT.md, MASTER_REGISTRY.md,
GAME_STATUS_AND_PHASES.md, builds/siren_league_game/WIRING_MAP.md,
league/ANIMATION_MAPPING.md). Rule used: what is IN the game now wins over what is
promised in the source file. Bone counts are verified in the shipped GLBs by
tests/verify_ual_bones.py — tracks address bones by exact name, so a bone under a
different name does not move.

## THE PICK: Laura Matsuda (Street Fighter V, SmutBase · Darber)

Laura is the only girl who can show every animation set today, and the only one
proven doing it. She carries all 22 UAL core bones (22/22 literal in her shipped
GLB), she fights clip-driven with no bind pose (screenshot laura_fight_proof.png),
and her hub idle plays on screen (hub_idle_final.png). Because her skeleton
carries the UAL core names, every UAL-track set — the 46-clip Quaternius library,
the fighter clips, and every future CMU retarget — plays on her unchanged, no
per-girl work. She is also the character-select face of the fighter (charselect.png).
Source build: bikini build as published. Layers: U:B · C:H · B:H · N:H.
Her defects are the lightest of the 15: her GLB includes a backdrop sheet mesh
from her source scene (cosmetic, clean re-export owed). No bone, texture, or
material defect named.

## RUNNER-UP: Karlach (Baldur's Gate 3, SmutBase · KenjjooNSFW, newest version)

Also 22/22 UAL bones, and the only other girl with real match action proven —
her slam on Rosa in Match 1 (HellHounds 5–1). HellHounds leader: quarterback in
football, point guard in basketball. No named defects in her game export. She
loses to Laura only because no solo clip-driven fighter fight and no hub idle
have been captured on her yet — her proof is a Route Battle moment, not a
fighter-mode fight. If Laura's backdrop-sheet re-export slips, Karlach is the
stand-in with zero rework needed.
Close third: Malevola — 22/22, hub idle proven on screen, HellHounds, Dispatch
v1.2, no named defects.

## Evidence table — all 15 exported girls

| Girl | UAL bones in shipped GLB (verified) | In-game proof | Shape keys / morphs | Moveset / abilities | Named defects |
|---|---|---|---|---|---|
| **Laura Matsuda** | **22/22** | Fight clip-driven (screenshot); hub idle; character select | Not recorded per-girl | Fighter entry + moveset (stock archetype templates); only one proven fighting | Backdrop sheet mesh in GLB (cosmetic; clean re-export owed) |
| **Karlach** | **22/22** | Slam on Rosa in Match 1 (Route Battle) | Not recorded per-girl | Fighter entry + moveset; HellHounds leader QB/PG | None named |
| **Malevola** | **22/22** | Hub idle (screenshot) | Not recorded per-girl | Fighter entry + moveset; HellHounds | None named |
| **Marisa** | **22/22** | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (SF6 v1.0) | None named |
| **Menat** | **22/22** | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (SFV) | None named |
| **Female Dark Esau** | **22/22** | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset; fire-ghost demon | Flat shading |
| **Mileena** | 20/22 (ball_l/r only missing) | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (MKX v2.2); HellHounds fanged slot | Partial coverage — needs rename-map re-export |
| **Hsien-Ko** | 18/22 (hands/lowerarms missing) | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (Darkstalkers PM04); dual-skeleton body rig | Partial map + flat shading |
| **Cammy** | 17/22 (spine_02, clavicles, balls missing) | Hub idle (screenshot) — idles mostly use bones she has | Not recorded per-girl | Fighter entry + moveset (SF v2) | Renders untextured white in this build (material defect) |
| **Master Raven** | 12/22 | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (Tekken 7 port) | Missing 2 spine bones in the map |
| **Thrud** | 8/22 | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (God of War) | Big GLB not import-proven on this machine |
| **Tifa Lockhart** | 5/22 | Fighter entry exists as data; clip playback not verified bone-by-bone | ~5,300 shape keys INVENTORIED in source — NOT exported | Fighter entry + moveset (FFVIIR v5); 224 textures on disk | Most UAL tracks cannot move her; re-render queued (grainy/pale) |
| **Bayonetta** | 5/22 | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (v1.1) | Most UAL tracks cannot move her |
| **Lilith (Diablo)** | 5/22 | Fighter entry exists as data; clip playback not verified bone-by-bone | Not recorded per-girl | Fighter entry + moveset (Diablo 4 v2.0); HellHounds | Most UAL tracks cannot move her |
| **Day of the Dead Baker** | 0/22 | Cannot take UAL clips at all | Not recorded per-girl | Fighter entry as data only | 25-bone stylized rig; procedural ragdoll only |

## Why the obvious names do NOT win

- **Tifa** looks best on paper — ~5,300 shape keys in her source file, 224 textures —
  but none of those shape keys are in her exported GLB, and only 5 of 22 UAL bones
  match by name in the game. Showing "all the animations" on her today would move
  almost nothing. She becomes a contender only after the ARP rename-map re-export.
- **Cammy** has hub-idle proof, but she renders untextured white in this build —
  bad as the one face of the showcase.
- **MP Female** is the most able girl in the whole project on the GTA/FiveM side
  (full GTA physics, component outfit slots, hundreds of outfit files), but she is
  not an exported Godot girl and cannot take UAL clips — wrong host for this job.
- **Baker** cannot take any shared clip at all (0/22, stylized rig).

## What the pick unlocks

Put Laura in the hub and run the shelf on her: the 46-clip UAL library today, the
fighter clips, then CMU retargets as they land (2,514 .amc + 112 .asf on disk,
convert .amc/.asf → BVH via vid2anim, retarget onto UAL bone names). No other girl
needs to be touched for the showcase — every set lands on Laura unchanged. The
owed pass that grows the showcase cast: exporter rename-map extension (ARP .twk /
DEF / .x patterns) + re-export for the 8 partial girls, which would bring Tifa,
Bayonetta, Lilith, Thrud, Master Raven, Cammy, Hsien-Ko, and Mileena up to full
22/22 as well.

No repo files were changed. No pushes, no merges.
