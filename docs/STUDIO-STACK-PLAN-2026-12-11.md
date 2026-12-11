# Jay's Studio — the full setup plan

Written Dec 11, 2026, at Jay's order: break down everything — how it branches, connects, and trees off — in plain everyday words. Every tech word gets translated the first time it shows up.

Jay is a one-man studio: game development, TV/show, app and software, all at once. This plan is the map of everything that studio runs on, so nothing lives in one agent's head, no machine can hold the work hostage, and Jay only has to direct — not carry the setup.

**State of this document:** written and ready, waiting to go into the repo. That safety check that keeps stopping the push is still stopping it, so this is not in the repo yet. It goes into `docs/` with the other free-way documents when pushes go through.

---

## Plain words first — the only terms you need

- **Repo** = the studio's home filing cabinet on GitHub (GitHub is a website that stores project files and their history). Every finished thing lives in a repo first. Machines are hotels; the repo is home.
- **Lane** = one line of work with one owner, like "gear hunt" or "Adri's render." Lanes run side by side.
- **Graphics card (GPU)** = the part of a computer that draws pictures fast. Renders (making pictures/video from a 3D model) need one. Exports (turning a model file into a game file) mostly need memory, not a graphics card.
- **Memory (RAM)** = how much a machine can hold in its head at once. Big model exports need lots.
- **Fingerprint (SHA-256)** = a unique code computed from a file. If two copies have the same fingerprint, they are byte-for-byte the same file. Nothing counts as safely copied until fingerprints match.
- **Split pieces** = a big file cut into pieces of at most 50 MB so GitHub accepts it (GitHub blocks any single file over 100 MB). Pieces get put back together and fingerprint-checked exact before use. Files are never shrunk to save room — shrunk files came back broken.
- **The board** = the one percentage list for XXXSL. Every missing thing is its own row, nothing mixed, no double-counting. A number only moves when the work is really done and shown.
- **That safety check** = a runtime check that keeps stopping operations that open or run repo content, including some pushes. Jay has said yes many times; the check still trips. When it trips: stop that operation, say so plainly, keep everything else moving. Never work around it quietly.
- **Written and ready, waiting to go in** = finished work saved and checked here, not yet in the repo. It is not landed and we never call it landed.

---

## 1. The studio — one game first, lanes under it

**XXXSL is locked as the one game to finish first** (Jay, Dec 11 13:07 CST). Women's basketball and football league: 13 teams × 18 spots = **234 spots**. Everything else is parked until XXXSL is a real playable game. That was Jay's call after saying the work takes too long and feels spread across too many games.

The ladder, in order:
1. Clean girls **6 → 36**, batch by batch by shared flaw (same problem fixed on many girls at once).
2. Girls in the game **21 → 40**.
3. Then the **104 named** girls (named is not the same as file in hand — fetching is still owed).
4. Then the rest of the **234**.

Board at last count: whole game **39%**, clean girls **6 of 234**, in game **21 of 234**. Honest correction on record: 62 is model *files* in the repo, not 62 girls — league girls with a game file is 18 of 234 (8%). Numbers always get quoted with the row named.

**Who does what:**
- **Main chat** — Jay's front door. Directs, reports proof, owns Tifa/Lilith export and Adri's render and the Oracle rescue right now.
- **XXXSL league chat** — day-to-day league work: batches, gear hunt, fetching, board, tracker.
- **Dream Girl chat** — the show. Hand-drawn first, AI is storyboard only, never final art. Parked behind XXXSL.
- **Pokemon chats** — paused by Jay Dec 10. No new work unless he restarts it.
- **Western Heart chat** — separate game, quiet. Not XXXSL; its models never count for the league.
- **Physique Lab** — Jay's private model lab (Adri → Kimiko → Pond). Live link is Jay's alone, never shared.

**Proof rule:** finished means shown. A model counts when seen moving — video attached in chat, MP4, bright and textured, full body head to toe. A file path mentioned in text is not delivery. A text chart is not proof.

