# league_contact — Route Battle contact (tackles + Lift Slams)

Step 2 of the build chain. This is the physics heart that replaces the
F7/F8 manual outcome keys: reps in Route Battle are now decided by real
contact, judged by the girls' roster stats.

## How a rep resolves now

1. The **defender's client** watches the runner. Inside **3.0 m** a
   prompt shows: **press G** (the trick input — rebindable in FiveM's
   keybind settings).
2. At the press, her client **measures the moment** — distance,
   closing speed, approach angle — and sends the measurements to the
   server. The client never decides anything.
3. The **server judges** with the rule from STATS_SYSTEM.md
   (`shared/contest.lua`, pure math, headlessly tested):
   - **Tackle vs the runner's Break-tackle** decides if she goes down
     at all. Fail it and the tackle is **BROKEN** — the runner scores.
   - If she goes down, **Grapple vs the runner's Mass** decides the
     finish, exactly as written in STATS_SYSTEM.md: Grapple *beats*
     Mass → **CLEAN SLAM**; otherwise the slam collapses into a
     **DRAG-DOWN**. Both are stops — the slam is worth more crowd
     value (3 vs 1; a broken tackle gives the runner a 2).
   - **Timing is distance at the press**: ≤1.5 m is the pocket
     (perfect, +12), ≤2.2 m is good (+6), a reach at the edge gets +0.
     Closing speed adds −6…+10. Pressing when she is already past you
     (angle > 120°) is a **WHIFF** — no contest, the rep stays live,
     up to 3 attempts per rep.
4. The server hands the verdict to the **right player's client**
   (defender for a stop, attacker for a score), which files it through
   **league_routebattle's ReportOutcome export**. Routebattle's state
   machine re-checks the role and stays the only scorekeeper.
5. Safety net: a live rep with **no resolved contact in 12 s** is
   ruled "ran free" — the runner scores. Reps cannot hang now that the
   manual keys are off.

Pressing G out of range whiffs locally (brief stumble, nothing sent) —
mistimed hit-sticks cost the defender her footing, SLF-style.

## The slam in v1 (and the upgrade path)

**v1 is FiveM-native, no custom clips:**
- Defender: turns to the runner and plays a stock grab animation
  (`anim@heists@ornate_bank@grab_cash / grab`).
- Runner: **her own client ragdolls her ped with a real physics
  impulse** (`SetPedToRagdoll` + `ApplyForceToEntity`) — up and across
  for a clean slam (1.5 s down), low and heavy for a drag-down
  (0.9 s). The body genuinely goes down; there is no canned fall.
- Broken tackle / whiff: the defender stumbles (stock face-palm clip +
  a brief move-rate dip).

**Upgrade path (named, in order):**
1. **Paired retargeted clips** — the wh-mocap-viewer throw pairs
   (King's Winding Nut / Suplex paired thrower+victim tracks) and CMU
   library clips, retargeted onto the locked league skeleton
   (`builds/league_skeleton/SKELETON_MASTER.md`), shipped as `.ycd`
   in the CustomAnims pack. When a pair lands, it replaces the grab +
   ragdoll: play the thrower clip on the defender and the synced
   victim clip on the runner (synchronized-scene start so both bodies
   move as one), keeping the ragdoll impulse as the landing settle.
2. **Per-girl signature finishers** — SIGNATURE_MOVES.md physics
   variations ride on top the same way celebrations do today.
3. **Server-side position checks** — v1 trusts the defender client's
   measurements (roles, rep, stats and sanity ranges are all
   server-validated; the raw measurements are not). Hardening: the
   server cross-checks both peds' network positions before judging.

## Tuning values — OURS by design (not SLF's)

The SLF teardown (`SLF_MECHANICS_FULL.md`) has landed and this resource
was tuned against its IMPLEMENTATION MAP. What the teardown could give
us, it gave: the **hit force meter** is real SLF behaviour (DOCUMENTED,
0.1.2) and is implemented — the winning margin of each contact is
surfaced on the routebattle HUD as HIT FORCE (BREAK FORCE when the
runner wins). The Route Battle overtime change lives in
league_routebattle.

For the numbers below, the teardown's verdict is **UNKNOWN**: SLF has
never published its tackle force thresholds, dive-tackle range, or
grapple windows (teardown §2, §3, §9). There are no SLF values to copy,
so these stand as **our own design values** — not placeholders awaiting
an SLF number that does not exist in public, and not SLF's numbers.
Tune them for feel; don't cite them as SLF's.

- Contact range **3.0 m** and the timing bands (**1.5 m perfect /
  2.2 m good**) with bonuses **+12 / +6 / +0** — our hit-stick window
  (SLF's hit-stick input and risk profile: UNKNOWN)
- Closing-speed bonus curve **(closing − 3.0) × 1.5, clamped −6…+10**
- Whiff angle **120°**, attempt budget **3/rep**, rep window **12 s**
- Dive-tackle reach: a diving defender's press is measured the same way
  as any press, so the dive's effective range is the same 3.0 m
  (SLF's dive range: UNKNOWN)
- Slam/drag-down ragdoll forces and durations in `config.lua`

The Grapple-vs-Mass and Tackle-vs-Break-tackle structure itself is
ours (STATS_SYSTEM.md), as it always was. What IS SLF's, at the
principle level (DOCUMENTED): bigger bodies hit harder and lighter
ones get away — mass and closing speed are the force inputs, and that
is exactly what the margins are built from.

## Files

| File | Job |
|---|---|
| `config.lua` | Ranges, trick key, fallback toggle notes, v1 anim/force picks, league-average default stats |
| `shared/contest.lua` | The pure contest math (server + headless test share it) |
| `server/main.lua` | Stats loading, attempt validation, judging, report instruction, rep safety net |
| `client/main.lua` | Contact watch, trick input, measurement, verdict playback |
| `data/stats.json` | The 36 Match 1 girls' stat lines (from STAT_LINES.md via match_001.json; provisional) |

Headless test: `lua5.4 builds/fivem_league_v1/tests/test_contact_contest.lua`
— 9 stat matchups (Brick vs a light runner, a light defender vs
Karlach, even matchups both ways, a whiff), all passing.
