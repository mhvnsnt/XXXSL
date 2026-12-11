# COVERAGE — the 109 approved models (COVERAGE-109 lane)

Written 2026-12-09 ~22:45 CST. Scope: `APPROVED-LIST-2026-12-08.md` — 103 rostered + 5 first-21 extras + Nova = 109. Every reachable location was searched read-only (listings + SHA-256 reads + pure-Python GLB reads only): `landing-clone/builds/siren_league_game/models/`, `first21/`, `first21-exported/`, `landing-staging/` (smutbase, renderhub, sketchfab-cgtrader-daz), `refetch/` (reexport/work, patreon-gemma, colab-export), `smutbase-fetch/` (fetch-a/b/c), `browser_downloads/` (location check only), `xxxsl-clone/`, plus a workspace-wide find for every `.blend` / `.glb` / `.rar` / `.7z` / `.zip` over 5 MB. Nothing was moved, copied, or opened in Blender.

## Result counts

| Bucket | Count |
|---|---|
| File in hand (any form) | **30** |
| NO FILE IN HAND — NOT DOCUMENTED | **79** |
| **Total** | **109** |

## Who documents what

| Lane | Models |
|---|---|
| GLB-19 lane | 19 first-21 GLBs in `landing-clone/builds/siren_league_game/models/` |
| SPECIALS lane | Tifa, Lilith (Diablo 4 v2.0) — blends on disk; their GLBs live on Colab only, NOT on this machine (see note below) |
| STAGED-SOURCES lane | Ada Wong, Julia Chang, Kasumi |
| COVERAGE-109 lane (this lane) | Ayane, Honoka, Chun-Li, Mai Shiranui, Christie, Roku — per-model logs in `refetch/per-model-log/` |
| No lane | 79 models with no file anywhere reachable — listed honestly as NO FILE IN HAND |

## Special rulings (Jay's calls — noted per row)

