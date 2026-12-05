# START HERE — XXXSL Game Disk

This folder is a complete, ready-to-copy FiveM server install for the league.
Copy the whole `GAME_DISK` folder to your PC (for example `C:\SirenLeague\`),
then follow the steps below. Plain words, in order.

## What's in the folder

- `server/` — the FiveM server program itself (official build 38435, txAdmin built in).
- `server-data/` — your server's home: the config file + the `resources/` folder.
  - `resources/[league]/league_core` — roster data (all 146 rows), team-pick screen, 12 teams in their real colors/fonts.
  - `resources/[league]/league_routebattle` — Route Battle 1v1: full match logic (8 reps, swap every 2, first to 5, overtime sudden-death jump balls — draw after 5) + all 87 girls' signature celebrations + the Match 1 data (Atlanta Alphas vs HellHounds).
  - `resources/[league]/league_venue` — empty skeleton for the Rooftop court map. The map files go here later — see `PLACE_FILES_HERE.md` inside it (they're pulled out with OpenIV on this PC, that's why they're not in this folder yet).
  - `resources/oxmysql` — the database bridge. The league runs fine without a database for now; this is wired in for stats/career saving later.
- `addons/kits/` — the first kit texture batch: **Atlanta Alphas home** and **HellHounds home** jerseys + bikini bases (real install-shaped files). `addons/kits/KIT_README.md` explains the batch; each kit folder has its own README with install steps. Short version: the files under each kit's `stream/` folders install as MP Female clothing add-ons (jersey = texture slot `a` for Atlanta Alphas / `b` for HellHounds, bikini base likewise) — they ride along with a girl's ped/clothing pack when it's built, starting with Rosa's.

## Linux server — already staged + boot-tested (2026-12-04)

The boss had the server test done on the league Linux box instead of
waiting for a PC. `server-linux/` (next to this file) holds the
**official Linux FXServer, build 38435** — same build as the Windows
`server/` below — plus a working copy of `server-data/`. First boot
result (full log in `server-linux/RUN_TEST_2026-12-04.log`): the
server **boots, finds all 10 resources, and stops only at the license
key** — `Could not authenticate server license key. The specified key
(cfxk...HERE) does not exist.` In plain words: everything works
except the one line that needs your key. Paste a real key into
`server-linux/server-data/server.cfg` (step 2 below, same line) and
run `cd server-linux/server-data && ../run.sh +exec server.cfg`.
Details: `server-linux/README_LINUX.md`.

## Run steps (on your PC)

1. **Get your free Cfx key:** go to keymaster.fivem.net, sign in, make a key for this server. It's free. (This is the one step that needs your own signed-in browser — the key is tied to your Cfx account.)
2. **Paste the key:** open `server-data/server.cfg`, find the line
   `sv_licenseKey "cfxk_PASTE_YOUR_KEY_HERE"` and put your key between the quotes.
   (The other "CHANGE ME" line is the database password — you can leave it for now; v1 doesn't need the database.)
3. **Start the server:** run `server/FXServer.exe`. First start opens **txAdmin** in your browser — finish its quick setup (it asks you to link the same Cfx account). In txAdmin, point the server data path at this folder's `server-data/` if it asks.
   A healthy start prints lines like `roster loaded: 146 rows` and `signatures loaded: 87 girls`.
4. **Connect:** open FiveM, press **F8**, type `connect localhost:30120`, Enter.
   The team-pick screen opens when you spawn in.
5. **Play a Route Battle:** a second player (or a second client) connects the same way. Both of you pick a girl, then in chat/console: `/rbjoin` on both, then `/rbstart`.
   Winners celebrate with their own signature move after every rep.

## Honest notes

- Girls who don't have a stock GTA ped keep your normal player look until their
  add-on ped pack is built — Rosa's pack is build #1. Picks, teleports, matches,
  and celebrations already treat every girl as herself.
- The Rooftop court map is NOT in this folder yet — its files are extracted from
  the owned MLO pack with OpenIV on this PC (steps are in
  `server-data/resources/[league]/league_venue/PLACE_FILES_HERE.md`). Until then,
  the venue teleport uses the rooftop coordinates from the MLO's own file, and
  matches can be played anywhere flat.
- Kit texture files (team jerseys) ARE in this folder now — see `addons/kits/`
  above. Batch 1 covers Atlanta Alphas home + HellHounds home (jersey + bikini base);
  the placeholder art baked into the master textures is replaced in the
  decal/art pass with real team wordmarks and per-girl names/numbers.
