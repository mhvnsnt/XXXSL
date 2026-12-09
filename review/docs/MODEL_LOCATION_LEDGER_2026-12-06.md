# MODEL LOCATION LEDGER — where every XXXSL model exists — 2026-12-06

**Rule (Marquis, Dec 6 2026):** the models DO exist — a model is never "no model". Every entry
below says WHERE the model is and what step is still to do: on disk here, in downloads/ on
Marquis's machine, in a named download run, in a queue, or at an exact external source URL.
Status words: **ON DISK HERE** = file under `~/workspace/xxxsl/in-game-assets/sources/` ·
**IN DOWNLOADS** = registry says OWNED, file in downloads/ on Marquis's machine (not on this
VM, not in the repo) · **IN FLIGHT** = a named download run has her · **QUEUED** = RenderHub
queue / DA list · **AT SOURCE** = exact external URL, not yet downloaded.

Registry source: MASTER_REGISTRY.md, SHA `85118e85`, fetched live Dec 6 2026 from
mhvnsnt/XXXSL main via the GitHub connector. Fill-plan source:
`candidates-fill-plan-2026-12-06.md`. On-disk source: `sources/` inventory (132 .glb, ~164 MB
after this run).

## A. Pulled this run — ON DISK HERE (36 files, ~59.5 MB, all glTF-verified)

| Girl / part | File on disk here | Source | Licence | Next step |
|---|---|---|---|---|
| Quaternius Superhero Female (base) | `sources/quaternius-base-characters/quaternius-standard-female.glb` (1,012,184 B) | Quaternius Standard pack via BeefTV mirror (CC0) | CC0 | Fit kit parts to her NOW — the blocked base is unblocked |
| Quaternius Superhero Male (base) | `sources/quaternius-base-characters/quaternius-standard-male.glb` (740,952 B) | Same mirror | CC0 | Mascot/reference base |
| Queen (Salem bench/tall TE) | `sources/onedesigntool-queen/queen.glb` (6,128,888 B) | 1DesignTool | Free commercial, no attribution | Fit + reskin to Salem witch-purple |
| Petra Kovacs "Boxer" (Florida grappler) | `sources/onedesigntool-boxer-petra/boxer.glb` (8,588,288 B) | 1DesignTool | Free commercial, no attribution | Already OWNED in registry — this is the working copy; fit + reskin Florida seafoam/orange/white |
| Sea Witch (Salem bench) | `sources/vinish-sea-witch/sea-witch.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem |
| Frost Mage (Salem bench) | `sources/vinish-frost-mage/frost-mage.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem |
| Crystal Seer (Salem bench) | `sources/vinish-crystal-seer/crystal-seer.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem |
| Hedge Witch (Salem bench) | `sources/vinish-hedge-witch/hedge-witch.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem |
| Potion Witch (Salem bench) | `sources/vinish-potion-witch/potion-witch.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem |
| Swamp Witch (Salem bench) | `sources/vinish-swamp-witch/swamp-witch.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem |
| Wizard Apprentice (Salem bench) | `sources/vinish-wizard-apprentice/wizard-apprentice.glb` | Vinish | CC BY 4.0 | Fit + reskin Salem (1.56 m petite) |
| Amazon Warrior (Goths PF/TE) | `sources/vinish-amazon-warrior/amazon-warrior.glb` | Vinish | CC BY 4.0 | Fit + goth reskin (1.74 m) |
| Vampire Countess (Cutters TE) | `sources/vinish-vampire-countess/vampire-countess.glb` | Vinish | CC BY 4.0 | Fit + reskin Cutters black/red |
| Vampire Maiden (Cutters bench) | `sources/vinish-vampire-maiden/vampire-maiden.glb` | Vinish | CC BY 4.0 | Fit + reskin Cutters black/red |
| Boots ×12 (Chelsea, stiletto, combat, hiking, western, rain, knee-high, heeled ankle, block-heel sandal, wedge espadrille, platform, kitten heel) | `sources/vinish-boots-*/` | Vinish | CC BY 4.0 | Fit L/R pairs to Quaternius female; recolour per team |
| Gloves ×4, belts ×2, scarves ×2, ties ×2 | `sources/vinish-gloves-*/`, `vinish-belt-*/`, `vinish-scarf-*/`, `vinish-tie-*/` | Vinish | CC BY 4.0 | Belts are gap parts (rolled/flat — unroll + fit); gloves are kit parts |

