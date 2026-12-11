import json, struct, os, sys
MODELS = {
 "mei":"mei.glb","frieren":"frieren.glb","midna":"midna.glb","laura":"laura_matsuda.glb",
 "marisa":"marisa.glb","menat":"menat.glb","katarin":"katarin.glb","valentina":"valentina.glb",
 "mandy":"mandy.glb","lucia-hobossy":"lucia_hobossy.glb","lucia-sk1p":"lucia_sk1p.glb",
 "vicki":"vicki.glb","vicki-std":"vicki_std.glb","shadowheart":"shadowheart.glb",
 "eirie":"eirie.glb","arzu":"arzu.glb","gymbo-bodybuilder":"gymbo-bodybuilder.glb",
 "gymbo-fantasy":"gymbo-fantasy.glb","mukta":"mukta.glb","meena":"meena.glb",
 "anemi":"anemi.glb","nanami":"nanami.glb",
 "dani-vega":"dani_vega.glb",
 "frieren-baked":"frieren_baked.glb","katarin-baked":"katarin_baked.glb",
}
import os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
BASE=os.path.join(ROOT,"models")+os.sep
def glb_json(path):
    with open(path,'rb') as f:
        magic,ver,length=struct.unpack('<III',f.read(12))
        assert magic==0x46546C67, path
        clen,ctype=struct.unpack('<II',f.read(8))
        return json.loads(f.read(clen))
out={}
for slug,fn in MODELS.items():
    p=BASE+fn
    if not os.path.exists(p):
        print(slug,"MISSING"); continue
    g=glb_json(p)
    prof={}
    total_targets=0
    for mi,mesh in enumerate(g.get('meshes',[])):
        names=(mesh.get('extras') or {}).get('targetNames') or []
        weights=mesh.get('weights') or []
        total_targets+=len(names)
        for i,n in enumerate(names):
            w=weights[i] if i<len(weights) else 0.0
            if abs(w)>1e-4:
                prof.setdefault(n,[]).append({"mesh":mesh.get('name',''),"mesh_index":mi,"value":round(float(w),6)})
    out[slug]={"file":"models/"+fn,"total_targets":total_targets,"authored_nonzero":prof}
    print(slug,"targets",total_targets,"nonzero",len(prof), {k:v[0]['value'] for k,v in list(prof.items())[:12]})
profiles={"_about":"Authored morph default weights read from each GLB mesh.weights + extras.targetNames. Godot imports blend shapes at 0 and ignores GLB weights, so game spawn and the D0 shooter apply these via league/authored_morphs.gd. Regenerate with league/tools/extract_authored_morphs.py.","girls":{}}
for slug,d in out.items():
    profiles["girls"][slug]={"file":d["file"],"total_targets":d["total_targets"],"values":{k:v[0]["value"] for k,v in d["authored_nonzero"].items()}}
json.dump(profiles,open(os.path.join(ROOT,"league","data","authored_morph_profiles.json"),"w"),indent=1)
