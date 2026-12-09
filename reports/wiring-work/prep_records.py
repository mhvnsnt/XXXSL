import json, subprocess, os
REPO = os.path.expanduser("~/workspace/xxxsl-git-land")
W = os.path.expanduser("~/workspace/xxxsl-wiring/work/records")
os.makedirs(W, exist_ok=True)
def show(path):
    return subprocess.run(["git","show",f"origin/main:{path}"], cwd=REPO, capture_output=True).stdout
subprocess.run(["git","fetch","origin","main","--quiet"], cwd=REPO)
add = {
"arzu": """
## 6. FILE INVENTORY — pack in hand, landed 2026-12-08
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 85 files, 75.2 MB extracted.
- **State: IN REPO** — original zip in `binaries-pieces/arzu/` (pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/arzu/`.
- **Morphs (3 .dsf):** `Arzu Body.dsf` + `Arzu Head.dsf` — full-delta morphs against the Genesis 8 Female base geometry (parent `Genesis8Female.dsf`, vertex_count 16556, deltas for all 16556 verts); eyebrow geometry .dsf with skin-binding.
- **Presets (18 .duf):** Body/Head Apply+Remove (preset_shape), wearable brow preset; materials: Skin, Eyebrows, Eyelashes, Eyes x3 options, Lips x4 options, Makeup x4 options (preset_material).
- **Textures (33):** full skin set — face/torso/arms/legs/mouth diffuse + bump + normal + specular (27 at 4096x4096), eyes x3 colours, lashes, lips/makeup face variants (2000/2048).
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).
- **D0 verdict (file-level):** the pack carries no body mesh of its own — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused, nothing worn to remove. **Bare base: PASS by construction.** Anatomy: filename + full .duf/.dsf content scan = ZERO genital/anatomy content in the pack; anatomy arrives via the standard DAZ G8F Anatomical Elements add-on at port time (same status as the Shinteo girls). Port/render owed: the G8F base figure geometry (Genesis 8 Starter Essentials) is not on this machine yet — named gap, see FREE_GETS_LANDING_REPORT.md.
""",
"nanami": """
## 6. FILE INVENTORY — pack in hand, landed 2026-12-08
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 86 files, 94.5 MB extracted.
- **State: IN REPO** — original zip in `binaries-pieces/nanami/` (pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/nanami/`.
- **Morphs (3 .dsf):** `Nanami Body.dsf` + `Nanami Head.dsf` against the Genesis 8 Female base geometry (16556 verts); eyebrow geometry .dsf with skin-binding.
- **Presets (17 .duf):** Body/Head Apply+Remove, wearable brow preset; materials: Skin, Eyebrows, Eyelashes, Lips x5 options, Makeup x5 options.
- **Textures (31):** full skin set — face/torso/arms/legs/mouth with diffuse/bump/normal/specular (25 at 4096x4096), eyes/lashes/lips/makeup variants (2048).
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).
- **D0 verdict (file-level):** no body mesh in pack — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused. **Bare base: PASS by construction.** Anatomy: filename + content scan = ZERO genital/anatomy content in pack; via the DAZ G8F Anatomical Elements add-on at port time (same as Shinteo girls). Port/render owed: G8F base figure geometry not on this machine yet — named gap, see FREE_GETS_LANDING_REPORT.md.
""",
"meena": """
## 6. FILE INVENTORY — pack in hand, landed 2026-12-08
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 223 files, 122.0 MB extracted.
- **State: IN REPO** — original zip in `binaries-pieces/meena/` (pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/meena/`.
- **Character preset:** `MeenaG8F.duf` (character) + Complete/Body/Head Apply+Remove presets.
- **Morphs (152 .dsf):** `ZZ Meena` (combined) + `ZZ Meena Body` + `ZZ Meena Head`; 4 JCMs (AbdomenUpper, ChestLower, ThighBend L/R); brow geometry; eyelash geometry with the full DAZ lash morph set (~20 bs_Eyelashes* dials) + the complete G8F FACS lash-follow set (facs_bs_* / facs_cbs_*); tear add-on geometry.
- **Materials:** Iray Uber skin MAT + Brows/Lashes/Tear MATs (preset_material).
- **Textures (18):** face/torso/arms/legs/mouth diffuse+bump+specular (14 at 4096x4096), eye, lashes, tear maps.
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).
- **D0 verdict (file-level):** no body mesh in pack — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused. **Bare base: PASS by construction.** Anatomy: filename + content scan = ZERO genital/anatomy content in pack; via the DAZ G8F Anatomical Elements add-on at port time (same as Shinteo girls). Port/render owed: G8F base figure geometry not on this machine yet — named gap, see FREE_GETS_LANDING_REPORT.md.
"""}
for slug, txt in add.items():
    s = show(f"model-inventory/{slug}.md").decode()
    s = s.replace("(CANDIDATE)", "(IN REPO — pack landed 2026-12-08)")
    if "FILE INVENTORY — pack in hand" not in s:
        s = s.rstrip() + "\n" + txt
    open(os.path.join(W, f"sheet-{slug}.md"), "w").write(s)
    print(slug, "sheet prepared")
for cid, fname in [("gymbo-fantasy-fbb","gymbo-fantasy-fbb.json"),("gymbo-female-bodybuilder","gymbo-female-bodybuilder.json")]:
    d = json.loads(show(f"components/{fname}"))
    d["status"] = "landed"
    d["file"] = f"binaries-pieces/{cid}/ (original zip, pieces + manifest.json, landed 2026-12-08)"
    d["dial_file"] = "data/Daz 3D/Genesis 8/Female/Morphs/Gymbo/" + ("Fantasy Female Bodybuilder Morph.dsf + .dhdm (HD)" if cid=="gymbo-fantasy-fbb" else "Female Bodybuilder Morph.dsf + .dhdm (HD)")
    d["verified"] = "Full-delta morph vs Genesis8Female base, vertex_count 16556 (parsed from the .dsf in hand, 2026-12-08). Additive dial, never an overwrite."
    open(os.path.join(W, fname), "w").write(json.dumps(d, indent=1))
    print(cid, "registry prepared")
feed = json.loads(show("builds/siren_league_game/league/data/components.json"))
items = feed if isinstance(feed, list) else feed.get("components", [])
n = 0
for it in items:
    if it.get("id") in ("gymbo-fantasy-fbb","gymbo-female-bodybuilder"):
        it["status"] = "landed"; it["file"] = f"binaries-pieces/{it['id']}/ (original zip + manifest, 2026-12-08)"; n += 1
open(os.path.join(W, "feed-components.json"), "w").write(json.dumps(feed, indent=1))
print("feed prepared, entries updated:", n)