## B. Already on disk before this run — ON DISK HERE (97 .glb, 100 MB)

AshLane set (35: hair 4, gloves 8, footwear 8, masks 7, hoods 2, wristbands 6); Bannon
rigged chains (4) + facepaint PNGs (3, eye-black source); Megami-default (5: garter belt,
stockings, pantie, choker, gauntlets); KayKit (9: knight helmet, 4 tops, 4 bottoms, cape);
Vinish athletes (5) + football helmet + fall-arrest harness + athletic/denim shorts +
jewelry (9) + smartwatches (4); 3DAssets stadium kit (8: cleats, hockey gloves, knee+elbow
pads, mouthguard, receiver gloves, shin guards, shoulder pads, stadium helmet) + towel (1);
Mint knee brace + socks; Cape Jones attire-2 .blend; Bannon extra whole bodies (6: ONYX,
ONYX corset, Wreck Patterson attire 2/3 + decoded). Next step for all: fit to the Quaternius
female base (now on disk) — no more waiting on the base.

## C. Registry OWNED — model exists IN DOWNLOADS (184 girls)

All 184 OWNED girls have their source file on disk in downloads/ on Marquis's machine
(registry §1–§16, §20–§21). They are NOT on this VM and NOT in the repo yet — the step
still to do is import/fit/export per girl, then push the exported .glb to the repo.
By section (source pattern — full per-girl rows are in MASTER_REGISTRY.md):

- §1 SmutBase Blender originals (50, nude YES) — e.g. Kasumi, Honoka, Ayane, Mila, NiCo,
  Marisa, Menat, Laura Matsuda, Mythra, Aloy, Android 18, Eve, Scarlet, Karlach, Thrud,
  Lady Dimitrescu — SmutBase makers (Mustard, Vana3d, hobossy, Darber, KenjjooNSFW,
  Plague99, GeneralButch, …). Next step: Blender originals are the cleanest imports —
  fit kit, export .glb, push.
- §2 More Blender originals (16) — incl. Master Raven (Open3DLab · AD-8), Gemma (Patreon
  free post → Drive · Akuma).
