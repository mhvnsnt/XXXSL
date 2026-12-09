import hashlib, json, os, subprocess, sys
REPO = os.path.expanduser("~/workspace/xxxsl-git-land")
DL = os.path.expanduser("~/workspace/browser_downloads/sess-3590570284")
PS = 20971520
def sha(b): return hashlib.sha256(b).hexdigest()
def run(*a):
    r = subprocess.run(a, cwd=REPO, capture_output=True, text=True)
    if r.returncode != 0: raise RuntimeError(f"{a}\n{r.stdout}\n{r.stderr}")
    return r.stdout.strip()
def land(slug, dlfile, clean_name, meta):
    data = open(os.path.join(DL, dlfile),'rb').read()
    pieces = [data[i:i+PS] for i in range(0, len(data), PS)]
    man = {"original_filename": clean_name, "downloaded_as": dlfile,
           "total_size_bytes": len(data), "sha256": sha(data),
           "piece_size_bytes": PS, "piece_count": len(pieces),
           "reassemble": f"cat piece-* > {clean_name}",
           "landed": "2026-12-08", **meta, "pieces": []}
    blobs = {}
    for i,p in enumerate(pieces):
        nm = f"piece-{i:03d}"
        man["pieces"].append({"name": nm, "size": len(p), "sha256": sha(p)})
        blobs[f"binaries-pieces/{slug}/{nm}"] = p
    blobs[f"binaries-pieces/{slug}/manifest.json"] = json.dumps(man, indent=2).encode()
    for attempt in range(8):
        run("git","fetch","origin","main","--quiet")
        tip = run("git","rev-parse","origin/main")
        idx = f"/tmp/idx-{slug}-{attempt}-{os.getpid()}"
        env = dict(os.environ, GIT_INDEX_FILE=idx)
        for f_ in (idx, idx + ".lock"):
            if os.path.exists(f_): os.remove(f_)
        subprocess.run(["git","read-tree",tip], cwd=REPO, env=env, check=True, capture_output=True)
        for path, content in blobs.items():
            h = subprocess.run(["git","hash-object","-w","--stdin"], cwd=REPO, input=content, capture_output=True).stdout.decode().strip()
            subprocess.run(["git","update-index","--add","--cacheinfo",f"100644,{h},{path}"], cwd=REPO, env=env, check=True, capture_output=True)
        tree = subprocess.run(["git","write-tree"], cwd=REPO, env=env, capture_output=True).stdout.decode().strip()
        commit = subprocess.run(["git","commit-tree",tree,"-p",tip,"-m",f"Land {slug} (RenderHub free get, 2026-12-08): original zip in {len(pieces)} pieces + manifest with SHA-256"], cwd=REPO, capture_output=True).stdout.decode().strip()
        r = subprocess.run(["git","push","origin",f"{commit}:main"], cwd=REPO, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"{slug}: LANDED {commit[:7]} ({len(pieces)} pieces, {len(data)} B, sha {man['sha256'][:12]})", flush=True)
            return commit
        print(f"{slug}: push rejected (attempt {attempt+1}), rebuilding on new tip", flush=True)
    raise RuntimeError(f"{slug}: could not land after retries")
ITEMS = {
 "arzu": ("browser-download-20261209T014651.175832609Z-4-arzu_for_genesis_8_female.zip","arzu_for_genesis_8_female.zip",
    {"pack":"Arzu for Genesis 8 Female","maker":"GordoElcorado","source":"https://www.renderhub.com/gordoelcorado/arzu-for-genesis-8-female","licence":"RenderHub Extended Use License ($0.00 free download)","contents":"DAZ G8F character pack: Arzu Body + Head morphs (.dsf, full-delta vs Genesis8Female base, 16556 verts), eyebrow geometry, full skin texture set (face/torso/arms/legs/mouth/eyes, diffuse+bump+normal+specular), material presets: skin, eyebrows, eyelashes, 3 eye, 4 lip, 4 makeup options. No clothing, no hair in pack."}),
 "nanami": ("browser-download-20261209T014628.313351772Z-3-nanami_for_genesis_8_female.zip","nanami_for_genesis_8_female.zip",
    {"pack":"Nanami for Genesis 8 Female","maker":"Voyage","source":"https://www.renderhub.com/voyage/nanami-for-genesis-8-female","licence":"RenderHub Extended Use License ($0.00 free download)","contents":"DAZ G8F character pack: Nanami Body + Head morphs (.dsf vs Genesis8Female base), eyebrow geometry, full skin texture set, material presets: skin, eyebrows, eyelashes, 5 lip, 5 makeup options. No clothing, no hair in pack."}),
 "meena": ("browser-download-20261209T014542.289726526Z-2-meena_for_genesis_8_female.zip","meena_for_genesis_8_female.zip",
    {"pack":"Meena for Genesis 8 Female","maker":"zaap (ZaapZone)","source":"https://www.renderhub.com/zaap/meena-for-genesis-8-female","licence":"RenderHub Extended Use License ($0.00 free download)","contents":"DAZ G8F character pack: ZZ Meena combined + Body + Head morphs, 4 JCMs (abdomen/chest/thigh L/R), brows + eyelashes + tear add-on geometries with full lash morph/FACS sets (152 .dsf total), skin texture set (18 maps), Iray Uber material + add-on MATs. No clothing, no hair in pack."}),
 "gymbo-fantasy-fbb": ("browser-download-20261209T014519.304555229Z-1-fantasy_sized_bodybuilder_body_hd_morph_for_genesis_881.zip","fantasy_sized_bodybuilder_body_hd_morph_for_genesis_881.zip",
    {"pack":"Fantasy Sized Bodybuilder Body HD Morph for Genesis 8/8.1","maker":"Gymbo","source":"https://www.renderhub.com/gymbo/fantasy-sized-bodybuilder-body-hd-morph-for-genesis-88-1","licence":"RenderHub Extended Use License ($0.00 free download)","contents":"Component (additive dial): 1 full-delta body morph .dsf (16556 verts vs Genesis8Female base) + 1 .dhdm HD detail file. No textures, no presets."}),
 "gymbo-female-bodybuilder": ("browser-download-20261209T014454.806292460Z-0-female_bodybuilder_body_hd_morph_for_genesis_881_female.zip","female_bodybuilder_body_hd_morph_for_genesis_881_female.zip",
    {"pack":"Female Bodybuilder Body HD Morph for Genesis 8/8.1 Female","maker":"Gymbo","source":"https://www.renderhub.com/gymbo/female-bodybuilder-body-morph-for-genesis-88-1-female","licence":"RenderHub Extended Use License ($0.00 free download)","contents":"Component (additive dial): 1 full-delta body morph .dsf (16556 verts vs Genesis8Female base) + 1 .dhdm HD detail file. No textures, no presets."}),
}
if __name__ == "__main__":
    for slug in sys.argv[1:]:
        dl, clean, meta = ITEMS[slug]
        land(slug, dl, clean, meta)
