# Super Bash Folds — wiring assessment (2026-12-04)

Source: `from_repos/super-bash-folds/` (MIT). A browser platform fighter
(TypeScript/Vite) with grabs and throws as core moves; fighters ship as data
packs (one `fighter.json` + sprite atlases per fighter). The 2026-12-04
processing sweep proved it boots standalone with zero page errors
(`builds/processing_sweep/shots/super-bash-folds.png`).

## What is wired into this project

**Its data, not its runtime.** A browser/TypeScript game cannot execute
inside Godot, so — same treatment as the other different-stack pulls — the
wireable layer is the part that is stack-independent:

- `data/backend_roster.json` — all **14 stock fighters** parsed out of the
  source packs' own `fighter.json` files (id, display name, kind, archetype,
  playstyle), each registered `role: "reference"` in the back end
  (see `backend/stock_characters_backend.json`).
- `data/fighter.schema.json` — the game's own fighter-pack schema, copied
  verbatim from the source clone. This is the creator-format reference: a
  fighter as pure data (identity, gameplay numbers, animation roles) is the
  same shape as our roster-as-data layer, and the model for any future
  choosable-extra packs.

The load test parses both files as the wiring proof.

## What is not wired, and why

- **The game runtime** (TypeScript/Vite, canvas/WebGL sprite-atlas fighter):
  different stack. It stays a standalone-proven pull and a design donor —
  its grab/throw vocabulary and its 50-animation-role contract per fighter
  (direct / adapted / author-required, per its `OPEN_ROSTER.md`) are the
  design takeaways for a future arena/brawl side mode.
- **The sprite atlases** (~97 MB of WebP): they belong to the standalone
  game; only the pack metadata is registered here. If a brawl mode is ever
  built in Godot, the 3D packs' sources (KayKit, Quaternius — both CC0)
  are the same assets our animation shelf already builds on.

License: game code MIT (LICENSE copied with the source clone); the fighter
packs are CC0 1.0 prototypes per each pack's own PROVENANCE.json.
