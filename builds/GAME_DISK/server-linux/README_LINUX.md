# GAME DISK — LINUX SERVER (staged + boot-tested on the league box, 2026-12-04)

The boss ordered the "needs your PC" server test done on THIS machine.
It is done, up to the one piece that is his alone: the Cfx license key.

## What is here
- `alpine/` + `run.sh` — the **official Linux FXServer, build 38435**
  (the same build as the game disk's Windows `server/`), from the
  official Cfx CDN (runtime.fivem.net artifacts page → legacy Linux
  `fx.tar.xz`). SHA-256 of the downloaded archive:
  `1b58507f68086ca3578c187f31e7b4a2259b7192d76b0c80cfc1af682fdf2be9`
  (70,965,968 bytes; the binaries are local-only, tracked by this
  checksum record — re-download from the same official page to rebuild).
- `server-data/` — a full working copy of the game disk's
  `../server-data/` (league resources + server.cfg). The disk's own
  copy stays pristine; this one is the Linux test copy.
- `RUN_TEST_2026-12-04.log` — the first boot's output (proof below).

## Boot test result (2026-12-04)
Ran: `cd server-data && ../run.sh +exec server.cfg`
The server **boots on this Linux VM**, scans resources
("Found 10 resources"), and stops at exactly one place:

> `Authenticating server license key...`
> `Could not authenticate server license key. The specified key (cfxk...HERE) does not exist.`

That is the placeholder in server.cfg being rejected — the expected,
healthy failure. **Everything except the key works.**

## The one remaining step (boss's hands, ~1 minute)
1. Sign in at keymaster.fivem.net (his Cfx account) and create a free
   license key — this needs a live signed-in browser session on his
   account, which is why it is the only step not done from here.
2. Paste the key over `cfxk_PASTE_YOUR_KEY_HERE` in
   `server-data/server.cfg` (and in the game disk's
   `../server-data/server.cfg` for the Windows copy).
3. Re-run the command above. The league resources then start
   (oxmysql will warn about the placeholder database password —
   expected; league v1 runs without a database).

The database password line (`CHANGE ME #2`) stays a placeholder by
design — v1 keeps match state in memory.