- §3 SFM girls (3) — incl. Nani Pelekai (SFMLab · JawSFM).
- §4 DAZ girls (9) — Yasmin, Victoria, Ayame, Chloe, Selene (HXD), Clemence, Donna Ricci,
  Emmy Kessler, Laura Venn (RenderHub, user's own free account). **Licence flag: files
  exist, but DAZ Genesis 9 game use needs the $50 Interactive Licence per product —
  Standard licence is 2D renders only. Do not ship DAZ mesh as a game asset until that
  licence is bought per product (Marquis decision — paid, flag it, don't buy unasked).**
- §5 Atlanta stock GTA girls (8), §6 Nivinha modded stock peds (16 — Billie Sandoval,
  Mercedes Kane, …), §7 Sims 4 girls (4 — Vanessa Cruz, …), §8 Named candidate peds (4),
  §9–§11 GTA add-on peds Batches 6–8 (26 — Kira Volkov, A2, Black Cat, Catwoman, Seori,
  Storm, …), §12 Ped Collection girls (25 — Heidi Brunner, Heather Blythe, Tiffany Cross,
  Kelsey Ward, …), §13 Carolina stock peds (rest of 20), §14 itch.io free batch (4 —
  Pippa Novak, Wren Halloway, …), §15 K/DA ALL OUT pack (5 — Ahri, Akali, Kai'Sa,
  Seraphine, Evelynn; loose files only, needs a dlc build), §16 UNFILED (3 — Tzarina
  Katarin, Selene (Underworld), Paloma Duarte; in browser_downloads/, file them into
  downloads/), §20 Rocketbox extras (2 — Amira Haddad, Zuri Bennett; MIT; zips in
  downloads/), §21 Roster extras 2 (2 — Petra Kovacs, Holly Kringle; see §A + §1 table).
- **NOT OWNED (1):** Dani Vega — named in records only (RenderHub fan-made by Mr shub,
  paperwork gap in CREATORS.md §15). No file exists anywhere yet — the one girl with no
  model file; the step is to resolve the RenderHub paperwork / re-find her.

## D. IN FLIGHT — model exists AT SOURCE, a download run has her (55 girls)

**Sketchfab girls (IN FLIGHT, §17)** — model exists at the Sketchfab URL in
`sources/sketchfab-*/BLOCKED.md`; step still to do is the Sketchfab login download.
UIDs resolved via the Sketchfab search API Dec 6 2026 (verify on the model page at
download time — a few picks are best-match, not author-confirmed):

| Girl | Team | Sketchfab author | Licence | Tris | Folder |
|---|---|---|---|---|---|
| Elena (Street Fighter) | UNASSIGNED | Bancho | CC BY | 21,323 | sketchfab-elena-sf-bancho |
| ZARYTHA | HellHounds (bench) | Atahan3D | CC BY | 802,244 | sketchfab-zarytha-atahan3d |
| MonsterGirl | HellHounds (bench) | Tread / Mustafa.Yousif | verify on page | — | sketchfab-monstergirl-tread |
| Succubus 4K | HellHounds | BRANDON-KRANAWAY | Standard, not downloadable | 34,261 | sketchfab-succubus-4k-brandon-kranaway |
| Cerberus / Lucifer / Beelzebub (Helltaker grid) | HellHounds | (grid — verify author on page) | None stated, not downloadable | — | sketchfab-cerberus-helltaker etc. |
| Succubus (ÜNAL) | HellHounds (bench) | Murat Can ÜNAL | CC BY | 33,794 | sketchfab-succubus-unal |
| Succubus Boss | HellHounds (bench) | SuccubusInSc | CC BY | 1,188 | sketchfab-succubus-boss |
| Sheeva (MK9 Revised, 7'6") | Mythics | judgemk | CC BY | 19,070 | sketchfab-sheeva-mk9-judgemk |
| Urbosa (BOTW, 6'9") | Mythics — stays Mythics (LOCKED Dec 6 2026; Savera + Tamira also stay Mythics) | Hypethehype16 | CC BY | 17,077 | sketchfab-urbosa-botw-hypethehype16 |
| Sylvera / Fenwillow / NEXMORA / NOCTHERIA | Mythics | Atahan3D | CC BY | 491k–1.97M | sketchfab-sylvera-atahan3d etc. |
| Elf Woman | Mythics | vsevideovalera | None stated, not downloadable | — | sketchfab-elf-woman-vsevideovalera |
| Female Orc Warrior | Mythics | Bugra Work | CC BY | 1,983,538 | sketchfab-female-orc-warrior-bugra |
| Goblin Warrior Girl | Mythics | kostikim | CC BY | 800,038 | sketchfab-goblin-warrior-girl-kostikim |
| Sheva Alomar | RE squad | Otherspectre + Ghost73 | CC BY | 16,638 | sketchfab-sheva-alomar |
| Morwenna / Serana / Jeanette Voerman / Shalltear Bloodfallen / Vampire (kling) / Vampire Girl + Remade (Karma) / Ninja Vampire-girl | Cutters | Atahan3D / (Skyrim) / Scou3er / Shizu / verena stabel / Karma / Woroking | CC BY except kling/Karma (none, not downloadable) | — | sketchfab-morwenna-atahan3d etc. |
| VYRA / VELIXIA / Mora / Spectral Goth Punk / Cat Girl / Nocturna / Anna Blue | Goths | Atahan3D / MoraAzul / muaaz.asim / VR Avatars / EnotoButerbrodo / Seraphim Sarov | CC BY (Mora + Anna Blue picks are best-match — verify author on page) | — | sketchfab-vyra-atahan3d etc. |
| Kalestra / VAESMIRA / DUSKRELLA / Scarlet Witch / Swamp Witch / Ice Witch / Evil Witch / Witch 2 / Anna Frolova's Witch / Voodo Woman | Salem | Alena / Atahan3D / YE YE / Blue Spirit / lucia.m.criscuolo / Mirriliem / MATICS 0456 / Anna Frolova / drifter33 | CC BY | — | sketchfab-kalestra-alena etc. |

**MMD girls (IN FLIGHT, §17)** — model exists at the MMD source (DeviantArt / Bowlroll,
maker named in the registry); step still to do is finishing the MMD download run and
filing into downloads/: Claudia (NekaSan), E-Girl Vamp 2.0 (AnaeaVampireMMD), Bloody Queen
(AnaeaVampireMMD), Satanic Witch (MijumaruNr1), Werewolf Girl (Shuriisa — pack also has
zombie + vampire bench girls), Ikumi Pastel Goth (LunarPhases), G-O-T-H-I-C Pack Girls
(hitosenpai, multi-girl pack, count unknown), TDA Pastel Girl (mikumikudence), Pastel Winter
Aoki (TentaInk), Arisa (PantheonMMD / skates99), AliSato Witch (AliSato), TDA Witches Pack
(march12tev, multi-witch pack, count unknown), Witch Meen (Meennie46), Kameo (SAB64),
Female Plus 2.0 (ColorGaleria), Ella (DeviantArt freebie shelf).

## E. QUEUED — model exists in a queue (48 entries, §18)

- **RenderHub queue (33 characters):** incl. Lagertha (DazWraps, Vikings shieldmaiden —
  Cairo tank 2) and Elegant Mesh Toon Woman (ElegantMesh, "rigged fat toon woman" —
  Goths Line). Step: run the 5/day queue from Marquis's RenderHub account in a live
  browser; file downloads into downloads/; update the registry. Folders:
  `sources/renderhub-queue-lagertha/`, `sources/renderhub-queue-elegant-mesh-toon-woman/`.
- **DeviantArt list (15 entries, 2 multi-girl packs):** step: DA sign-in download run.
- **Paid RenderHub items are NOT in the queue and NOT counted (FREE ONLY):** Regina $4.77,
  Berkley $5.97, Dana $9.99, Vessra $16.19, SG Sarah $9.00, Maeve $8.93, Sonya Blade $8.
  Do not buy unasked; find free versions instead.

## F. NEW candidates — model exists AT SOURCE, not yet downloaded

| Girl / part | Where the model exists (exact source) | Licence | Next step |
|---|---|---|---|
| Cleopatra — Egyptian Queen | Sketchfab, Trident.AI, 22k tris — `sources/sketchfab-cleopatra-trident-ai/BLOCKED.md` | Free Standard (not CC) | Sketchfab login download; licence flag — Standard, not CC |
| Cleopatra (low-poly alt) | Sketchfab, TieuQuangHuy, 5.1k tris — search pick was a different Cleopatra (EduardCortesRomero, not downloadable) — verify on page | verify | Sketchfab login download; verify the right model |
| Werewolf Female (Cutters Line, provisional) | Sketchfab, nova3.com, 8.2k tris — `sources/sketchfab-werewolf-female-nova3-com/BLOCKED.md` | CC BY | Sketchfab login download; verify body/scale on model |
| Vivian, female vampire | Sketchfab, aromatic_gas, 38,664 tris | CC BY | Sketchfab login download |
| Morrigan Aensland | Sketchfab, d1v1d1, 3.6M tris | None stated, NOT downloadable | Do not use — find a free/CC alternative; do not buy |
| Lilith Aensland | Sketchfab, Tahldon, 15.8k tris, rigged Akeytsu | None stated, NOT downloadable | Do not use — find a free/CC alternative |
| Pink-Haired Punk Rock Demoness | Sketchfab, muaaz.asim, 48,540 tris | CC BY | Sketchfab login download |
| Tanya — Stylized Cheerleader Girl | Sketchfab, agra_aoe, 132.6k tris, animated | CC BY | Sketchfab login download |
| Lily Barriere (Identity V Cheerleader) | Sketchfab, HoanOfBan, 10.8k tris | CC BY | Sketchfab login download |
| UVU Cheerleader | Sketchfab, G MEDIA, 500k tris, real scan | CC BY | Sketchfab login download; decimate |
| Plump middle-aged woman (Heavy-Fat) | Sketchfab, droidspb, 21.9k tris, Mixamo-loadable | CC BY | Sketchfab login download; fantasy dressing |
| Fat Futaba | Sketchfab, Roxas617, 19.5k tris | CC BY | Sketchfab login download (Persona provenance caution) |
| Valkyrie (j-art, D&D miniature) | Sketchfab, jonas-art, 28,738 tris | CC BY | Sketchfab login download; needs full rig |
| Freya (Valkyrie Skin, MLBB) | Sketchfab, KennyVertex, 26.2k tris | CC BY | Sketchfab login download (commercial MLBB rip — provenance caution) |
| Mermaid (Game Ready) | Sketchfab, Sharpsterman, 61.7k tris | CC BY | Sketchfab login download; needs a legs variant |
| Mermaid (akonyah) | Sketchfab, akonyah, 438.8k tris | CC BY | Sketchfab login download (backup) |
| Pixie #1 (Spiderwick) | Sketchfab, gabrielhenriquehero, 125.4k tris | CC BY | Sketchfab login download; needs rig + scale 0.85–0.92 |
| Tinker fairy | Sketchfab, VerdantTakin7521, 1.2M tris, Meshy AI | CC BY | Sketchfab login download (backup only — AI + heavy) |
| Rigged elf woman (TopNotch) | Sketchfab search returned "Space Elf" by ptibogvader (Standard, NOT downloadable) — the TopNotch model was not confirmed by the search; verify on page | verify | Verify the exact TopNotch model URL before counting it |
| Riju (Gerudo #4) — **Cairo Sphinxes (LOCKED Dec 6 2026)** | Sketchfab, SammyCAnimations, 473,958 tris — `sources/sketchfab-riju-totk-sammy/BLOCKED.md` | CC BY | Sketchfab login download; decimate |
| Aiwen (Gerudo #5) — **The Cutters (LOCKED Dec 6 2026)** | Sketchfab, pearbook — NOT downloadable, no licence | None stated | Do not use — find a free/CC alternative |
| Gerudo TP woman (Gerudo #6) — **Jersey Cheerleaders (LOCKED Dec 6 2026)** | No Sketchfab source found Dec 6 2026 | — | Search MMD / SmutBase / Open3DLab / DAZ for a free one |
| Rebecca Chambers (RE5) | GTA5-Mods, free fan ped — `sources/gta5mods-rebecca-chambers/BLOCKED.md` | Free fan ped | GTA5-Mods account login in live browser |
| Rebecca Chambers (DbD) | GTA5-Mods, free fan ped — `sources/gta5mods-rebecca-chambers-dbd/BLOCKED.md` | Free fan ped | Same GTA5-Mods login gate |
| Rumi (HUNTR/X) | GTA5-Mods, "Poor Rumi" ped — `sources/gta5mods-rumi-kpop/BLOCKED.md` | Free fan ped | Same gate; verify quality by picture ("Poor" = low-quality port?) |
| Zoey (HUNTR/X) | GTA5MODSWORLD mirror, ₹0 — `sources/gta5modsworld-zoey-kpop/BLOCKED.md` | Unverified (repost site) | Verify source/quality before signing |
| Mira (HUNTR/X) | GTA5MODSWORLD, **paid ₹320–400** — EXCLUDED, FREE ONLY | — | Do NOT buy; find a free Mira ped or drop her |
| Marie Rose (DOAXVV) | DeviantArt, YiShinLong XPS ports — `sources/deviantart-marie-rose/BLOCKED.md` | Free fan port | DA account sign-in in live browser |
| Helena Douglas / Leifang / Kokoro (DOA) | RigModels free (~8.6k-poly game rips) — `sources/rigmodels-doa-girls/BLOCKED.md` | Free, game-rip provenance | RigModels login in live browser; low-poly caveat |
| Fat Female Base Mesh (Salem Line) | CGTrader free, FBX/PBR — `sources/cgtrader-fat-female-base-mesh/BLOCKED.md` | Royalty Free (verify on page) | CGTrader account login in live browser |
| Asuka Kazama (Tekken 7/8) | SmutBase via Mokujinh; Open3DLab project 45567e4f… — `sources/smutbase-asuka-kazama/BLOCKED.md` | Fan port, per-upload | SmutBase free login, or live browser past Open3DLab's Anubis bot-check |
| Ling Xiaoyu | SmutBase via Mokujinh; Open3DLab listing confirmed | Fan port, per-upload | Same as Asuka |
| Lili Rochefort | SmutBase via Mokujinh (Blender 4.5 update per Jan 6 2026 post) | Fan port, per-upload | SmutBase free login; verify on SmutBase |
| Anna Williams | SmutBase via Mokujinh — release status NOT confirmed ("uploading and to release") | Fan port, per-upload | Verify it exists on SmutBase first |
| Helena Douglas (F3ynix) | Open3DLab project f6aff123… (164,929 views) — `sources/open3dlab-helena-douglas/BLOCKED.md` | Fan port | Live browser past Anubis bot-check; flag: may show "Deleted by uploader" |
| Valkyrie (winged, 3DCGHub) | 3DCGHub mirror of the $9.99 Fab asset (Lilpupinduy) — `sources/3dcghub-valkyrie/BLOCKED.md` | NOT FREE-CLEAN | Do NOT count as free; buy the Fab original only on Marquis's call, or use j-art Valkyrie + add wings |
| Vampire Girl Modular (3DCGHub) | 3DCGHub mirror, rigged Unity asset, 52 blendshapes — `sources/3dcghub-vampire-girl-modular/BLOCKED.md` | Provenance UNVERIFIED | Find the original seller/licence first |
| Sketchfab cloth parts (CC, downloadable) | Atraxium Top06 / Choker02 / Choker01 / Choker Set / Top05 / Lingerie01 / Celestial Leg Garter; danigamer Bikini; oscarherry3d Socks; Saidrax Helmet; Evan Schimming Cleats; Virtual Pandora Sport Bra; BFBBR Bikini Bottom; Camo Bra Shorts; Diagonal Harness; Dolphin Pants; Female Gym Outfit; Football Boot Karhu; Necklace; Ponytail Artemis (CC BY-NC); Short Pants; Soccer Cleats; Socks (0994); Sporty Babe; Brown Hair; American Football Helmet — one `sources/sketchfab-*/BLOCKED.md` each | CC BY (Ponytail = CC BY-NC; Dolphin Pants = Free Standard) | Sketchfab login download, then fit to the Quaternius female base |
| Sketchfab cloth parts (NOT downloadable / no licence) | DeepDown harness set + hips belt (Standard); AlphaGrade MouthGuard (no licence); ownband wristband (no licence); Punk Bracelet ×3 (Standard); Bra + Panties CK set (Standard); Female Garter Belt + Skirt (Standard); Football Helmet Speedflex (no licence); Mouthguard 53d5 (no licence); Over-knee Socks (Standard); Thigh-high Pawsie Socks (no licence); Modular Women Hair Pack (no licence); Football Shoulder Pads Deviant_D_Louis (no licence) | — | Do not use — alternatives already on disk (3DAssets mouthguard/pads, Vinish belts, AshLane wristbands) |

## G. Still no source found anywhere (parts, not girls)

No free model located yet in any hunt — keep searching, do not hand-build from primitives:
arm sleeves (cut from a long-sleeve top is the fallback — a real mesh cut, not a primitive);
thong (Megami pantie is the closest real piece — fit it first); pasties / c-string (no known
free model); arm straps (cut from the Vinish fall-arrest harness straps, or the Sketchfab
harness once unblocked). Tattoos and numbers/name/badge decals are TEXTURE jobs, not missing
models — draw them as PNGs (Stars #2 swash / Playball fonts; team logos from
`logos-generated/`). The Vinish werewolves (grey/black/brown/alpha, 2.05–2.23 m, CC BY 4.0,
direct CDN) are available as creature/mascot references if a werewolf body is needed.

## H. What "in the game 100%" still needs, in order

1. Fit everything in §A + §B onto `quaternius-standard-female.glb` (on disk now) — Stars
   first (Jill Valentine), then Cairo, then the rest team by team.
2. Run the Sketchfab login download (one live-browser session unblocks ~90 CC girls + parts).
3. Run the GTA5-Mods / SmutBase / CGTrader / RigModels / DA / RenderHub-queue login
   downloads (all free accounts, no payment).
4. Get the full Quaternius Standard zip (itch $0 flow in a live browser, or the zips on
   Marquis's phone) for the Regular/Teen female bases + 20 hairstyles + textures.
5. Export each fitted girl as a team .glb and push to mhvnsnt/XXXSL — **text manifests go
   via the GitHub API (this connector); binary .glbs cannot go through this connector**
   (push_files is UTF-8 text only, 16 MiB cap; create_or_update_file base64-encodes text
   content and cannot carry binary). Binaries need the GitHub web-upload flow in a live
   browser, or gh CLI login with LFS. See `BLOCKED.md` §9.
