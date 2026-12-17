import json,os,subprocess,sys,hashlib
ROOT=os.path.expanduser('~/workspace/xxxsl-fit-fix-list')
BL=os.path.expanduser('~/workspace/tools/blender-5.3.1-linux-x64/blender')
GIRLS=[
 dict(girl='eirie',model_glb=os.path.expanduser('~/workspace/xxxsl-game/siren_league_game/models/eirie_live_baked.glb'),morph_overrides={'tpl_body_eirie':1.0,'tpl_face_nanami':1.0},color=[0.75,0.08,0.18]),
 dict(girl='dani',model_glb=os.path.expanduser('~/workspace/xxxsl-lineup-idle/godot-proof/models/dani_anim.glb'),morph_overrides={},color=[0.10,0.10,0.12]),
 dict(girl='lilith',model_glb=os.path.expanduser('~/workspace/xxxsl-lilith-industry-retarget/godot-proof/models/lilith_anim.glb'),morph_overrides={'DAZ':1.0,'Top_Squish_THICC':1.0},color=[0.16,0.05,0.22]),
]
UNIONS=[('bottom+top',['torso_top','torso_bottom']),('bottom+socks+top',['torso_top','torso_bottom','knee_high_socks']),('socks+top',['torso_top','knee_high_socks']),('bottom+socks',['torso_bottom','knee_high_socks'])]
unions={}
for g in GIRLS:
 for key,parts in (UNIONS if g['girl']=='eirie' else UNIONS[:1]):
  out=f"{ROOT}/models/{g['girl']}_hide_{key.replace('+','_')}.glb"
  cfg=dict(g,garment='hide_union',union=parts,out_glb=f"{ROOT}/models/{g['girl']}_hide_union_tmp.glb",hide_out_glb=out)
  cp=f"{ROOT}/models/{g['girl']}_hide_{key.replace('+','_')}.cfg.json"; json.dump(cfg,open(cp,'w'),indent=1)
  print('UNION',g['girl'],key,flush=True)
  r=subprocess.run([BL,'-b','--python',f'{ROOT}/code/fit_pipeline.py','--',cp],capture_output=True,text=True,timeout=900)
  if 'FIT_OK' not in r.stdout: print(r.stdout[-3000:],r.stderr[-1500:]); sys.exit(1)
  unions[f"{g['girl']}:{key}"]=f"res://models/{os.path.basename(out)}"
  print(' union bytes',os.path.getsize(out),flush=True)
# registry (proof res:// paths + repo paths noted in report)
def item(girl,slot,garment,fit='DEFAULT BASE FIT'):
 return dict(id=f"{girl}_{garment}",girl=girl,garment=garment,fit=fit,
  glb=f"res://models/{girl}_{garment}_fitted.glb",
  body_hide_glb=f"res://models/{girl}_{garment}_body_hide.glb" if garment!='knee_high_socks' else '')
slots={'top':{'label':'Top','items':[]},'bottom':{'label':'Bottom','items':[]},'socks':{'label':'Socks / Stockings','items':[]}}
for g in GIRLS:
 girl=g['girl']
 slots['top']['items'].append(item(girl,'top','torso_top'))
 if girl=='eirie':
  v=item(girl,'top','torso_top','SEXY LOOSE / GLITCH WEARING DEFAULT (labeled variant)')
  v['id']='eirie_torso_top_sexy_loose_glitch_variant'; slots['top']['items'].append(v)
 slots['bottom']['items'].append(item(girl,'bottom','torso_bottom'))
 s=item(girl,'socks','knee_high_socks'); slots['socks']['items'].append(s)
reg=dict(system='permanent fit pipeline + creator equip + body-hide union (Dec 16 fix list)',
 creator_slots=slots,body_hide_unions=unions,
 rule='DEFAULT BASE FIT first per body, wear variants labeled, default always gettable back to; equip worn on model with body-hide swap; remove restores body')
json.dump(reg,open(f'{ROOT}/creator_fit_registry.json','w'),indent=1)
json.dump(reg,open(f'{ROOT}/proof/creator_fit_registry.json','w'),indent=1)
print('REGISTRY_OK unions',len(unions))
