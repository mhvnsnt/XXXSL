# DAZ Route 2 — Phone Browser Step Sheet (Genesis 8 Starter Essentials)

Status: PREPARED, NOT STARTED (Dec 9, 2026). This is the backup route for the two
Genesis 8 core files. It runs only when the user is present with his phone, because
the whole point is one stable connection from one device, start to finish.

## Why this route exists

- The game VM's internet connection changes its address between connections, and
  the file hosts DAZ uses bind a download link to the address that asked for it.
  That is why the mirror downloads kept failing with "No file" / "Wrong IP".
- DAZ's web sign-in human-check (Cloudflare Turnstile) never completes in the
  cloud browsers the agents use.
- A phone browser has neither problem: one device, one steady connection, and a
  real person tapping the check if it appears.

## What we need (nothing else)

Product: **Genesis 8 Starter Essentials**, DAZ SKU **42071**. Seven of its nine
files are already in the repo. The two missing core files are:

1. `IM00042071-01_Genesis8FemaleStarterEssentials.zip` (~476 MB) — contains
   `Genesis8Female.dsf`, the base figure Eirie and the other Genesis 8 girls
   are built on.
2. `IM00042071-02_Genesis8MaleStarterEssentials.zip` (~501 MB)

## Steps (on the user's phone, in one sitting)

1. Open the phone's regular browser and go to **daz3d.com**.
2. Sign in to the user's DAZ account (the Google route, the same account that
   owns the product library — the account that already "bought" the free
   Starter Essentials). If the "Verify you are human" box appears, the user
   taps it himself; on his own phone it goes through.
3. Open **My Account → Product Library** (menu item "Product Library").
4. Find **Genesis 8 Starter Essentials** in the library list and open it.
5. Download `IM00042071-01_Genesis8FemaleStarterEssentials.zip` first (the
   female core is the one the builds are waiting on), then
   `IM00042071-02_Genesis8MaleStarterEssentials.zip`. Let each download finish
   completely before starting the next; do not switch networks mid-download.
6. Hand the files to this machine: the user tells the agent in chat when both
   downloads are done, and the agent arranges the transfer off the phone
   (device link / Drive / cable — agent's job, not the user's).
7. Agent verifies on arrival: open the -01 zip and confirm
   `data/DAZ 3D/Genesis/Base/Genesis8Female.dsf` is inside, check both file
   sizes against the library listing, compute SHA-256.
8. Agent lands both zips in the repo on main in chunks with a manifest and
   SHA-256 (repo-not-cloud rule), posts the landing to AGENT_COMMS.md, and the
   Eirie / Genesis 8 build pass fires from the landed copies.

## Do not

- Do not buy anything. The Starter Essentials are already owned (free claim).
- Do not start this route until the user says he is present and ready — a
  half-finished phone download on a changing network recreates the same
  failure this route exists to avoid.
- Do not run this route in parallel with Route 1 (the DIM pull on the other
  crew's machine). First route to land verified files wins; the other stops.
