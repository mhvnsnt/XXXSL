# ANATOMY SWAP REPORT — 2026-12-08

Boss's order (11:01): get versions of the problem girls **with** the anatomy,
delete the versions **without** it. Anatomy-complete bare base is a core
requirement of the game's default; versions without it are dead weight.
Boss correction (11:04): **Lilith (Vana3D) is OFF the delete list** — she
stays; a better Lilith is an upgrade candidate only, his call.

---

## 1. Master Raven — old AD-8 port — REPLACED, DELETED ✅

- **Problem:** Tekken 7 retail port (AD-8 Renders). No nude body at all —
  nothing under the outfits. ND ship-blocked on top.
- **Replacement:** Shinteo "Master Raven for G8F and G8.1F" — already
  downloaded, inspected and landed (commit `fdaddd9`). Complete nude G8F
  base, separate wardrobe; her genital morphs come from the standard DAZ
  G8F gens add-on at port time (the accepted DAZ-girl path, same as the
  replacement standard for this slot).
- **Deletion log (2026-12-08):**
  - Local `~/workspace/xxxsl-acquisition/master-raven/` (264 MB) →
    recoverable trash, id `20261208-170539-127eadc83f864497a11558f76931e3fb`
    (expires 2027-01-07).
  - Local `~/workspace/xxxsl-pieces/master-raven/` (206 MB) → recoverable
    trash, id `20261208-170539-75541ceee2b64a058e41938cc0267f52`.
  - Repo: `binaries-pieces/master-raven/` (manifest + 11 pieces) and
    manifests `models_source_library/manifests/master-raven.json` +
    `master_raven.json` git-rm'd — commit **`b55898f`** on main (pushed,
    clean rebase, no force-push).
  - Ledger: dated strike lines appended to
    `~/workspace/xxxsl-review/signings2/DECISIONS.md`.
- **Current state:** the AD-8 port exists nowhere in the working library or
  the repo (recoverable from trash until 2027-01-07, and from git history).
  Master Raven's live file is the Shinteo version only.
- **Not touched:** game-side wiring data (attire JSON / Godot manifests
  under `builds/`) — that references the character slot, not the deleted
  port's binaries; the wiring lane owns re-pointing it at the Shinteo file.

## 2. Gerudo pack (Savera/Tamira, deadvnytri, CC0) — NO REPLACEMENT FOUND, DELETED ✅

- **Problem:** D0 render proof — the "body" is disconnected patches: upper
  arms, an abdomen/pelvis section, feet. No chest, no thighs, no calves in
  the skin mesh, zero shape keys, no genital geometry or material slot.
  A gens graft cannot fix a body that isn't there.
- **Replacement hunt (this session + the prior ALT_VERSION_HUNT):**
  - Shinteo "Urbosa for G8F" — already landed (`7dbb8fc`). Complete nude
    G8F body, separate BOTW wardrobe. **But her pack contains no genital
    morphs** (file-inspected 2026-12-08: anatomy comes only from the
    separate DAZ G8F gens add-on at port). She is a complete-body Gerudo,
    NOT an anatomy-in-file Gerudo.
  - Sketchfab Urbosa (Hypethehype16/Hakirya) — retail BOTW game port,
    17.1k tris, no nude body. Rejected (same failure class as the AD-8 port).
  - Sketchfab Riju (Hakirya) — retail port, same rejection. SammyCAnimations
    Urbosa/Riju — clothed fan sculpts, no nude base or rig evidence.
  - Xalas Urbosa, Tarsis Urbosa — Patreon-gated (paid; Tarsis is a print
    sculpt line). Peach Figure Urbosa — print STL. GTA ped — background only.
  - SmutBase/Open3DLab/SFMLab/DeviantArt — no other free Gerudo/Urbosa/Riju
    Blender release with a nude-anatomy claim surfaced in any search pass.
  - **Verdict: NONE FOUND** — no free Gerudo version with a complete body
    **and** genital anatomy in the file exists in the sources covered.
