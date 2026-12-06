# Clean Alpha Versions — all XXXSL logos made so far (Dec 6, 2026)

Rule from Marquis, Dec 6, 2026: all logos being made must have clean alpha versions,
transparent background, no square crop / box around them when used.

Method: rembg (u2net, free, local — no paid API), run in ~/workspace/.venv-rembg,
background removed, trimmed to the logo content with an 8px pad. Original colour
versions untouched. Every alpha PNG was visually checked on a checkerboard:
edges clean, no white halo, no missing petals / ears / text, text readable.

## Result: 15 unique logos, ALL DONE — 0 NEEDS REDO

### Florida Fighters (5)
- florida-fighters-default-logo-alpha.png — DONE (note: original still carries the
  extra "WOMEN'S / 20 15 / SPORTS TEAM" text — that is in the original, not an alpha fault)
- florida-fighters-alternate-1-circular-alpha.png — DONE
- florida-fighters-alternate-2-shield-alpha.png — DONE
- florida-fighters-alternate-pixel-fighter-alpha.png — DONE
- media-generation-florida-fighters-retro-pixel-d-0-55a36eb7-b96f-477d-9d1b-12490df4b28b-alpha.png — DONE (pixel dragon, retro reference)

### Beach Queens (5)
- beach-queens/beach-queens-default-original-logo-alpha.png — DONE (beach white / aqua / coral)
- beach-queens/beach-queens-main-logo-alpha.png — DONE (#2 pastel orange)
- beach-queens/beach-queens-alternate-logo-alpha.png — DONE (night, #3 pastel pink)
- beach-queens/beach-queens-retro-shield-alpha.png — DONE (sunset shield, #2)
- beach-queens/beach-queens-alternate-circle-alpha.png — DONE (circle, wave+palm, #3)

### Hibiscus flat recolors (3)
- hibiscus-default-pastel-orange-dots-alpha.png — DONE (#2, DEFAULT)
- hibiscus-alternate-pastel-pink-dots-alpha.png — DONE (#3, ALTERNATE)
- media-generation-hibiscus-pastel-purple-orange-0-362fb09c-b1f0-4eaa-9b50-c1a42c7f3808-alpha.png — DONE (#1 bright orange, not selected)

### Beverly Hills Bunnies (1)
- media-generation-beverly-hills-bunnies-logo-0-86e57e96-51a3-41a1-bd0f-580150328881-alpha.png — DONE

### Dead or Alive Squad original generative (1, superseded)
- media-generation-dead-or-alive-squad-logo-0-cad108ac-2f4d-4337-9d85-dea9fb435935-alpha.png — DONE
  (Alpha is faithful to the original — it still says DEAD OR ALIVE SQUAD.
  Use the Beach Queens versions instead; this one is kept for the record.)

## Duplicate filenames
Every duplicate copy of a logo (same image, different filename, e.g. the
media-generation-* originals vs the canonical florida-fighters-*/beach-queens-*
copies) also has its own -alpha.png next to it — 27 alpha files in total for
28 source images. The one source without an alpha is hibiscus-original.jpg,
which is the red Etsy reference photo, not a logo — correctly excluded.

## What to do next
- Nothing needs a redo for alpha purposes. If Marquis wants a cleaner Florida
  default, regenerate that logo without the "WOMEN'S / 20 15 / SPORTS TEAM"
  text first, then re-run its alpha (same rembg script: /tmp/alpha_batch.py,
  venv at ~/workspace/.venv-rembg).
- New logos made later: run the same rembg pass and save as <name>-alpha.png
  next to the original before calling them done.