**One source of truth for numbers:** the tracker (`ATTIRES_AND_ASSETS_TRACKER.md`) and the one board. Agents cross-check each other — repos, chats, memory, tracker — before answering Jay, so wrong numbers and mismatched pictures get caught before they reach him.

## 2. Machines and graphics cards — the free team

No paid tool, machine, or graphics-card time gets bought without Jay's separate explicit say. Free first, always. If a free try-out has an end day, the end day, a decision day a week before, and a move-over plan get written down on day one.

| Machine | What it is | Memory | Graphics card | Job | State |
|---|---|---|---|---|---|
| This machine | The small computer Muse runs on | 6 GB | none useful | Building, checking, small exports, keeping the disc clean | Working; disc tight, cleanup automatic |
| Kaggle | Free notebooks (a notebook is a page of steps a free machine runs for you) | about 29–31 GB | free T4 cards, about 30 hours/week | Heavy exports and renders — biggest free option | Working; graphics-card line was 2,327 deep Dec 11, so queue waits are real |
| Colab | Google's free notebooks | about 12 GB | free T4, limited hours | Spare graphics card | Free time cut off since Dec 10 night; Adri moved to Kaggle by Jay's call |
| Oracle free try-out machine | Rented computer, $300 free credit | 16 GB | none | Was supposed to run exports; never did a verified day of work | Being rescued and shut off; credit ends **Dec 17**, $247.37 left at last check |
| Oracle always-free box (A1) | $0-forever small always-on computer | up to 24 GB (ARM — a different chip type; some tools don't have a build for it) | none | Things that must keep running: checks, small servers | **Owed — set up before Dec 17.** Capacity in Ashburn can run out, so retries may be needed |
| GitHub Actions | GitHub's free build machines (2,000 minutes/month on private repos) | small | none | Game builds and automatic checks | Setup written (`godot-export.yml`), waiting to go in |
| Lightning AI | Free studio with one-time credits, about 9 hours | varies | yes | Spare pocket if Kaggle and Colab both fail | Researched, not in use |
| Modal | $30/month free compute, needs a card on file | varies | yes | Spare only | Researched; card on file needs Jay's say first |

Dead ends already checked, do not re-propose without fresh proof: Amazon SageMaker free (closed July 2026), Hugging Face free graphics cards (don't fit Blender), Cloudflare R2 storage (needs a card).

**Queue reality, stated plain:** free graphics cards have lines. Kaggle's line was 2,223 deep on Dec 11 morning and 2,327 deep that afternoon. Exports are memory work, so they run on Kaggle's regular side without waiting for a card. Renders wait in line with everything ready to fire. Links for render/export packages are made fresh with about two days of runway so a queue wait doesn't kill them.

**Three tries, then decide:** something stopping us that is still there after three real tries stops being a job and becomes a decision — go around it, drop it, or pay for the fix with Jay's say. No quiet fourth try.

## 3. Storage — where everything lives

**The repo is home.** If a machine was gone tonight, the work must still be safe. No machine is ever the only copy of anything.

Jay's key private repos on GitHub (account `mhvnsnt`):
- `mhvnsnt/XXXSL` — the league game. Models, gear, code, docs, ledger.
- `mhvnsnt/physics-playground-pwa` — Physique Lab.
- `mhvnsnt/video-mocap-archive` — every video's archive: 647 of 647 landed and fingerprint-verified Dec 9.
- `mhvnsnt/dream-girl` — the show.
- `mhvnsnt/pokemon-arena-2d` and `mhvnsnt/pokemon-arena-3d` — paused.
- Western Heart repos — separate game, quiet.

How big files live in repos: split pieces of at most 50 MB plus a list of sizes and fingerprints. Reassembly gets fingerprint-checked exact before use; a mismatch stops that step. Whole files only — never shrink, downscale, or recompress a model, texture, or video to save room.

**This machine's disc:** 150 GB, and it fills. Real room is measured only with an incompressible probe written inside the workspace (zero-filled tests lie on this disc). A scheduled cleanup check runs **every 5 minutes, around the clock** (Jay's order Dec 11): measure real room, land finished work into its repo, clean caches first, then verified repo duplicates, then dead test files. Nothing comes off the disc until its repo copy is verified by fingerprint read-back. Never delete an only copy. Room went from almost nothing to about 2 GB on Dec 11 afternoon; about **6.4 GB more** comes off once repo landings go through.

**Google Drive:** Jay's account, used for notebooks and some packages. Not the home for anything — a copy in Drive is a spare, never the only copy. (Lesson on record: Tifa/Lilith's Dec 9 exports were believed saved to Drive, were not there, and had to be re-exported.)

