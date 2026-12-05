# SIREN LEAGUE — FiveM LEAGUE PACK v1 — INSTALL

Plain words, start to finish. This pack is the first runnable league:
team pick with the real roster, the real team colours, a teleport to the
rooftop venue, and a working Route Battle 1v1 mode with scoring, role
swaps, overtime, and the winner's signature celebration.

You need: a PC with **GTA V (Legacy edition)** and the **FiveM client**
installed, and about 15 minutes.

---

## 1. Get your free server license key

1. Go to **keymaster.fivem.net** and sign in (free Cfx.re account).
2. Register a server, copy the key (it starts with `cfxk_`).
3. Keep it handy — it goes into `server.cfg` in step 4.

## 2. Unzip the server program

1. Unzip `downloads/tools/FiveM_server_windows_38435_server.zip`
   (already in the project) to **`C:\FXServer\`** — you should end up
   with `C:\FXServer\FXServer.exe`. txAdmin (the server control panel)
   is built into this download.
2. Double-click **`FXServer.exe`** once. A console opens and txAdmin
   starts; it shows a web address (usually `http://localhost:40120`).
3. Open that address in your browser, make your txAdmin admin account,
   and pick **Popular Recipe → CFX Default**. That builds your
   **server-data** folder (it has `resources\` and a `server.cfg`
   inside). Remember where it put it — call it `<server-data>` below.
4. Close FXServer for now.

## 3. Drop in the league pack

1. From this pack, copy the whole **`resources\[league]`** folder into
   **`<server-data>\resources\`** so you have:
   `<server-data>\resources\[league]\league_core\`,
   `...\league_routebattle\`, `...\league_contact\`, `...\league_venue\`,
   `...\rosa_ped\`.
2. Copy this pack's **`server.cfg`** into **`<server-data>\`**,
   replacing the recipe's one (keep a copy of theirs if you like).
3. **oxmysql** (the database bridge): unzip
   `downloads/tools/oxmysql_v2.14.4.zip` into
   **`<server-data>\resources\oxmysql\`** — the folder must be named
   exactly `oxmysql` and hold `fxmanifest.lua` at its top level.
   (v1 does not need the database running to play — see step 5.)

## 4. Put your key in

Open `<server-data>\server.cfg` in Notepad and replace
`cfxk_PASTE_YOUR_KEY_HERE` with your real key from step 1. Save.

## 5. (Optional, later) The database

Skip this for your first matches — v1 keeps scores in memory and
forgets them when the server stops. When stats saving lands: install
MariaDB (or XAMPP), create a database named `siren_league`, and set the
password in the `mysql_connection_string` line of `server.cfg` to match.

## 6. (Optional, later) The rooftop court building

The pack teleports players to the Eclipse Tower roof today — the stock
roof, no court lines yet. To stream the real rooftop court MLO
(already downloaded in the project), follow
`resources\[league]\league_venue\PLACE_FILES_HERE.md` — it is a
10-minute OpenIV job using the **LEGACY** pair from
`downloads\MLO_Rooftop_Eclipse_Tower.zip`, then uncomment two lines.

## 7. Start the server

Run **`FXServer.exe`** again (or press Start in txAdmin). In the console
you should see, in order:

```
[league_core] roster loaded: 146 rows across 8 roster teams
[league_routebattle] signatures loaded: 87 girls
[league_contact] stats loaded: 36 girls (others use Config.DefaultStats)
[league_contact] live — contact judging on, reporting through league_routebattle
```

If those lines appear, the league is live.

## 8. Play a Route Battle

1. Start the **FiveM client**, press **F8**, type
   `connect localhost:30120`, Enter. (A second player on another PC
   uses your PC's network address instead of `localhost`.)
2. On spawn, the **team-pick screen opens by itself** (later: **F6** or
   `/teampick`). Pick a team, pick a girl, **CONFIRM PICK**.
   - If her model is a stock GTA ped (the 7 Atlanta Alphas stock girls), you
     *become* her on the spot. Other girls keep your normal look until
     their add-on ped packs are built — Rosa's pack is build #1.
   - You land on the Eclipse Tower roof, the league venue.
3. Both players run **`/rbjoin`**, then either runs **`/rbstart`**.
4. The HUD shows the rep, who's on offense, and the score.
   **8 reps, roles swap every 2 reps, first to 5 wins.** Tied after 8?
   Overtime — sudden-death jump balls: the first girl to win one (catch
   or stop) takes the match; 5 jump balls with no winner and it's a draw.
5. Ending a rep — **real contact now** (the `league_contact` resource):
   - The **defender** closes on the runner. Inside about 3 metres a
     prompt appears: **press G** to attempt the hit (rebindable in
     FiveM's keybind settings).
   - The server judges the hit from the girls' real stats: her Tackle
     vs the runner's Break-tackle decides if she goes down; her
     **Grapple vs the runner's Mass** decides if it's a **clean Lift
     Slam** or a **drag-down**. Pressing in the pocket (close, with
     pace) hits harder; reaching late or whiffing as she passes costs
     the defender her footing. A broken tackle = the runner scores.
   - If nobody makes contact for 12 seconds, the runner is ruled to
     have run free and scores the rep.
   - The old **F7/F8 test keys are OFF** now that contact is live.
     Fallback: stop `league_contact` (remove its `ensure` line) and
     set `ManualOutcomeKeys = true` in `league_routebattle/config.lua`
     to run a match on the keys instead. Never run both at once.
6. Every score plays the scorer's **signature touchdown dance slot**
   (her real move from SIGNATURE_MOVES.md — today it plays through
   GTA's own celebration animations; her own retargeted clip drops into
   `Config.AnimMap` in league_routebattle when it's built). The match
   winner gets the big banner + her signature as the winner.
7. **`/rbreset`** for a rematch. **`/rbball`** puts the game's basketball
   prop in your hand (carried-ball starting point).

## 9. When Rosa's ped pack is built

Rosa's add-on ped (START_THE_GAME.md milestone 1) drops in as its own
resource folder next to these, one more `ensure` line in `server.cfg`,
and her name gets added to the model-swap list. Nothing else changes —
the roster, picks, and Route Battle already know who she is.

---

### What's real in v1 vs. what's an integration point

**Real and working as written:** roster loading (146 rows), team pick
with validation (GAP slots can't be picked, forming teams refuse
politely), stock-ped model swap, venue teleport, the full Route Battle
state machine (reps, swaps, first-to-5, overtime, forfeit), signature
celebration triggering with all 87 girls' real move ids, HUD, and
**contact judging** (`league_contact`: stat-judged tackles and Lift
Slams with ragdoll falls, reporting through routebattle's export —
the F7/F8 keys are now just a fallback toggle).

**Integration points (marked in the code where they live):** the ball
prop / catch side of a rep (the outcome export it will call is the
same one league_contact uses), per-girl custom celebration clips
(`Config.AnimMap`), paired retargeted slam clips (league_contact
README has the upgrade path), the streamed court building (step 6),
database saving (step 5), and add-on ped packs (step 9).
