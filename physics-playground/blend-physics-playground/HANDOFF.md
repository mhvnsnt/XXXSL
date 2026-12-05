# HANDOFF — blend-physics-playground

**Last updated: 2026-11-22 (America/New_York).**
**Repo:** `mhvnsnt/blend-physics-playground` (PRIVATE), default branch `main`.
**Purpose of this file:** any agent that picks up work here reads this FIRST, then the linked docs. It states what we've done, where we're at, and what we're working toward — so the owner can say "go to this repo, pick up the work" and you just know. Update this file in the same PR whenever the state changes (add, don't delete).

## 1. What this repo is

The Blend physics playground — experiments and demos with Blender physics simulations. Pose, play, and practice Blender physics on your own `.blend` models. Built for the Scarlett model in TeraBox; works with any rigged character.

At ~38.7 MB it holds the working kit: `addons/wiggle_2_ultimate.py` (Wiggle 2 jiggle-bone addon — spring physics per bone; install once via Edit > Preferences > Add-ons > Install from Disk), `addons/SOURCE.md` (where every tool came from + licences), `examples/`, `practice/`, `scenes/`, `scripts/`, `tools/`, `terabox/`, `docs/`. This is where the jiggle/physics work for the digital-humans programme gets practiced before it lands on a real model.

## 2. Where we're at

### DONE
- **Playground in place:** Wiggle 2 addon, source register, examples, practice scenes, scripts, tools — the kit for practicing Blender physics on rigged characters.
- **NO-DATA-LOSS rules merged (2026-10-14, PR #9):** docs adding no-data-loss rules + a deletion guard, linked from the agent docs (commit `86bb99f`, merge `59bc505`).
- **Working method stated (2026-10-27, commit `aaa118e`):** `WORKING-METHOD.md` at root.
- **Last push 2026-11-20** (repo metadata; no new content commits after Oct 27 — the push reflects repo-level activity).

### IN PROGRESS
- **Three open PRs:** PR #12 — "Docs: pre-made parts first rule" (2026-11-20, `docs/premade-parts-first`); PR #11 — "Docs: sourcing rule" (2026-11-19, `docs/sourcing-rule`); PR #10 — "ANTI-CLOBBER LAWS (owner 2026-10-17 — the DXMMII 54k-file wipe)" (`anti-clobber-laws`). Next step: a merge/close call on #10, #11, #12.
- **Scarlett physics work — state not recorded here.** The playground was built for the Scarlett model in TeraBox; whether her physics are proven, and what the next experiment is, is not stated in the repo state read 2026-11-22. The practice scenes and docs are the record — read them before assuming progress.

### BLOCKED
- **Nothing recorded as blocked in the repo state read 2026-11-22.** No blocked item is named in this repo. The open PRs are awaiting a merge/close decision, not unblocked work.

## 3. What we're working toward

**The goal:** physics that feel real on the owner's models — jiggle, spring, soft-body — practiced here until proven, then landed on the real characters (Scarlett first, then the rest). The playground is the proving ground, not the product.

**The bar (owner):** NO-DOWNGRADE / TOPOLOGY-FLOOR — topology is the floor, nothing decimated/proxied/stripped; best free jiggle first (Wiggle 2 and the rest) + build our own, on every model natively. REALISM bar: the physics must be seen working on the model with the owner's eyes — titties/asses jiggle, they run and dance — not described in a doc.

**In order:** (1) resolve the three open PRs (#10, #11, #12 — merge or close); (2) next physics experiment per the owner's call (Scarlett first); (3) proven physics land on the real models in their repos, not here.

## 4. Standing rules that apply here

- **Branch → PR → merge, always.** Never push to main directly. Add-only, zero-conflict PRs, no force pushes.
- **Checkpoint-and-save law:** CHECKPOINT.md first, update after every step; the repo is the save; resume, never restart.
- **No-temp-storage law:** nothing in /tmp or any wipeable location, ever. Everything goes straight into the repo or a durable folder the second it exists.
- **NO-DATA-LOSS + deletion guard (merged PR #9):** nothing is deleted from this repo without the guard's process.
- **Anti-clobber law (owner 2026-10-17, the DXMMII 54k-file wipe):** do not clobber other lanes' work. Add, don't overwrite. (Open as PR #10.)
- **Real-source-only:** every part comes from the actual source code and files, wired up fully. No hand-tooled lookalikes. Tool sources + licences are recorded in `addons/SOURCE.md` — keep that record current.
- **No-gaps / solve-it law:** a gap or block is never the end of the work — route-switch until it's done or every reasonable route is exhausted with exact errors recorded.
- **Never-delete-game-files / store-verify-clear:** game files and model source are NEVER auto-deleted; they leave local disk only after verified 100% on GitHub OR TeraBox with retrievability proven. (The Scarlett model lives in TeraBox — this repo holds the practice kit, not her source.)

## 5. Key files and paths

| What | Where |
|---|---|
| Playground overview (start here) | `README.md` |
| Wiggle 2 jiggle-bone addon | `addons/wiggle_2_ultimate.py` |
| Tool sources + licences | `addons/SOURCE.md` |
| Examples / practice / scenes | `examples/`, `practice/`, `scenes/` |
| Scripts / tools | `scripts/`, `tools/` |
| TeraBox notes | `terabox/` |
| Agent notes / working method | `AGENTS.md`, `WORKING-METHOD.md` |
| Docs | `docs/` |
| Licence | `LICENSE` |
| Open PRs | #10 (anti-clobber laws), #11 (sourcing rule), #12 (pre-made parts first rule) |
| Merged PR | #9 (no-data-loss rules + deletion guard, 2026-10-14) |

There are no releases in this repo. The Scarlett model itself lives in TeraBox, not here.

## 6. Open decisions needing the owner

- **Merge or close PRs #10, #11, #12?** #11/#12 are the docs-rule PRs; #10 is the anti-clobber law branch. Merging locks the rules in; leaving them open leaves the repo without the written rules. His call — lanes do not decide merges.
- **Next physics experiment / next model?** Scarlett was the build target; what comes after her, and in what order, is his call.
- **No other owner decision is recorded as open in this repo's state.**

## 7. How to pick up

1. Read this HANDOFF.md first, then `README.md`, `AGENTS.md`, and `addons/SOURCE.md`.
2. Check the three open PRs (#10, #11, #12) — leave them alone unless told to merge/close.
3. Practice here, land on the real models there. Proven physics go to the model's repo; this repo stays the playground.
4. Never delete anything here without the deletion-guard process (merged PR #9).
5. Resume from the stated next step — never restart, never re-derive finished work.
6. Land work branch → PR → merge, add-only. Update this HANDOFF.md in the same PR when the state changes. Prove physics with seen renders, not descriptions.
