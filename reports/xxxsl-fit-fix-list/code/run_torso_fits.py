import json,os,subprocess,sys
ROOT=os.path.expanduser('~/workspace/xxxsl-fit-fix-list')
BL=os.path.expanduser('~/workspace/tools/blender-5.3.1-linux-x64/blender')
GIRLS=[
 dict(girl='eirie',model_glb=os.path.expanduser('~/workspace/xxxsl-game/siren_league_game/models/eirie_live_baked.glb'),morph_overrides={'tpl_body_eirie':1.0,'tpl_face_nanami':1.0},color=[0.75,0.08,0.18]),
 dict(girl='dani',model_glb=os.path.expanduser('~/workspace/xxxsl-lineup-idle/godot-proof/models/dani_anim.glb'),morph_overrides={},color=[0.10,0.10,0.12]),
 dict(girl='lilith',model_glb=os.path.expanduser('~/workspace/xxxsl-lilith-industry-retarget/godot-proof/models/lilith_anim.glb'),morph_overrides={'DAZ':1.0,'Top_Squish_THICC':1.0},color=[0.16,0.05,0.22]),
]
reports=[]
for g in GIRLS:
 for garment in ('torso_top','torso_bottom'):
  cfg=dict(g,garment=garment,out_glb=f"{ROOT}/models/{g['girl']}_{garment}_fitted.glb",hide_out_glb=f"{ROOT}/models/{g['girl']}_{garment}_body_hide.glb")
  cp=f"{ROOT}/models/{g['girl']}_{garment}.cfg.json"; json.dump(cfg,open(cp,'w'),indent=1)
  print('FIT',g['girl'],garment,flush=True)
  r=subprocess.run([BL,'-b','--python',f'{ROOT}/code/fit_pipeline.py','--',cp],capture_output=True,text=True,timeout=900)
  ok=[l for l in r.stdout.splitlines() if l.startswith('FIT_OK')]
  if not ok: print(r.stdout[-4000:],r.stderr[-2000:]); sys.exit(1)
  rep=json.loads(ok[0][7:]); reports.append(rep)
  print(g['girl'],garment,'verts',rep['verts'],'clear_med',rep['clearance_verified']['median_m'],'bytes',rep['bytes'],flush=True)
json.dump(reports,open(f'{ROOT}/models/torso_fit_reports.json','w'),indent=1)
print('ALL_FITS_OK',len(reports))