- **Deletion log (2026-12-08):** executed anyway, per the boss's explicit
  rule (the patch body is exactly the "invisible parts" case he named).
  - Local `~/workspace/xxxsl-acquisition/gerudo-pack/` (28 MB) →
    recoverable trash, id `20261208-170539-8ebdd078c52b46ad82a4cc7644fd47a0`.
  - Local `~/workspace/xxxsl-pieces/gerudo-pack/` (28 MB) → recoverable
    trash, id `20261208-170539-46ade91125a44e25a628f36d1f5f5bf1`.
  - Repo: `binaries-pieces/gerudo-pack/` (manifest + 2 pieces) and
    manifests `gerudo-pack.json` + `gerudo.json` git-rm'd — commit
    **`b55898f`** on main (same commit as Raven).
  - Ledger: dated lines in DECISIONS.md.
- **Current state:** Gerudo slot is a **GAP**. The only Gerudo body in the
  library is Shinteo's Urbosa (complete body, gens-at-port path). The hunts
  keep working the slot; any future Gerudo candidate must prove anatomy at
  file level before presentation, per the standing rule.

## 3. Lilith (Vana3D) — OFF THE DELETE LIST, KEPT ✅ / upgrade hunt open

- **Boss correction (11:04):** "This version is good, it does not need
  deleting." The Vana3D Lilith (complete body, smooth pelvis, anatomy
  absent) **stays exactly as she is** — repo `binaries-pieces/lilith/` +
  `lilith-textures/`, local `~/workspace/xxxsl-acquisition/lilith/`, all
  untouched. Nothing was deleted, nothing was moved.
- **Upgrade hunt (present-only, never auto-swap):**
  - Sole live lead: **Plague of Humanity, "Lilith (Diablo 4) REWORK"** —
    SmutBase project 37204, free, already Batch D item 3 in
    `fetch-queues/SMUTBASE_BATCH_D.md`. His line is NSFW reworks, so an
    anatomy-complete body is plausible — **but unproven**: a listing claim
    is not proof, and the standard is a file-level layer/anatomy dump.
  - **Blocker for this lane (browser requirement for the parent):** the
    REWORK archives (Lilith-REWORK_model.rar + toe-claws.rar, ~743 MB per
    the existing `lilith_rework.json` manifest) are **not on this
    machine**, and SmutBase is unreachable from this subagent's tools
    (domain blocked for text fetch; downloads on that network have only
    ever landed via the live signed-in browser route). The pull must be
    run by a browser-capable lane: SmutBase project 37204 → download both
    archives → extract → Blender layer dump (body objects, genital
    geometry/material slots, shape keys) → verdict.
  - Other makers checked: Sketchfab Liliths (clothed fan sculpts),
    RigModels Lilith (retail game-rip mirror, clothed mesh), CGTrader
    (paid/print). None is a free, rigged, anatomy-proven alternative.
  - **Verdict: upgrade candidate identified, proof outstanding.** When the
    REWORK's file dump exists, it gets presented to the boss; deleting the
    Vana3D version, if ever, is his call at that point.

---

## Deletion summary

| Version | Replacement | Local (trash) | Repo | State |
|---|---|---|---|---|
| Master Raven AD-8 port | Shinteo G8F (landed `fdaddd9`) | ✅ 2 folders | ✅ commit `b55898f` | Gone; slot filled |
| Gerudo pack (patch body) | NONE FOUND | ✅ 2 folders | ✅ commit `b55898f` | Gone; slot = GAP |
| Lilith Vana3D | — (off delete list) | — untouched | — untouched | Kept; REWORK = upgrade lead, proof owed |

All local deletions are recoverable trash (30-day window, ids above).
Repo deletions are a single clean commit on main, `b55898f`, no force-push.
Full log also appended to `~/workspace/xxxsl-review/signings2/DECISIONS.md`.
