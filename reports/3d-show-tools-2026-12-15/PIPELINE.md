# 3D Show Tools Pipeline — Godot + Blender + Bitmagic + Ludo + GDevelop

Owner direction 2026-12-15: use all of them at once. Pull everything needed
into the repo, connect browser/outside tools, build environment/scene/world
details, then characters in, animated, voices, mouths moving (lip-sync),
blinking, alive movement.

Checked 2026-12-15. No payment made, no account signup submitted.

## The stack, plain

| Tool | Job in the show | Free? | Account | Ownership | Export into repo |
|---|---|---|---|---|---|
| Godot 4.5.1 (also 4.7.2 on disk) | Main engine. Scene, characters, physics, animation, cameras, render/video proof | Free, MIT | None | Ours entirely | Project files + GLB live in repo |
| Blender 5.3.1 + Grease Pencil | Sets/environments, props, storyboard/blocking drawings, character fixes, cloth/hair work | Free, GPL | None | Ours entirely | .blend + GLB export to repo |
| Bitmagic | Spawn-style web 3D builder driven by coding agent; web-playable version of scenes | Playing free; building needs Pro $19.90/mo. Free web Creator exists, GDK creation commands are Pro-only | Account needed to build; exact step below | Game is ours, plain TypeScript in our own repo, sell/ship anywhere incl. Steam/itch. Engine licensed PolyForm Shield: ship games on it, cannot redistribute as engine/SDK. Licence perpetual for version obtained | Own TypeScript repo, single self-contained HTML build, hosted URL optional |
| Ludo.ai | Asset layer: props/characters image-to-3D, auto-rig, preset/prompt animation, sprites, audio/voices | Free trial 30 credits, no card; ~7 textured models or ~5 rigged animated characters. Indie $20/mo, Pro $50/mo (API/MCP/CLI on Pro+) | Free account needed for credits; exact step below | We own outputs on every plan incl. free, commercial use, no attribution/royalty. Catch: terms allow training on inputs, no opt-out described — never upload our source girls/paid packs there | GLB with rig + clips (native Godot/Blender), PNG/JSON sprites |
| GDevelop | No-code event logic, 2D/3D web/mobile builds, quick interactive versions/minigames | Engine/editor free MIT, manual export any platform no account. Free account: 3 cloud projects, 1 desktop + 1 Android cloud build/day, 40 AI credits/mo, logo/watermark stays | No account needed for local/manual export; free account for cloud builds | MIT engine, games can be sold, need not be open source. Pro required only if company revenue/funding over $50k/yr | HTML5 folder, Electron desktop, Cordova Android/iOS projects into repo |

Sources checked Dec 2026: bitmagic.ai/pro, ludo.ai compare pages,
GDevelop pricing/licence summaries. Re-check terms before any payment.

## Local tools verified on this machine

- Godot `~/workspace/tools/godot/Godot_v4.5.1-stable_linux.x86_64`
  (4.5.1.stable) and 4.7.2 build beside it. No install needed.
- Blender `~/workspace/tools/blender-5.3.1-linux-x64/blender` (5.3.1),
  Grease Pencil built in. No install needed.
- ffmpeg present for video proof/captions.
- GDevelop: not installed locally. Feasible free via web editor or Linux
  download; manual HTML5 export needs no account. Install only when a
  GDevelop build is actually scheduled, to keep disk clean.
- No local TTS (piper/espeak) installed; voices route below.

## Account steps still needed (exact, no payment)

1. Ludo.ai free account (30 credits, no card) — sign up, then generate
   only throwaway props/background assets there, download GLB, land in
   repo. Never upload source character packs (training clause).
2. Bitmagic account — free Creator to look around; building with the GDK
   needs Pro $19.90/mo, so that waits on owner's explicit money word.
   Voucher for free Pro time exists if one is ever handed out.
3. GDevelop free account only if cloud builds wanted; local/manual
   export works with no account at all.

Agent-click Google sign-in where a saved login fits; no password cards.

## How a scene gets built (all tools at once)

1. World/set: Blender + Grease Pencil blockout and detail, repo assets
   first, export GLB to Godot scene in repo.
2. Props/gaps: Ludo free credits for background props only, GLB into
   repo with source/licence note; own-pack and 2K parts still first for
   anything a character wears/touches.
3. Characters: Sports League + physics playground models, source
   hair/outfits first, no hand-tooled clothes, actual 2K parts fitted
   per body only if source has none. No Quaternius/KayKit/Tripo statues.
4. Alive layer in Godot (every character, every scene):
   - Blink: eyelid morph/bone loop, randomized 2–6 s, both eyes.
   - Breathing/idle sway, weight shift, look-at target switching.
   - Lip-sync: viseme morphs driven from voice track timing
     (mouth shapes per phoneme class), jaw bone fallback where no
     viseme morphs exist; check by eye on video, never stills.
   - Hair/cloth/body physics collision, grounded feet, no phasing.
5. Voices: script lines recorded/generated per character, timed
   caption + viseme track from same audio; burned-in captions one
   line at a time.
6. Web/interactive twin: Bitmagic (once Pro approved) or GDevelop
   free export for a playable browser version of the set; Godot
   remains master for the show itself.
7. Proof: free in-engine video every time movement/physics/talking
   is claimed. Land in repo main verified, local copies swept.

## Ownership summary

Godot/Blender/GDevelop: ours, open licences, no grab.
Ludo: outputs ours incl. free; inputs may train their models, so
inputs stay disposable.
Bitmagic: game ours and shippable anywhere; engine licensed, not
redistributable as an engine; building costs Pro money, owner call.
