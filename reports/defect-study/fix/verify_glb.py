"""Verify a fixed GLB against its expect.json + preservation rules.
Usage: python3 verify_glb.py <file.glb> <expect.json> <baseline_joints> [min_images]
baseline_joints: expected joint count for the main skin (from bring-up sheet).
Prints PASS/FAIL lines; exit code 0 only if all hard checks pass.
min_images: pass -1 to report-only (texture pack pending)."""
import json, struct, sys

path, exp_path = sys.argv[1], sys.argv[2]
baseline_joints = int(sys.argv[3])
min_images = int(sys.argv[4]) if len(sys.argv) > 4 else 1
exp = json.load(open(exp_path))

data = open(path, "rb").read()
assert data[:4] == b"glTF"
(ln,) = struct.unpack_from("<I", data, 12)
js = json.loads(data[20:20 + ln])

ok = True
def check(label, cond, detail=""):
    global ok
    print(("PASS " if cond else "FAIL ") + label + (f" — {detail}" if detail else ""))
    if not cond:
        ok = False

# 1. mesh name set + morph targets
got = {}
for m in js.get("meshes", []):
    got[m.get("name")] = max((len(p.get("targets", [])) for p in m["primitives"]), default=0)
check("mesh set == D0 keep list", set(got) == set(exp["meshes"]),
      f"extra={sorted(set(got) - set(exp['meshes']))} missing={sorted(set(exp['meshes']) - set(got))}")
for name, want in exp["meshes"].items():
    if name in got:
        check(f"morphs {name}", got[name] == want, f"got {got[name]} want {want}")

# 2. skins / joints
skins = js.get("skins", [])
joint_counts = sorted(len(s["joints"]) for s in skins)
main_ok = baseline_joints in joint_counts
check("main skin joint count", main_ok, f"skins={[(s.get('name'), len(s['joints'])) for s in skins]} want {baseline_joints}")
joint_names = set()
for s in skins:
    for j in s["joints"]:
        joint_names.add(js["nodes"][j].get("name"))
check("no neutral_bone joint", "neutral_bone" not in joint_names)

# 3. images
n_img = len(js.get("images", []))
if min_images >= 0:
    check("embedded images", n_img >= min_images, f"got {n_img} want >= {min_images}")
else:
    print(f"INFO embedded images: {n_img} (texture pack pending — report only)")

# 4. no transmission extension anywhere; specular factors sane
ext_used = js.get("extensionsUsed", [])
check("no KHR_materials_transmission", "KHR_materials_transmission" not in ext_used)
bad = []
for m in js.get("materials", []):
    e = m.get("extensions", {})
    if "KHR_materials_transmission" in e:
        bad.append((m.get("name"), "transmission present"))
    cf = e.get("KHR_materials_specular", {}).get("specularColorFactor")
    if cf and max(cf) > 1.0:
        bad.append((m.get("name"), f"specularColorFactor {cf}"))
check("material extensions sane", not bad, str(bad))

print("VERDICT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
