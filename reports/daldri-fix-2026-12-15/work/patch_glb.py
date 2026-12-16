import json,struct,io,sys,colorsys,copy
from PIL import Image
inp,outp=sys.argv[1],sys.argv[2]
bake_dir=sys.argv[3] if len(sys.argv)>3 else "/tmp/daldri-fix"
d=open(inp,'rb').read(); ln=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+ln])
off=20+ln; bln=struct.unpack('<I',d[off:off+4])[0]; binb=bytearray(d[off+8:off+8+bln])
def add_image(path,name):
 img=Image.open(path).convert('RGBA')
 buf=io.BytesIO(); img.save(buf,'PNG'); png=buf.getvalue()
 while len(binb)%4: binb.append(0)
 bv={'buffer':0,'byteOffset':len(binb),'byteLength':len(png)}; binb.extend(png)
 j['bufferViews'].append(bv); j['images'].append({'name':name,'mimeType':'image/png','bufferView':len(j['bufferViews'])-1})
 j['textures'].append({'sampler':0,'source':len(j['images'])-1})
 print("ADDIMG",name,img.size,len(png),"tex",len(j['textures'])-1)
 return len(j['textures'])-1
tex={}
for key,fname in [('skin','bake_skin.png'),('face','bake_face.png'),('hair','bake_hair.png'),('stockings','bake_stockings.png'),('iris','bake_iris.png'),('iris001','bake_iris001.png')]:
 try: tex[key]=add_image(f"{bake_dir}/{fname}",f"daldri-baked-{key}")
 except Exception as e: print("NO BAKE",key,e)
mats={m.get('name'):m for m in j['materials']}
def pbr(m): return m.setdefault('pbrMetallicRoughness',{})
# Eye glass: source Glass+Transparent mix, diffuse alpha 0.128 -> transparent cornea
m=mats['Eye glass']; m['alphaMode']='BLEND'; p=pbr(m); p.update({'baseColorFactor':[1,1,1,0.08],'metallicFactor':0,'roughnessFactor':0.05}); p.pop('baseColorTexture',None)
# Iris: baked gradient if present else hue-shifted ramp solid
def hue_shift(rgb,shift,value_scale):
 h,s,v=colorsys.rgb_to_hsv(*rgb); return list(colorsys.hsv_to_rgb((h+shift)%1,s,v*value_scale))+[1]
# clone Blue iris for second prim (Blue iris.001 in source)
iris_idx=[i for i,m in enumerate(j['materials']) if m.get('name')=='Blue iris'][0]
clone=copy.deepcopy(j['materials'][iris_idx]); clone['name']='Blue iris.001'; j['materials'].append(clone); clone_idx=len(j['materials'])-1
for node in j['nodes']:
 if node.get('name') in ('Eye L.001','Eye R.001'):
  prims=j['meshes'][node['mesh']]['primitives']
  if len(prims)>=4: prims[3]['material']=clone_idx
m=mats['Blue iris']; p=pbr(m)
if 'iris' in tex: p['baseColorTexture']={'index':tex['iris']}; p.pop('baseColorFactor',None)
else: p['baseColorFactor']=hue_shift((0,0.102,0.307),0.34,0.4)
p['metallicFactor']=0; p['roughnessFactor']=0.3
p=pbr(clone)
if 'iris001' in tex: p['baseColorTexture']={'index':tex['iris001']}; p.pop('baseColorFactor',None)
else: p['baseColorFactor']=hue_shift((0,0.252,0.688),0.34,1.0)
p['metallicFactor']=0; p['roughnessFactor']=0.3
print("IRIS factors",pbr(mats['Blue iris']).get('baseColorFactor'),pbr(clone).get('baseColorFactor'))
# Hair with red: baked pink gradient, opaque (source alpha mix factor 0 -> 1)
m=mats['Hair with red']; p=pbr(m); m.pop('alphaMode',None); m.pop('alphaCutoff',None)
if 'hair' in tex: p['baseColorTexture']={'index':tex['hair']}
else: p['baseColorFactor']=[1.0,0.7758,0.9647,1]
# Material.003 hair: solid source pink, alpha opaque, drop strand tex multiply
m=mats['Material.003']; p=pbr(m); m.pop('alphaMode',None); p.pop('baseColorTexture',None); p['baseColorFactor']=[1.0,0.7758229374885559,0.9646866321563721,1]
# Face: baked diffuse (Daldri Face + blush), drop makeup-as-base + wrong metallicRoughness
m=mats['Daldri Face.002']; p=pbr(m)
if 'face' in tex: p['baseColorTexture']={'index':tex['face']}
p.pop('metallicRoughnessTexture',None); p['metallicFactor']=0; p['roughnessFactor']=0.3
# Skin main: baked diffuse if present
m=mats['Daldri skin main.002']; p=pbr(m)
if 'skin' in tex: p['baseColorTexture']={'index':tex['skin']}
p['metallicFactor']=0
if 'roughnessFactor' not in p: p['roughnessFactor']=0.35
# Ears: source solid purple (linear)
m=mats['Daldri Skin.001']; p=pbr(m); p['baseColorFactor']=[0.4451944828033447,0.12744010984897614,0.5840782523155212,1]; p.pop('baseColorTexture',None); p.pop('metallicRoughnessTexture',None); p['metallicFactor']=0; p['roughnessFactor']=0.3
# Stockings: baked ramp-transformed socks
m=mats['Stockings']; p=pbr(m)
if 'stockings' in tex: p['baseColorTexture']={'index':tex['stockings']}
p['metallicFactor']=0; p['roughnessFactor']=0.85
# Eyebrows: source solid pink, alpha from strand tex; drop base tex multiply, keep blend
m=mats['Eyebrows']; p=pbr(m); p.pop('baseColorTexture',None)
# White highlight explicit
m=mats['White highlight']; p=pbr(m); p['baseColorFactor']=[1,1,1,1]

for nm,rough,nscale in [('Daldri skin main.002',0.62,0.35),('Daldri Face.002',0.58,0.35),('Daldri Skin.001',0.58,0.35),('Hair with red',0.55,0.5),('Material.003',0.55,0.5),('Eyebrows',0.55,0.5)]:
    m=mats[nm]; p=pbr(m); p['roughnessFactor']=rough; p['metallicFactor']=0
    if nm=='Daldri skin main.002': p.pop('metallicRoughnessTexture',None)
    if 'normalTexture' in m: m['normalTexture']['scale']=nscale

# Vertex colors are shader masks (Shine/Attribute/Blush), not tint: remove COLOR_0 multiply
removed=0
for me in j['meshes']:
 for pr in me['primitives']:
  if 'COLOR_0' in pr['attributes']: del pr['attributes']['COLOR_0']; removed+=1
print("COLOR_0 removed from",removed,"prims")
j['buffers'][0]['byteLength']=len(binb)
js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*((4-len(js)%4)%4)
while len(binb)%4: binb.append(0)
out=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(binb))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(binb),b'BIN\x00')+bytes(binb)
open(outp,'wb').write(out); print(outp,len(out))
