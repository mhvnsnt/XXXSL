# Wiggle 2 rewrite (Labhatorian fork, vendored)

**Source:** https://github.com/Labhatorian/blender-wiggle-2 — **License:** GPL-3.0 (see LICENSE)

**What:** a from-scratch rewrite of Wiggle with new physics, including
**full-bone collision** (collision along the whole bone length, not just
head/tail), per-bone collision objects, and a quality/iteration solver
setting for rope-like chains.

**PICK ONE — do not enable both wiggle addons at once.** This rewrite and
`../wiggle_2_ultimate.py` register overlapping bone properties and will
fight each other.

- Use `wiggle_2_ultimate.py` (v3.2.0) for the stable, well-tested path —
  it's what the demo scene and `setup_jiggle_bones.py` target.
- Use this rewrite when you need full-bone collision or rope solver
  quality (long chains, whips, tentacles).

To switch: disable the other addon in Preferences, restart Blender, enable
this one.
