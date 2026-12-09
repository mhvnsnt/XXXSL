import struct, json, sys
p=sys.argv[1]
d=open(p,'rb').read()
assert d[:4]==b'glTF'
ln=struct.unpack('<I',d[12:16])[0]
g=json.loads(d[20:20+ln])
skins=g.get('skins',[])
joints=sum(len(s.get('joints',[])) for s in skins)
morphs={}
for m in g.get('meshes',[]):
    morphs[m.get('name','?')]=max((len(pr.get('targets',[])) for pr in m['primitives']), default=0)
print(json.dumps({"file_bytes":len(d),"nodes":len(g.get('nodes',[])),"meshes":[m.get('name') for m in g.get('meshes',[])],"skins":len(skins),"total_joints":joints,"morph_targets_per_mesh":morphs,"total_morph_targets":sum(morphs.values()),"images":len(g.get('images',[])),"materials":len(g.get('materials',[])),"animations":len(g.get('animations',[]))},indent=1))