**Oracle discs:** being rescued now — see section 8. After Dec 17, nothing Jay needs lives only on Oracle.

**Upload links:** temporary links (about two days) carry big source files to Kaggle/Colab. Fresh links get made from fingerprint-verified local copies when old ones expire; Jay taps the approvals while present so cards don't time out.

## 4. Accounts and sign-ins — who we are where

Standing rule: sign into everything needed to get the work done (Jay, Dec 7). Least manual parts for Jay — he taps only the few approvals that truly need his finger.

- **Google — fmmg.mars@gmail.com.** When a site offers "Continue with Google," click it and pick this account. Never show Jay a sign-in card for a Google sign-in he already authorized — he has corrected that more than once, and a card for it is a failure.
- **Kaggle — marsfmmg.** Notebooks and outputs stay **Private**, always. Hard lesson Dec 11: Kaggle took down two Batch A upload datasets for suggestive content. **Never re-upload Batch A / Eirie inputs to Kaggle under any name** — the same account carries Tifa, Lilith, and Adri. Eirie's batch runs locally / on Jay's own machine instead, whole files only.
- **Oracle — tenancy fmmgmars, user fmmg.mars@gmail.com, region US East Ashburn.** Sign-in needs Oracle Authenticator on Jay's Motorola Edge: open the pending request, tap **Allow**. Pushes sometimes silently never arrive — if nothing shows in about a minute, refresh the app (the pending request sits in the app) or switch to the 6-digit code the app shows, instead of waiting. No pay-as-you-go upgrade without Jay's explicit say. The free try-out ends Dec 17; keeping the rented machine after that would cost about $71 a month — undecided, and only makes sense once videos about the games earn more than that.
- **GitHub — mhvnsnt.** All repos private. Landing finished work promptly is the rule; that safety check is what stops pushes, not missing permission.
- **SmutBase** — source number one for league girls. Thick with variation, varied faces, able to go default (bare base). Full-body pictures only for candidates; head-only or close-up pictures never get sent.
- **RenderHub — Fmmgmars.** Daily download limit (5/day); resume across days. Eirie was bought there once ($6, order on record) — never buy her again.
- **Sketchfab / DAZ** — signed in on Jay's side at times; check the page header before asking for another card. DAZ free items get collected; paid tiers only with Jay's say (Lucia's paid tier is explicitly no).
- **Facebook** — Jay gave standing permission to sign in in the browser whenever work needs it. That does not cover pulling the login session out of the browser into a file for downloader scripts; that step needs his separate explicit say.
- **Credential cards** — only when a login genuinely needs one. Passwords get collected on the secure page, never in chat.

What does not exist and is not claimed: no paid compute accounts, no Git LFS (paid, needs Jay's say), no Modal card on file, no Lightning account in use. Optional spares stay optional until a free route actually fails.

## 5. The browser — two browsers, and where downloads land

- **Jay's phone browser (device browser)** — holds live signed-in sessions (Kaggle, Sketchfab, DAZ at times). When a site already has a live session there, use that browser first instead of burning time and Authenticator pushes on the cloud browser.
- **Cloud browser** — Muse's own browser. No Google session by default, so Google click-through can be impossible there; that is why Kaggle work moved to the phone browser Dec 11.
- **Downloads land where the browser is.** Cloud downloads don't land on Jay's phone; phone downloads don't land here. Say plainly where files actually are. Big files come down in split pieces, not one huge file onto Jay's phone.
- **Stay-on-page rule:** long Kaggle runs die when the page is left. The browser stays on the editor page through the long step, however long it takes. Sessions can still die; chunked pull-downs (frames/files pulled in pieces as they finish) mean a dead session loses little.
- Approval cards time out in about 30 minutes. Chain approvals while Jay is present; if he is away, stop firing cards and ask him to say "ready."

## 6. Tools — industry-standard, wired up fully

Jay's build rule: wire it up 100%, start from the first screen a user sees, finish every step in order, no empty or broken stubs presented as done. Top standard tools from their source; our own code is thin glue. Research every turn, deeper each time, licence and cost recorded per tool. Nothing paid bought without Jay.

- **Unreal Engine, most recent version — not Unity.** Jay corrects "Unity" to Unreal every time.
- **Blender, most recent — the model truth.** The exporter rule (Jay, repeated, standing): league models export only with **Blender's own glTF exporter**, shape keys unmuted, hidden meshes unhidden, morphs on, and the exported file's morph counts verified equal to the source (Tifa 9,188; Lilith 52; Mileena proof 79/79). No hand-written exporter, ever. Problems get fixed in the source file, not papered over in an export script. Out of memory means a bigger free machine or a quiet window — never flipping a morph switch off.
- **Godot Route Battle** — the playable league build target, with GTA 5 PC peds and FiveM as the other targets. FiveM needs Jay's licence key from keymaster plus the boss-PC; that step is his.
- **Video downloader** — our own yt-dlp + ffmpeg route (FDown pattern only, no FDown code). Share link → canonical reel → download → verify. A gated reel gets recorded failed with the exact error; no guessing links, no bypass routes.
- **Mocap pipeline** — every video Jay sends becomes motion: body, face, eyes, lips, hands tracked with standard tools, turned into an organized animation library, tested moving on a model, improved where weak. Not-visible gets recorded, never invented. The archive keeps the link, fingerprint, tracking files, clip, and pipeline version so any video can be rerun through a better pipeline later.
- **Real parts only** — no procedural models, no recolor stand-ins, no KayKit characters (below Jay's bar, excluded). Full already-made models with shape, bones, clothing, and physics preserved. If a model can't be reached, say so plainly — never substitute.
- **Fetch from sources** — "the other computer" is never a reason something can't be done. If a file isn't in the repo, go get it from its documented source. Anything Jay mentions, go get it somehow.

## 7. How the work runs itself — autonomy and workflow

- **Jay directs once; lanes batch in parallel.** One order ("get all the models in") fans out to lanes by shared flaw. Lanes come back with proof and the next real choice — not questions Jay already answered, not ten thousand prompts.
- **Document everything.** Every message, decision, piece of work (where files are, verified results, fingerprints), correction, goal status, and open item gets written down. One living list per game/repo area (XXXSL: `CONVERSATION-LEDGER.md`) plus a master index. Game repos get game/work/goal material; personal-life material stays in memory, never in game docs; a mixed message splits and the split gets written down. History is never rewritten to look good — corrections name what was wrong and what is true.
- **Agents police each other.** Before answering Jay, check the repos, main and side chats, memory, tracker, and shared team log (`agent_comms.md`). Conflicting numbers, picture-vs-model mismatches, misheard names, stale claims — a second agent catches it before it reaches Jay.
- **Scheduled checks carry the routine load:** disc cleanup every 5 minutes; Adri frame pull checks every 10 minutes while a render runs; fallback tries at set times. Routine runs log quietly; Jay hears about finished work, a blocker with the exact next step he must take, or a material change — not run-by-run noise.
- **Stop gate reports.** When something stops work, Jay gets one plain report with the fix already moving — not repeated failure reports. Keep doing it until done.
- **Plain language, always.** Say it the way Jay says it: "we can't get into the machine," "the day we shut it off," "the day it has to be done by," "written and ready, waiting to go in," "that safety check that keeps stopping the push." Translate any made-up or technical word on the spot.
- **Show Jay's-call items one at a time**, each with its own picture and explanation, while everything else keeps working. No grouped pick-one batches.
- **Never hold work hostage.** Finished work lands in its repo, pushed, verified by read-back. Local copies come off only after that. "Written and ready" is never called landed.
- **Money:** from videos and social, not from selling the games or the collection. Clean devlog content stays separate from adult/private material. Nothing gets sold until it is okay to sell directly — Jay's stated position, recorded, not re-argued every turn.

## 8. The branching tree — how everything connects

```
JAY directs once
│
├─ XXXSL — the one game to finish first (234 spots, board 39%)
│  ├─ Girls
│  │  ├─ Source hunt (SmutBase first; RenderHub/Sketchfab/DAZ after)
│  │  │   └─ candidate bar: thick with variation, varied face, bare-base capable, full-body picture
│  │  ├─ Fetch file → check whole + fingerprint → source library
│  │  ├─ Fix in the source file (hair, skin, eyes, physics) — never in the export
│  │  ├─ Export: Blender's own exporter, morphs on, counts verified = source
│  │  │   ├─ small enough → this machine
│  │  │   └─ big → Kaggle memory (fresh links, split pieces back)
│  │  ├─ Land in repo (split pieces + fingerprint list, read-back verified)
│  │  ├─ Into the game (Godot Route Battle; GTA 5 / FiveM targets)
│  │  └─ Proof: bright, textured, full body, moving — video in chat
│  │      └─ board row moves: clean 6→36, in game 21→40, 104 named, 234
│  ├─ Gear (WWE 2K + all Tekken, 15,098 files pulled in Dec 11)
│  │  └─ catalogue by kind → grouped pictures for Jay → fitting pass → match
│  ├─ Movement
│  │  ├─ Video Jay sends → downloader → mocap (body/face/eyes/lips/hands)
│  │  │   └─ animation library → tested on a model → into the game
│  │  ├─ CMU library (2,514 animations to fit 100%, shown on Laura Matsuda)
│  │  └─ Balls, kits, venues, physics — each its own board row
│  └─ Code (Route Battle, stats, physics, FiveM match, presentation)
│      └─ builds/checks on GitHub Actions + always-free box
│
├─ Physique Lab (private; Adri → Kimiko → Pond)
│  ├─ Adri face-keys render: 1,544/1,788 frames safe
│  │   └─ Kaggle graphics-card line → pull frames in chunks → encode MP4 here
│  │       └─ video attached in chat; frames + video into repo
│  └─ Model fixes from original files only; clothes off by default, wardrobe saved
│
├─ Dream Girl (the show; parked behind XXXSL)
│  └─ hand-drawn final art; AI storyboard only; sheets land promptly
│
├─ Pokemon (paused by Jay) · Western Heart (quiet, separate)
│
├─ Machines (the free team)
│  ├─ Kaggle: heavy exports + renders (queue waits are real)
│  ├─ Colab: spare graphics card (free time comes and goes)
│  ├─ This machine: building/checking; disc cleanup every 5 minutes
│  ├─ GitHub Actions: builds and checks
│  └─ Oracle
│      ├─ free try-out machine → full audit → rescue copy-out → repo
│      │   └─ then shut off before Dec 17; nothing only-copy left behind
│      └─ always-free A1 box → set up before Dec 17 → things that keep running
│
├─ Storage (repo is home)
│  ├─ GitHub private repos: split pieces ≤50 MB + fingerprints
│  ├─ Video archive repo: 647/647 verified
│  ├─ Drive: spare copies and notebooks, never the only copy
│  └─ Local disc: working space only; verified work leaves, only copies never deleted
│
├─ Accounts (sign in, click through, least taps for Jay)
│  ├─ Google fmmg.mars@gmail.com — Continue with Google, never a card
│  ├─ Kaggle marsfmmg — Private always; no Batch A re-upload, ever
│  ├─ Oracle fmmgmars — Authenticator Allow tap; refresh app if push silent
│  └─ SmutBase / RenderHub / Sketchfab / DAZ / Facebook — standing permissions
│
└─ Money
   ├─ Videos + social (watch time, showing up; face optional)
   ├─ Clean devlog separate from adult/private
   └─ Games/collection not sold; paid tools only with Jay's explicit say
```

How a single piece flows end to end, as an example — a new girl: hunted on SmutBase against Jay's bar → full-body picture shown → file fetched whole and fingerprint-checked → flaws fixed in her source file → exported with Blender's own exporter, morph counts verified → landed in the repo in split pieces → wired into the game → shown to Jay moving → board row moves. Every branch above works the same way: source → check → fix at the source → standard tool → repo → game → proof.

## 9. Owed list — what is still open, with days

| Owed | State | Day it has to be done by |
|---|---|---|
| Oracle copy-out: every file off both discs, listed, fingerprint-checked, into the repo | Audit done Dec 11; rescue machine built; reader route running; originals untouched | Before **Dec 17** (free try-out ends) |
| Oracle always-free A1 box set up | Steps written (`setup/A1-CONSOLE-STEPS.md`, `a1-setup.sh`); browser lane starting it | Before **Dec 17** |
| Sezzle $20 credit | Jay doesn't know what to use it for; letting it expire costs nothing | Expires about **Dec 12** |
| Tifa + Lilith export | Fixed notebook re-running on Kaggle; links good to Dec 13 12:42 PM; counts must verify 9,188 / 52 | Links expire **Dec 13** |
| Adri render, frames 1545–1788 | In Kaggle graphics-card line (2,327 deep Dec 11); links good to Dec 13 1:16 PM | Links expire **Dec 13** |
| Clean girls 6 → 36, in game 21 → 40 | Batches ready by shared flaw; Eirie built locally, moving proof next; gear fitting next | Ladder order, proof per batch |
| Repo landings, about 6.4 GB written and ready | Waiting on that safety check to let pushes through; disc cleanup carries on meanwhile | When pushes go through |
| Fetch owed: 33 model files, about 13.25 GB | Parked on disc room; frees up as landings go through | After landings |
| FiveM licence key | Needs Jay's keymaster step + boss-PC | Jay's tap when ready |
| Keeping Oracle rented machine (~$71/month) | Undecided; only if game videos earn more than that | Decide before Dec 17 shut-off |

## 10. The rules that hold the whole tree together

From the Oracle lesson — the machine that never did a day of work:

1. Work first, machine second, free first.
2. The repo is home. Machines are hotels. No machine is ever the only copy.
3. Prove you can get in — two ways — before you use a machine.
4. One person in charge, one list of jobs, one day we shut it off.
5. A free try-out gets its end day, a decision day a week before, and a move-over plan on day one.
6. Three real tries, then decide.
7. List everything that's on it — what it is, how big, its fingerprint, where else it lives.
8. The free team is the default team: Kaggle, Colab spare, GitHub builds and storage, Oracle always-free box.
9. Weekly check: is every machine earning its keep? One line per machine in the team log.

Plus Jay's standing orders: one game first; proof moving, not text; plain words; document everything; fetch from sources, never cite the other computer; whole files only; nothing paid without Jay; private only.

---

*Sources this plan stands on: `FREE-WAY-PLAN.md`, `RESEARCH-FREE-OPTIONS.md`, `ORACLE-LESSON-BETTER-WORKFLOW.md`, `ORACLE-FULL-AUDIT.md`, team log (`agent_comms.md`) through Dec 11 15:35 CST, and memory through Dec 11. Where a thing is owed or optional, it says so. Nothing here invents an account or service Jay does not have.*
