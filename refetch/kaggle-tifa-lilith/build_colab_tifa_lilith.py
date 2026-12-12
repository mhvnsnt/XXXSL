"""Build Colab notebook Lilith+Tifa export.

Why Colab (Dec 11 night): Kaggle backend SIGKILLs Blender glTF export
subprocess ~11s both models (Lilith RSS peak 903MB/31GB, count 52;
Tifa 9188) — not OOM. Colab T4 cleared, Adri render completed there.
Reuses verified Kaggle split notebooks cells verbatim except paths
/kaggle/working -> /content, merged Lilith first then Tifa, with
zip-download checkpoints after Lilith and at end. Exporter unchanged.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    with open(os.path.join(HERE, name)) as f: return json.load(f)["cells"]

def src(c):
    s = c["source"]
    return "".join(s) if isinstance(s, list) else s

def adapt(c):
    c = dict(c); c["source"] = src(c).replace("/kaggle/working", "/content")
    c["outputs"] = []; c["execution_count"] = None
    return c

def md(s): return {"cell_type":"markdown","metadata":{},"source":s}
def code(s): return {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s}

lil = [adapt(c) for c in load("kaggle_lilith_only.ipynb")]
tif = [adapt(c) for c in load("kaggle_tifa_v2.ipynb")]
# lil: 0 md,1 env,2 install,3-6 writefiles,7 dl,8 count,9 export,10 verify,11 split,12 stills,13 ls
# tif: 0 md,1 env,2 install,3-6 writefiles,7 dl,8 extract,9 count,10 export,11 verify,12 split,13 stills,14 ls
assert "Lilith ONLY" in src(lil[0]) and "Tifa v2" in src(tif[0])

zip_lilith = code(
"# CHECKPOINT DOWNLOAD Lilith zip (GLB+pieces+reports) before Tifa starts.\n"
"import os, zipfile\n"
"WORK='/content/tifa-lilith'; zp='/content/lilith-export.zip'\n"
"names=[n for n in os.listdir(WORK) if n.startswith(('lilith','checkpoint-lilith')) and not n.endswith('.blend')]\n"
"with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:\n"
"    for n in sorted(names): z.write(os.path.join(WORK,n),n)\n"
"    for n in sorted(os.listdir(WORK+'/out')):\n"
"        if n.startswith(('lilith','manifest-lilith')): z.write(WORK+'/out/'+n,'out/'+n)\n"
"print('lilith zip',os.path.getsize(zp),'bytes')\n"
"try:\n"
"    from google.colab import files; files.download(zp)\n"
"except Exception as e: print('download via Files panel:',zp,e)\n")

zip_final = code(
"# FINAL DOWNLOAD zip: both GLBs pieces+manifests+reports+stills (sources excluded).\n"
"import os, zipfile\n"
"WORK='/content/tifa-lilith'; zp='/content/tifa-lilith-export.zip'\n"
"skip=('.blend','.zip')\n"
"with zipfile.ZipFile(zp,'w',zipfile.ZIP_STORED) as z:\n"
"    for root,dirs,files_ in os.walk(WORK):\n"
"        dirs[:]=[d for d in dirs if d!='tifa_textures']\n"
"        for n in sorted(files_):\n"
"            if n.endswith(skip) or n.endswith(('.py',)): continue\n"
"            p=os.path.join(root,n); z.write(p,os.path.relpath(p,WORK))\n"
"print('final zip',os.path.getsize(zp),'bytes')\n"
"try:\n"
"    from google.colab import files; files.download(zp)\n"
"except Exception as e: print('download via Files panel:',zp,e)\n")

cells = [md("# Lilith + Tifa — LANE3 export on Colab (52 / 9,188 morphs)\n\n"
            "Kaggle backend SIGKILLs export subprocess ~11s both models (not OOM: Lilith peak 903MB/31GB). "
            "Colab T4 cleared Dec 11 night. Run all cells in order: Lilith first, checkpoint zip downloads, then Tifa. "
            "Blender 5.2.0 own glTF exporter, morphs True/True, verify 52=52 and 9,188=9,188, split ≤50MB + manifest, stills last non-fatal. "
            "Links expire Dec 13, 2026 12:42 CST. Free T4/CPU only, nothing bought/deleted."),
         lil[1], lil[2]] + lil[3:7] + lil[7:12] + [zip_lilith] + tif[7:13] + [lil[12], tif[13], zip_final,
         code("!ls -lh /content/tifa-lilith/*.glb /content/tifa-lilith/out/ && sha256sum /content/tifa-lilith/lilith.glb /content/tifa-lilith/tifa.glb")]

nb = {"cells":cells,
      "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
                  "language_info":{"name":"python","version":"3.12"},
                  "accelerator":"GPU","colab":{"provenance":[]}},
      "nbformat":4,"nbformat_minor":5}
for i,c in enumerate(nb["cells"]): c["id"]="cell-%02d"%(i+1)
out=os.path.join(HERE,"colab_tifa_lilith_export.ipynb")
with open(out,"w") as f: json.dump(nb,f,indent=1)
print("wrote",out,len(cells),"cells",os.path.getsize(out),"bytes")
