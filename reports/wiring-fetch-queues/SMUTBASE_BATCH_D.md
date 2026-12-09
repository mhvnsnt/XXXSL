# FETCH QUEUE — SmutBase Batch D (10 girls, live-browser only)

Prepared 2026-12-07. Karlach, the 11th Batch D girl, is already IN_REPO
(source .blend as split pieces in source_chunks/models/karlach.blend.parts/).

**Why browser-only (verified 2026-12-07):** smutba.se project pages serve
the Anubis bot-check challenge to non-browser clients (curl with a full
browser UA + Referer got the 7 KB challenge page, not the project).
Downloads run through the free "North America Free" mirror, which issues a
short-lived signed /project/download/go/<token>/ link per session.

**The run:** signed-in live browser on smutba.se (free account). Per girl:
open her project page, take the North America Free mirror link, download,
record the SHA-256 the mirror page shows, save to
~/workspace/xxxsl-acquisition/<slug>/, verify (archive opens; .blend +
textures inside match the listing), push to repo main, update the
inventory + ledger, next girl. Project IDs are pinned only where the
records pin them — for the rest, the run searches the maker name on
SmutBase in the browser; do not guess project URLs.

| # | Girl | Maker | Project / finding the page |
|---|---|---|---|
| 1 | Yennefer | coderestricted | PINNED: https://smutba.se/project/32640/ (v5; proof: maker's DA post deviantart.com/coderestricted/art/Yennefer-Release-899944799). A second listing exists (project 2874beed-2951-4cbf-af18-4c4c2e299191) — take 32640, the maker's own release |
| 2 | Lilith (Diablo v2.0) | Vana3D | Search "Lilith Diablo" by Vana3D on SmutBase |
| 3 | Lilith (Diablo REWORK) | Plague of Humanity | Search "Lilith REWORK" on SmutBase |
| 4 | Juri Han | keyd10iori | Search "Juri Han" by keyd10iori |
| 5 | Kainé | keyd10iori | Search "Kaine" by keyd10iori — BOTH rars |
| 6 | Morrigan (Dragon Age) | keyd10iori | Search "Morrigan" by keyd10iori (NOT Aensland — different girl, no denial) |
| 7 | Junker Queen | MikuArt3D | Search "Junker Queen" (v0.91) |
| 8 | Ivy Valentine | lizartxy (on Mavixtious's model) | Search "Ivy Valentine" |
| 9 | Cipher | maker not captured in records | Search "Cipher" (Honkai: Star Rail) — capture the maker name when found |
| 10 | Millie | (SmutBase) | Search "Millie Helluva" — v3.1; only her 126 KB MustardUI zip is recorded as landed anywhere; the model itself is the fetch |

**Same pass, second priority (owned girls' missing companion files):**
Lara Croft's Rise outfit textures part 2 + Main Outfit Assets Bundle
(ChirpyChirp99 — external MediaFire link per COMPLETENESS_AUDIT.md) close
her FULL_PACKAGE gap.
