# XXXSL — BJJ Gi System (boss's design, 2026-12-04)

BJJ runs in two versions. The **gi version is an attire choice, not the
default**: it comes from selecting the **uniform** option in the Attire
system (ATTIRE_SYSTEM.md). Default BJJ is no-gi.

## The gi version
- Selecting the uniform attire for BJJ puts the girl in a **gi**.
- Gi-dependent positions, grips, and chokes (the gi-only gaps named in
  GRAPPLE_COVERAGE.md) are legal **only in the gi version**. No-gi keeps
  the current graph.

## Ranks and belts
- Every girl carries a **BJJ rank**, tracked separately for gi play.
- Belt ladder (real BJJ order): **white → blue → purple → brown → black**,
  with stripes (degrees) earned on each belt before promotion.
- **Belts are fought for**: wins and performance in ranked gi matches earn
  stripes and promotions; ranks are a career progression, not a menu pick.
- Rank sets her division — gi matches are made within rank (or open-rank
  events when the mode allows).

## Colors
- **Gi colors**: the standard set (white, blue, black) plus team colors —
  the gi itself is part of the uniform attire and follows team identity.
- **Belt color** always shows her actual rank — belt is earned, never a
  fashion choice. Belt renders on the gi as part of the uniform.

## Where it plugs in
- Attire: gi = BJJ's uniform option (ATTIRE_SYSTEM.md, system 1).
- Stats/career: rank lives in the character package next to her ratings;
  promotion rules read her ranked gi match record.
- Grapple: the gi-only techniques in GRAPPLE_COVERAGE.md unlock when both
  fighters are in the gi version.
