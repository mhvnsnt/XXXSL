# WWE 2K parts — women's superstars (default attires)

Source: `mhvnsnt/Bannon` (private), `assets/models/2k26/<superstar>/`.
Landed Dec 8, 2026 on Jay's direct order (Dec 8 ~18:57 CST, repeated 3x):
go get the Tekken and WWE 2K parts from his other repos and anywhere with
access — "not in this repo" is not an excuse.

## What is here

The women of the 2K26 superstar library — every female superstar in
Bannon's `assets/models/2k26/` (7 women, 10 GLBs, 90,831,176 bytes).
Each file is the superstar's default-attire full body as it exists in
Bannon, copied as-is, SHA-verified on landing:

| Superstar | File | Size |
|---|---|---|
| Alexa Bliss (2019) | alexa_bliss_2019/default_attire.glb | 5,916,492 |
| Bianca Belair (2019) | bianca_belair_2019/default_attire.glb | 3,743,648 |
| Bianca Belair (2019) | bianca_belair_2019/default_attire__bakedfile01.glb | 6,059,632 |
| Chyna | chyna/chyna_default.glb | 9,089,948 |
| Kelly Kelly | kelly_kelly/2k26_stock.glb | 8,991,012 |
| Kelly Kelly | kelly_kelly/kelly_kelly_default.glb | 22,990,452 |
| Lita | lita/lita_default.glb | 10,690,948 |
| Stephanie McMahon | stephanie_mcmahon/stephanie_mcmahon_raw_2002.glb | 4,162,688 |
| Stephanie McMahon | stephanie_mcmahon/stephanie_mcmahon_wm16_2018.glb | 6,675,352 |
| Torrie Wilson | torrie_wilson/torrie_wilson_default.glb | 12,511,004 |

## What is NOT here (catalogued, not landed)

- The other 258 superstar dirs in Bannon `assets/models/2k26/` — 480
  more GLBs, ~2.33 GB total (men, arenas, props, referees). The league
  is women's; the men are a separate, much bigger landing job (needs a
  bigger-disk route — batch pushes from the Oracle VM or a free-GPU box).
- Female referee bodies (`referee_f_*`, 16 dirs, `base.glb` each) —
  counted in the library, not fetched yet. Next WWE batch if Jay wants
  them as extra female base bodies.
- 2K19 entrance/moves packs (`assets/2k19-packs/`) — split archives,
  need reassembly + extraction.
- 2K26 `.cak` archives (`2k26-raw/extracted/2k26/bakedfile02.cak`
  5,298,173 B + `bakedfile50.cak` 6,408 B) — need AuroraForge
  extraction (`tools/auroraforge-nt100-2.2.25/`, headless JS engine
  verified on Linux with plain node). Deeper job, still owed.
- The 115 GB FitGirl bins — never pulled to this VM (disk), and not
  needed: the extracted pieces above are the usable parts.
