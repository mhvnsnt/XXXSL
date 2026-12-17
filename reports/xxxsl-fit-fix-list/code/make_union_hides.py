"""Union body-hide from existing per-piece hide + fitted shells, no Blender.
Take top hide GLB (body minus top region); remove faces whose verts all lie
within 18mm of a bottom/socks fitted-shell vert (shell = body+7-9mm)."""
import json,struct,os,sys
ROOT=os.path.expanduser('~/workspace/xxxsl-fit-fix-list/models')
def load(p):
 d=open(p,'rb').read(); ln=struct.unpack('<I',d[12:16])[0]
 j=json.loads(d[20:20+ln]); off=20+ln
 bln=struct.unpack('<I',d[off:off+4])[0]; buf=d[off+8:off+8+bln]
 return j,bytearray(buf)
def acc(j,buf,i):
 a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]
 st=bv.get('byteStride'); n=a['count']; t=a['type']; ct=a['componentType']
 comp={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[t]
 fmt={5126:'f',5123:'H',5125:'I',5121:'B'}[ct]; sz=struct.calcsize(fmt)*comp
 base=bv.get('byteOffset',0)+a.get('byteOffset',0); out=[]
 for k in range(n):
  o=base+k*(st or sz); out.append(struct.unpack_from('<'+fmt*comp,buf,o))
 return out,a,bv
def shell_verts(girl,garment):
 j,buf=load(f'{ROOT}/{girl}_{garment}_fitted.glb'); pts=[]
 for m in j['meshes']:
  newprims=[]
  for pr in m['primitives']:
   pts+= [tuple(v) for v in acc(j,buf,pr['attributes']['POSITION'])[0]]
 return pts
def make(girl,key,extra):
 j,buf=load(f'{ROOT}/{girl}_torso_top_body_hide.glb')
 pts=[]
 for gar in extra: pts+=shell_verts(girl,gar)
 # grid hash 2cm
 grid={}
 for p in pts: grid.setdefault(tuple(int(c/0.02) for c in p),[]).append(p)
 def near(p):
  c=tuple(int(x/0.02) for x in p)
  for dx in(-1,0,1):
   for dy in(-1,0,1):
    for dz in(-1,0,1):
     for q in grid.get((c[0]+dx,c[1]+dy,c[2]+dz),[]):
      if sum((a-b)**2 for a,b in zip(p,q))<0.018**2: return True
  return False
 removed=0
 for m in j['meshes']:
  newprims=[]
  for pr in m['primitives']:
   if 'indices' not in pr: continue
   pos=acc(j,buf,pr['attributes']['POSITION'])[0]
   idx=[x[0] for x in acc(j,buf,pr['indices'])[0]]
   keep=[]
   for t in range(0,len(idx)-2,3):
    tri=idx[t:t+3]
    if all(near(pos[v]) for v in tri): removed+=1
    else: keep+=tri
   # write new index buffer appended
   fmt='I' if max(keep or [0])>65535 else 'H'
   data=b''.join(struct.pack('<'+fmt,v) for v in keep)
   while len(buf)%4: buf.append(0)
   j['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=len(data)))
   buf+=data
   j['accessors'].append(dict(bufferView=len(j['bufferViews'])-1,componentType=5125 if fmt=='I' else 5123,count=len(keep),type='SCALAR'))
   pr['indices']=len(j['accessors'])-1
   if keep: newprims.append(pr)
  m['primitives']=newprims
 j['buffers'][0]['byteLength']=len(buf)
 jb=json.dumps(j).encode(); jb+=b' '*((4-len(jb)%4)%4)
 out=f"{ROOT}/{girl}_hide_{key}.glb"
 with open(out,'wb') as f:
  f.write(struct.pack('<III',0x46546C67,2,12+8+len(jb)+8+len(buf)))
  f.write(struct.pack('<II',len(jb),0x4E4F534A)); f.write(jb)
  f.write(struct.pack('<II',len(buf),0x004E4942)); f.write(buf)
 print(girl,key,'removed_faces',removed,'bytes',os.path.getsize(out))
for girl in ('eirie','dani','lilith'):
 make(girl,'bottom_top',['torso_bottom'])
 make(girl,'bottom_socks_top',['torso_bottom','knee_high_socks'])
 make(girl,'socks_top',['knee_high_socks'])
 make(girl,'bottom_socks',['torso_bottom','knee_high_socks'])
