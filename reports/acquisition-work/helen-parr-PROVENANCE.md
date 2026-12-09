# Helen Parr / Elastigirl — provenance and the item-96828 fix (2026-12-08)

## The wrinkle

The heavy-build hunt recorded her as "SFMLab (Open3DLab network), item 96828". That
number is a legacy network model-list ID: it does not resolve on the live sfmlab.com
(`/item/96828/` and `/project/96828/` both 404, site search finds nothing), and the
Wayback Machine holds **no capture of any 96828 route** on sfmlab.com or
open3dlab.com (CDX queried 2026-12-08: zero rows for `sfmlab.com/item/96828*`,
`sfmlab.com/project/96828*`, `open3dlab.com/item/96828*`, `open3dlab.com/*96828*`).
There is no separate "96828 file" to recover — 96828 was never a download artifact,
only a listing ID in the network's model list.

## What the pictured model actually is (evidence chain)

1. **The maker's own post names the file set.** JawSFM's DeviantArt release post
   "[SFM] Helen and Violet Parr Download" (Feb 26, 2019) states:
   "NSFW: sfmlab.com/item/3299/" — item **3299** is the Helen SFM download, by the
   porter himself.
2. **The archived listing matches the downloaded set version for version.**
   Wayback capture of `sfmlab.com/item/3299/changelog` (2019-01-30) shows JawSFM's
   "Helen Parr (Incredibles)" with releases 1.0 (Jan 26, 2019), 1.1, 1.2, 1.3, 1.4
   (Jan 30, 2019), each with EU / US West download links. The set in this folder is
   V1.0–V1.4 plus the later V1.5 / V1.5b updates of the same listing.
3. **Credits match the thumbnail.** Steam Workshop's SFW release of the same port
   credits "model by Skuddbutt, port by JawSFM" and ships
   `JawSFM\Incredibles\helen_parr_sfw.mdl` — the same model lineage and folder tree
   as the set here. The hunt thumbnail (extreme-hourglass cartoon build) is this
   model; the D0 render below is the visual proof.
4. **The GMod port is the same model.** `Helen_Parr_GMod_port.rar` (the thumbnail-
   matched "Helen Parr [Gmod]" listing by SFMLab-Import, credits: model Skuddbutt,
   SFM port JawSFM, GMod port zikielelel) contains `Helen_Parr_BodyRelis2.mdl`,
   which carries the same anatomy flex family as the SFM set (BodyPussyOpen/Gape/
   Grip/Aroused, BodyVaginaHide, hard-nipple flexes — concatenated name variants).

**Outcome: substitute proven.** The canonical set is the SFM set from item 3299,
latest version **V1.5b**. Nothing was substituted from a different model or maker.

## Files landed here (SHA-256 verified against the download lane's published hashes)

| File | SHA-256 | Notes |
|---|---|---|
| Helen_Parr_Elastigirl_V1.0.rar | f174e9c6be4bc72a006a8ea797e19b02177e41067b738f1ac2ee41cfa147931b | SFM, item 3299 |
| Helen_Parr_Elastigirl_v1.1.rar | f46448987802a7422f06618c73d141e1cc326243f0ba6d2005a5e4e38520ae37 | SFM |
| Helen_Parr_Elastigirl_v1.2.rar | 5c9e86e25d9baf1103a54fcaa94072227d4209cae1d6690627dd4f1f86042c11 | SFM |
| Helen_Parr_Elastigirl_v1.3.rar | 2a9a24a1866aec608ecbdedac29b337119355a53f82f00cc36539c5210581c59 | SFM |
| Helen_Parr_Elastigirl_v1.4.rar | 26c6255eaf249b564a0694f8109e5258b52dc053e323b576c49a5da95aac9d4b | SFM |
| Helen_Parr_Elastigirl_v1.5.rar | 8f245071d1980c4c3a886f46f097d6bd52a65a821ca0f26ecefe9e3e589715a9 | SFM |
| Helen_Parr_Elastigirl_v1.5b.rar | b1958d92e3732b4ab7eb5eeb00ea64f59cbeefcfa54daae3a24ee83796bec0de | **SFM — CANONICAL (latest)** |
| Helen_Parr_GMod_port.rar | a11133b0e4a1397152fd6c4691d3b6df3f72feebe84fdb5fd2da7033fc9686f8 | GMod port of the same model |

Licence stated on both listings: **CC0 1.0** public domain dedication.

Extracted working copies: `extracted/v15b/` (canonical SFM set) and
`extracted/gmod/helen/` (GMod port). Conversion/inspection tooling in `tools/`
(custom MDL/VVD/VTX parser + VTF decoder + Blender render script — the standard
Crowbar route is Windows-only, so the compiled models were parsed directly).

## D0 / anatomy result

**PASS (file-confirmed)** — full entry in
`~/workspace/xxxsl-review/signings2/D0_CHECKS.md`. Visual proof:
`~/workspace/xxxsl-review/signings2/d0-helen-parr.png` (front render of the nude
body group at flex-default, extracted from the V1.5b set: full nude body, nipples,
modeled genitals, extreme-hourglass build exactly as pictured).

Not recovered / not included: the SFM listing's external MEGA "Subdivided/Smoothed
Body" extra (off-site link, not part of the item's own files) and the "shaved"
texture prototype mentioned on the GMod page (its filedropper host is dead, per a
2023 comment on the page). Neither is part of the canonical model.