- **Paloma Duarte / Day of the Dead Baker — REMOVED Dec 9 (Jay's call).** Her GLB (`baker.glb`) is still on disk in the landing-clone; removal from the game is a separate step, not this lane's.
- **Selene (Underworld) — REMOVE (re-export lane).** Her GLB (`selene.glb`) is still on disk; the re-export lane owns the removal.
- **Roku — ND LICENCE HOLD.** Do NOT document as landed, do NOT fetch. Log is measure-only (`refetch/per-model-log/roku.md`); nothing is staged or landed.
- **Lucia — sk1p's only, never Hobossy.** `lucia_hobossy.glb` in `first21-exported/` is byte-identical to `lucia_sk1p.glb` (SHA `c62f0557ab97…` both) — a mislabeled copy of sk1p's model, never to be landed under Hobossy's name.
- **Tifa / Lilith GLBs — NOT on this machine.** Per the Dec 9 ~22:27 CST correction: the 8 Colab downloads never landed anywhere (no file on the phone, no file on this VM). tifa.glb (751,495,576 B) and lilith.glb (22,369,520 B) remain on Colab / the Drive copy route. Do NOT claim them as in hand until SHAs verify locally.

## New since the Dec 8 measurements (23 measured)

The Dec 9 SmutBase fetch batches landed 8 verified files after the measurements were compiled: Kasumi (blend + textures), Honoka, Ayane, Ada Wong, Chun-Li, Mai Shiranui (model + textures), Christie — all SHA-verified DOWNLOADED_VERIFIED. Of those, Kasumi / Ada / Julia belong to STAGED-SOURCES; Ayane / Honoka / Chun-Li / Mai / Christie are documented by this lane. The Dec 8 "partial download" states for Kasumi (51%), Ada Wong (51%) and Christie (26%) are SUPERSEDED — the complete files are in hand now. Mila, NiCo, Rachel, Momiji, Tina Armstrong, Jill Valentine, Lara Croft, Sombra, Jade, Jacqui Briggs, Cassie Cage, Nina Williams, Reina, Widowmaker, Mercy, Pharah, Ana Amari, Symmetra, Sojourn, Illari, Brigitte, Tanya, Claire Redfield, Ashley Graham and Cammy (fetch-b) all FAILED in the same batches (SmutBase page read timeouts) — no files.

## Counts

- GLB counts in this file come only from files actually read with `verify_glb.py` (Roku, this lane) or from the owning lanes' records. `.blend` counts only where the guard passed — **it did not**: `guard.sh` refused twice (free RAM 2,557 MB, then 1,775 MB; needs ≥ 4,500 MB; no Blender running). Ayane, Honoka and Christie blends, and the Mai blend inside its 7z, are therefore **not counted**, with the reason recorded in their logs. The Chun-Li `.rar` is additionally unlistable (no RAR extractor on this machine).
- SHAs below are first-12-hex of the SHA-256 verified by this lane (full SHAs in the per-model logs). Sizes are exact bytes.

## The table — one row per approved model

| # | Model | Team | File in hand | Who documents it |
|---|---|---|---|---|
| 1 | Rosa Delgado | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 2 | Summer Brooks | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 3 | Coral Reyes | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 4 | Ruby Hart | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 5 | Brenda "Brick" Mason | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 6 | Tara Vale | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 7 | Diamond Cole | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 8 | Lexi Lane | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 9 | Tifa Lockhart | Atlanta Alphas | YES — `first21/tifa/tifa5_v1_11_0.blend`, 318,228,088 B, SHA 631fe8e0f62e (GLB on Colab only, NOT on this machine) | SPECIALS lane |
| 10 | Laura Matsuda | Atlanta Alphas | YES — `landing-clone/builds/siren_league_game/models/laura_matsuda.glb`, 96,042,924 B, SHA 5262ba91d206 | GLB-19 lane |
| 11 | Bayonetta | Atlanta Alphas | YES — `landing-clone/builds/siren_league_game/models/bayonetta.glb`, 371,712,672 B, SHA a7f743eb9618 | GLB-19 lane |
| 12 | Menat | Atlanta Alphas | YES — `landing-clone/builds/siren_league_game/models/menat.glb`, 232,891,900 B, SHA 198ec4f6e63c | GLB-19 lane |
| 13 | Master Raven | Atlanta Alphas | YES — `landing-clone/builds/siren_league_game/models/master_raven.glb`, 168,279,296 B, SHA acace03b3fd1 | GLB-19 lane |
| 14 | Black Widow | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 15 | Wonder Woman | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 16 | Marisa | Atlanta Alphas | YES — `landing-clone/builds/siren_league_game/models/marisa.glb`, 269,496,780 B, SHA fba0c127c032 | GLB-19 lane |
| 17 | Jinx | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 18 | Lara Croft | Atlanta Alphas | NO FILE IN HAND — NOT DOCUMENTED | — |
| 19 | Karlach | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/karlach.glb`, 501,533,384 B, SHA 5e4d86899015 | GLB-19 lane |
| 20 | Mileena | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/mileena.glb`, 13,174,028 B, SHA 244f1250ab06 | GLB-19 lane |
| 21 | Malevola | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/malevola.glb`, 197,490,084 B, SHA 5a0dc7c4b63e | GLB-19 lane |
| 22 | Lilith (Diablo 4 v2.0) | The HellHounds | YES — `first21/lilith/Lilith_V2.0.blend`, 107,796,896 B, SHA b72a60d8361b (GLB on Colab only, NOT on this machine) | SPECIALS lane |
| 23 | Lilith REWORK (Diablo 4) | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 24 | Millie | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 25 | Succubus 4K | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 26 | Paloma Duarte (Day of the Dead Baker) | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/baker.glb`, 332,780 B, SHA f437c0a81b87 — **REMOVED Dec 9 (Jay's call)** | GLB-19 lane |
| 27 | Cerberus | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 28 | Lucifer | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 29 | Beelzebub | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 30 | Hsien-Ko | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/hsien_ko.glb`, 4,153,196 B, SHA 45d0280925fb | GLB-19 lane |
| 31 | She-Hulk | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 32 | Thrud | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/thrud.glb`, 215,840,292 B, SHA e36da3325946 | GLB-19 lane |
| 33 | Lady Dimitrescu | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 34 | Female Dark Esau (Shesau) | The HellHounds | YES — `landing-clone/builds/siren_league_game/models/esau.glb`, 5,837,060 B, SHA 151a30c2d9ac | GLB-19 lane |
| 35 | Evelynn | The HellHounds | NO FILE IN HAND — NOT DOCUMENTED | — |
| 36 | Selene (Underworld) | The Cutters | YES — `landing-clone/builds/siren_league_game/models/selene.glb`, 8,167,796 B, SHA f7cc347e9571 — **REMOVE (re-export lane)** | GLB-19 lane |
| 37 | Assumi | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 38 | FemHawke | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 39 | Huntress | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 40 | Female Draenei | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 41 | Sheeva | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 42 | Zero Gravity Alien | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 43 | Urbosa | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 44 | Savera | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 45 | Tamira | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 46 | Morrigan | Sleepy Hollow Mythics | NO FILE IN HAND — NOT DOCUMENTED | — |
| 47 | Monica Hale | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 48 | Zoe Lindgren | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 49 | Tasha Greer | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 50 | Ebony Slater | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 51 | Shanice Boyd | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 52 | Nadia Petrova | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 53 | Scarlett Vane | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 54 | Amber Sloane | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 55 | Natasha Ferro | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 56 | Sana Iqbal | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 57 | Juno Park | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 58 | Marla Eddings | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 59 | Romy Castellano | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 60 | Britta Sorensen | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 61 | Debbie Kowalski | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 62 | Rochelle Vance | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 63 | Bambi Sorrel | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 64 | Liz Marano | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 65 | Alana Prescott | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 66 | Winnie Callahan | Carolina Clothed's | NO FILE IN HAND — NOT DOCUMENTED | — |
| 67 | Ana Amari | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 68 | Widowmaker | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 69 | Pharah | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 70 | Brigitte | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 71 | Zarya | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 72 | Mercy | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 73 | Symmetra | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 74 | Sojourn | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 75 | Illari | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 76 | Junker Queen | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 77 | Sombra | Overwatch Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 78 | Ayane | Dead or Alive Squad | YES — `smutbase-fetch/fetch-a/ayane/Ayane_model.blend`, 458,368,316 B, SHA e63019684a3d (zstd-compressed blend; not counted — guard refused) | COVERAGE-109 lane — log: `refetch/per-model-log/ayane.md` |
| 79 | Kasumi | Dead or Alive Squad | YES — `smutbase-fetch/fetch-a/kasumi/Kasumi_model.blend`, 254,923,553 B, SHA 7ef715fa6012 + `Kasumi_textures.zip`, 378,831,951 B, SHA 7b9713b1aa44 (also staged in `landing-staging/smutbase/kasumi/`) | STAGED-SOURCES lane |
| 80 | Mila | Dead or Alive Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 81 | Tina Armstrong | Dead or Alive Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 82 | Rachel | Dead or Alive Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 83 | Honoka | Dead or Alive Squad | YES — `smutbase-fetch/fetch-a/honoka/Honoka_model.blend`, 242,308,836 B, SHA f0e635c18d8a (BLENDER-v282; not counted — guard refused) | COVERAGE-109 lane — log: `refetch/per-model-log/honoka.md` |
| 84 | NiCo | Dead or Alive Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 85 | Momiji | Dead or Alive Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 86 | Christie | Dead or Alive Squad | YES — `smutbase-fetch/fetch-c/christie/christie_v1.zip`, 459,046,251 B, SHA 95c0c766ae6e (1 file inside: `christie_v1.blend`, 1,005,286,188 B; not counted — guard refused) | COVERAGE-109 lane — log: `refetch/per-model-log/christie.md` |
| 87 | Ada Wong | Resident Evil Squad | YES — `smutbase-fetch/fetch-b/ada-wong/Ada-Wong-Blender_model.rar`, 230,824,812 B, SHA e584e38ccedf (also staged in `landing-staging/smutbase/ada-wong/`) | STAGED-SOURCES lane |
| 88 | Jill Valentine | Resident Evil Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 89 | Claire Redfield | Resident Evil Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 90 | Ashley Graham | Resident Evil Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 91 | Sheva Alomar | Resident Evil Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 92 | Reina | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 93 | Cammy | Fighting-Game Squad | YES — `landing-clone/builds/siren_league_game/models/cammy.glb`, 292,049,484 B, SHA d3f06bf81dad | GLB-19 lane |
| 94 | Chun-Li | Fighting-Game Squad | YES — `smutbase-fetch/fetch-b/chun-li/Chun-Li_model.rar`, 202,913,920 B, SHA 259f9fa246ce (archive unlistable — no RAR extractor; not counted — guard refused) | COVERAGE-109 lane — log: `refetch/per-model-log/chun-li.md` |
| 95 | Nina Williams | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 96 | Sindel | Fighting-Game Squad | YES — `landing-clone/builds/siren_league_game/models/sindel.glb`, 354,402,308 B, SHA 2ae56ed4bf94 | GLB-19 lane |
| 97 | Mai Shiranui | Fighting-Game Squad | YES — `smutbase-fetch/fetch-b/mai-shiranui/Mai-Shiranui-Blender_model.7z`, 141,542,662 B, SHA 41b0923a6318 + `Mai-Shiranui-Blender_textures.7z`, 440,915,714 B, SHA 7286fd5a8160 (not counted — guard refused) | COVERAGE-109 lane — log: `refetch/per-model-log/mai-shiranui.md` |
| 98 | Jade | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 99 | Tanya | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 100 | Jacqui Briggs | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 101 | Julia Chang | Fighting-Game Squad | YES — `smutbase-fetch/fetch-b/julia-chang/Julia-Chang_model.blend`, 23,727,736 B, SHA ad05c159cc99 (also staged in `landing-staging/smutbase/julia-chang/`; measured 5'8.7", bare base) | STAGED-SOURCES lane |
| 102 | Cassie Cage | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 103 | Juri Han | Fighting-Game Squad | NO FILE IN HAND — NOT DOCUMENTED | — |
| 104 | Lucia (sk1p) | — (signed free agent) | YES — `landing-clone/builds/siren_league_game/models/lucia_sk1p.glb`, 34,403,216 B, SHA c62f0557ab97 — **sk1p's only, never Hobossy** | GLB-19 lane |
| 105 | Mandy | — (signed free agent) | YES — `landing-clone/builds/siren_league_game/models/mandy.glb`, 285,457,816 B, SHA 3bbbc944d9e7 | GLB-19 lane |
| 106 | Roku (God of Nothing) | — (signed free agent) | YES — gifdoozer blend `first21/roku-gifdoozer/Roku_V1_packed.blend`, 662,500,365 B, SHA e3b9195254d4 + GLBs `first21-exported/roku-cabot-v2.glb` (78,581,280 B, SHA a62c6af0d8d6) and `roku-gifdoozer.glb` (255,642,960 B, SHA a267f73de0d1); Cabot blend as repo split pieces only — **ND LICENCE HOLD, do NOT document as landed, do NOT fetch** | COVERAGE-109 lane — log: `refetch/per-model-log/roku.md` |
| 107 | Valentina | — (signed free agent) | YES — `landing-clone/builds/siren_league_game/models/valentina.glb`, 176,689,040 B, SHA c170a8b3dc7f | GLB-19 lane |
| 108 | Vicki | — (signed free agent) | YES — `landing-clone/builds/siren_league_game/models/vicki.glb`, 316,870,980 B, SHA 7ac7a674705a | GLB-19 lane |
| 109 | Nova | — (unassigned) | NO FILE IN HAND — NOT DOCUMENTED | — |

## Out of scope (not in the 109 — not rows)

- **Eirie** and **Gemma**: not approved models in the 109 set; owned by the SPECIALS lane. Eirie's file (`landing-staging/renderhub/eirie-kimotahla/eirie_kimotahla_for_genesis_8_female.zip`, 51,443,640 B) is in hand; Gemma's GLBs are missing on disk per the measurements file.
- **Zarytha**: NOT APPROVED — verdict pending on the real model (approved list §D). Not counted in the 109, no row above.

## Method notes

- All paths are relative to `~/workspace/xxxsl-work/` unless stated otherwise.
- SHAs were computed by this lane with `sha256sum` for every file listed above except the three STAGED-SOURCES files, whose SHAs come from their fetch-lane DOWNLOADED_VERIFIED reports and staging manifests (and match the on-disk sizes exactly).
- `browser_downloads/` holds only old Nov 2–3 files; the only approved-name matches there are a stale DOA Kasumi blend and a `Chunli_Summer.rar` (different variant) — neither is the verified rostered file, and Kasumi belongs to STAGED-SOURCES. No other approved-model file was found there.
- `landing-staging/sketchfab-cgtrader-daz/` (beelzebub, cerberus, lucifer, nova, sheeva, sheva-alomar, succubus-4k, urbosa) and `landing-staging/smutbase/` (bayonetta, cammy, laura-matsuda, marisa, menat, sindel, thrud, tifa) hold manifest-only folders for those models — no model files. `landing-staging/renderhub/` holds only Eirie (out of scope).
- `pilot_female_walkloop.glb` in the landing-clone models dir is NOT a roster model and is not counted in the 109.
