# Batch A physics-playground inventory — summary

16 served GLBs from mhvnsnt/physics-playground-pwa examples/ (Tier 4) + Megami final-combine-v2 (western-heart, tattoos+afro). Quaternius/KayKit excluded. Full downloads hashed+parsed then cleared from /tmp (Megami served already local; Megami-final JSON-range fetched, sha from release record). Sparse-checkout of all dirs failed disk-quota, so raw download per file was used.

| Character | Size B | Meshes | Morph entries (unique) | Anims | Joints/skin | Images | Mats | Base-default |
|---|---:|---:|---:|---:|---|---:|---:|---|
| Scarlett | 22,025,596 | 8 | 17 (17) | 2 | [1111] | 16 | 14 | YES |
| Madelyn | 7,444,140 | 5 | 0 (0) | 3 | [522] | 17 | 14 | PARTIAL |
| Pond | 12,233,228 | 8 | 75 (66) | 3 | [224] | 10 | 9 | YES |
| Ryusan | 2,121,260 | 8 | 0 (0) | 1 | [73, 73, 73, 73, 73, 73, 73, 73] | 0 | 2 | PARTIAL |
| Tobi | 4,119,856 | 11 | 0 (0) | 1 | [73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73] | 6 | 11 | PARTIAL |
| Menajerii | 14,008,816 | 28 | 0 (0) | 2 | [52] | 0 | 69 | YES structurally |
| Megami | 18,653,568 | 24 | 474 (474) | 0 | [54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54] | 64 | 52 | YES |
| Chatur | 2,032,456 | 1 | 0 (0) | 2 | [52] | 5 | 3 | YES as bare base only |
| Lae'zel | 4,756,452 | 2 | 0 (0) | 1 | [418] | 0 | 7 | NO in served file |
| Jessy 2.0 | 14,802,848 | 8 | 105 (45) | 6 | [526, 104] | 7 | 9 | UNKNOWN/PARTIAL |
| Yeah!-Chan | 4,818,840 | 30 | 112 (63) | 1 | [74] | 0 | 16 | YES |
| Spooki | 3,385,620 | 11 | 0 (0) | 2 | [284] | 1 | 10 | YES |
| Essi | 13,553,112 | 16 | 253 (106) | 3 | [501, 501, 501, 501, 501, 501, 501, 501, 501, 501, 501, 501, 41, 41, 41] | 11 | 8 | YES |
| Poppy | 11,880,752 | 20 | 235 (121) | 3 | [425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 425, 29, 11, 29] | 17 | 10 | YES |
| Qhala | 4,931,052 | 8 | 128 (86) | 2 | [1463, 1463, 1463, 1463, 1463, 1463, 1463, 1463] | 10 | 10 | YES as creature base |
| O'rn | 21,076,032 | 15 | 65 (20) | 3 | [460, 460, 460, 460, 460, 460, 460, 460, 460, 460, 460, 460, 460, 22] | 35 | 17 | PARTIAL/UNKNOWN |
| Megami (final-combine-v2, tattoos+afro) | 143,584,388 | 13 | 486 (476) | 0 | [470, 21] | 34 | 42 | YES |

## Missing / re-downloaded / paid-only (plain)
- Re-downloaded this run: Scarlett, Madelyn, Pond, Ryusan, Tobi, Menajerii, Chatur, Lae'zel, Jessy 2.0, Yeah!-Chan, Spooki, Essi, Poppy, Qhala, O'rn (raw from pwa main). Megami served already local in landing/pwa clone. Megami final-combine-v2 JSON-range fetched from western-heart release (full 143MB download timed out/cleared; sha f464e6d7… from release record).
- Source originals with more than served, FREE in releases (verified, not re-downloaded locally due 100–630MB size/quota): Essi/Poppy/Qhala/O'rn blends in pwa model-intake-20261108; Pond/Ryusan/Tobi/Chatur blends in WH smutbase6-fidelity-sources-20261106; Menajerii Vixen + Megami Parvati masters in WH megami-menajerii-smutbase-20261023; Scarlett blends in WH scarlett-source-blends-v1.
- Missing/no release found: Madelyn original blend (153 morphs claimed, served 0 — biggest gap), Lae'zel blend (local-only), Jessy_v2.blend (local-only), Yeah!-Chan/Spooki sources.
- Paid-only: NONE found. All licences CC/CC0/Beerware/SmutBase intake or 'as reported' (Jessy, Spooki); no paid gate evidenced in repo records.
- Record mismatches: Scarlett served 1111 joints vs 251 claimed; Madelyn served 0 morphs/522 joints vs 153/170 claimed; Megami served 54-joint skins vs 52 claimed; Jessy served 14.8MB vs 15.7MB claimed, Spooki 3.39MB vs 2.71MB claimed.
- Statue/Tripo: none of the 16 is a Tripo statue; all rigged/skinned. Lae'zel served is single fused body mesh (not separable).
- Physics extensions: none in any file (no spring-bone/VRM ext); physics is bone chains + external profiles in content/profiles/.

Per-character sheets: scarlett.md … orn.md, megami.md, megami-final.md; raw parse: inventory.json + megami-final.json.
