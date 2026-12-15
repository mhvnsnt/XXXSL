"""WWE 2K fitting method applied to Dani/Eirie/Lilith.
Study findings (held Alexa/Bianca attire GLBs): pieces are separate slot
meshes (M_Jacket/M_Brassiere/M_Bottoms/M_Tights/M_Kneepad/M_Shoes/M_Hair)
skinned to the SAME skeleton as the body with body-identical weights, zero
morph targets; perfect CAS fit = authored on the one base body + body
regions hidden/replaced under clothing. Cross-body: measured landmark
Z-warp + cross-section girth profile + arm-direction rotation blended by
original arm weights + nearest-vertex weight transfer to target body
(the proven fixlane method), generalized per girl. Body-hide: target own
hair/gown hidden where attire covers."""
import bpy, os, math, json, sys
from mathutils import Vector
from mathutils.kdtree import KDTree

ROOT=os.path.expanduser('~/workspace/xxxsl-2k-fitting')
SRC=os.path.expanduser('~/workspace/xxxsl-base-default-law/files')
CAP=os.path.join(ROOT,'captures'); os.makedirs(CAP,exist_ok=True)
GIRLS={
 'dani': dict(path=os.path.expanduser('~/workspace/xxxsl-spawn-wiring/godot-proof/models/dani_anim.glb'),body='dani_vega_body',attire='bianca',over={}),
 'eirie':dict(over_tpl=True,path=os.path.expanduser('~/workspace/xxxsl-spawn-wiring/godot-proof/models/eirie_live_baked.glb'),body='CreatorPilot_Body',attire='alexa',over={'__tpl__':1}),
 'lilith':dict(path=os.path.expanduser('~/workspace/xxxsl-spawn-wiring/godot-proof/models/lilith_anim.glb'),body='Lilith_Body_Fem',attire='alexa',over={'DAZ':1.0,'Top_Squish_THICC':1.0}),
}
ONLY=next((a.split('=')[1] for a in sys.argv if a.startswith('--only=')),None)
S=dict(ankle=0.099,knee=0.582,hip=1.016,pelvis=1.087,chest=1.421,shoulder=1.552,neck=1.647,head=1.776,headtop=1.939,
       sh=Vector((0.170,0.0,1.552)),wr=Vector((0.697,-0.098,1.412)))
HIDE_SRC=('M_Body','M_Head','M_EYE','M_Teeth','M_Tongue','M_MouthBag','M_transB','Caruncle','M_Hair_SC_NoBraids','M_Hair','M_Pierce')
# keep each girl's own hair (Eirie approved red hair; Lilith horns/hair; Dani own)

def imp(path,prefix):
    before=set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new=[o for o in bpy.context.scene.objects if o not in before]
    for o in new:o.name=prefix+o.name
    bpy.context.view_layer.update();return new

def morphed_world(o,over):
    vs=[v.co.copy() for v in o.data.vertices]
    if o.data.shape_keys:
        basis=o.data.shape_keys.key_blocks[0]
        for kb in o.data.shape_keys.key_blocks[1:]:
            val=(1.0 if kb.name.startswith('tpl_') else 0.0) if over.get('__tpl__') else over.get(kb.name,kb.value)
            if abs(val)<1e-4:continue
            for i in range(len(vs)):vs[i]+=(kb.data[i].co-basis.data[i].co)*val
    return [o.matrix_world@v for v in vs]

def eval_verts(o):
    dg=bpy.context.evaluated_depsgraph_get();eo=o.evaluated_get(dg)
    em=eo.to_mesh();ws=[eo.matrix_world@v.co for v in em.vertices];eo.to_mesh_clear();return ws

TORSO_KEYS=('spine','chest','pelvis','hip','thigh','shin','foot','toe','J_Hips','J_Spine','J_Chest','J_Leg','J_Knee','J_Foot','J_Toe','DEF-','abdomen','waist','glute','buttock','femur','tibia')
ARM_KEYS=('shoulder','elbow','wrist','bicep','delt','upper_arm','forearm','hand','upperarm','lowerarm')
def slice_prof(body,vs,zmax=1.6):
    keep=[]
    for i,p in enumerate(vs):
        v=body.data.vertices[i]
        g=''
        if v.groups:
            g=body.vertex_groups[max(v.groups,key=lambda e:e.weight).group].name.lower()
        if any(k.lower() in g for k in TORSO_KEYS) and not any(k in g for k in ARM_KEYS):keep.append(p)
    if len(keep)<500:keep=list(vs)
    out={};z=0.0
    while z<zmax:
        pts=[p for p in keep if abs(p.z-(z+0.025))<0.035]
        if len(pts)>20:
            xs=sorted(abs(p.x) for p in pts);ys=sorted(p.y for p in pts)
            out[round(z+0.025,3)]=(xs[int(0.995*len(xs))-1],ys[int(0.005*len(ys))],ys[int(0.995*len(ys))-1])
        z+=0.05
    return out

def prof_at(prof,z):
    ks=sorted(prof)
    if z<=ks[0]:return prof[ks[0]]
    if z>=ks[-1]:return prof[ks[-1]]
    for a,b in zip(ks,ks[1:]):
        if a<=z<=b:
            t=(z-a)/(b-a);return tuple(prof[a][i]+t*(prof[b][i]-prof[a][i]) for i in range(3))

def bone_pos(arm,keys,side=None):
    cands=[]
    for n in arm.data.bones.keys():
        low=n.lower()
        if side and not (low.endswith(side) or (side+'.') in low or (side+'_') in low):continue
        if any(k in low for k in keys):cands.append(n)
    if not cands:return None,None
    cands.sort(key=len)
    return arm.matrix_world@arm.data.bones[cands[0]].head_local,cands[0]

def arm_weights(o,vi):
    wl=wr=wh=0.0
    for e in o.data.vertices[vi].groups:
        n=o.vertex_groups[e.group].name;low=n.lower()
        side='_L' if n.endswith('_L') or '_L_' in n else ('_R' if n.endswith('_R') or '_R_' in n else '')
        if side and any(k in low for k in ('shoulder','elbow','wrist','bicep','delt','shld','ebw','pinky','ring','middle','thumb','index')):
            if side=='_L':wl+=e.weight
            else:wr+=e.weight
        elif any(k in low for k in ('j_head','j_neck','j_hair','hair_','j_eye','j_jaw')):wh+=e.weight
    return wl,wr,wh

def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene;sc.render.engine='BLENDER_EEVEE'
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    sc.world=bpy.data.worlds.new('W');sc.world.use_nodes=True
    bg=sc.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(0.05,0.055,0.07,1);bg.inputs[1].default_value=0.35
    sc.eevee.taa_render_samples=8;sc.eevee.use_raytracing=False;sc.eevee.use_fast_gi=False
    cam=bpy.data.cameras.new('C');co=bpy.data.objects.new('C',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=50
    for loc,e in [((-2.2,-3,3),550),((2.2,-3,2),380),((0,2.5,3),350),((0,-3,0.4),150)]:
        ld=bpy.data.lights.new('L','AREA');ld.energy=e;ld.shape='DISK';ld.size=2.0
        lo=bpy.data.objects.new('L',ld);sc.collection.objects.link(lo);lo.location=loc
        lo.rotation_euler=(Vector((0,0,1.0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return sc,co

def shoot(sc,co,name,loc,target,res=(540,675)):
    co.location=loc;co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x,sc.render.resolution_y=res
    sc.render.filepath=os.path.join(CAP,name);bpy.ops.render.render(write_still=True);print('RENDERED',name,flush=True)

report={}
for slug,cfg in GIRLS.items():
    if ONLY and slug!=ONLY:continue
    sc,co=setup()
    girl=imp(cfg['path'],slug+'_')
    for o in girl:
        if o.animation_data:o.animation_data_clear()
        if o.type=='ARMATURE':
            for pb in o.pose.bones:
                pb.rotation_quaternion=(1,0,0,0);pb.rotation_euler=(0,0,0);pb.location=(0,0,0);pb.scale=(1,1,1)
        if o.type=='MESH' and o.data.shape_keys and cfg['over'].get('__tpl__'):
            for kb in o.data.shape_keys.key_blocks[1:]:kb.value=1.0 if kb.name.startswith('tpl_') else 0.0
    bpy.context.view_layer.update()
    body=bpy.data.objects[slug+'_'+cfg['body']];arm=body.find_armature()
    bvs=morphed_world(body,cfg['over'])
    # normalize: feet at z~min, centre x/y of pelvis slice
    zmin=min(v.z for v in bvs)
    pelvis,_=bone_pos(arm,('pelvis','hip'))
    off=Vector((pelvis.x,pelvis.y,zmin)) if pelvis else Vector((0,0,zmin))
    bvs=[v-off for v in bvs]
    # move girl objects by -off for render/export consistency
    for o in girl:
        if o.parent is None:o.location=o.location-off
    bpy.context.view_layer.update()
    h=max(v.z for v in bvs)
    knee_p,_=bone_pos(arm,('shin','calf'),'.l');knee_p=knee_p-off if knee_p else None
    chest_p,_=bone_pos(arm,('chestupper','chest-1','chest'));chest_p=chest_p-off if chest_p else None
    clav_p,_=bone_pos(arm,('clavicle','collar'),'.l');clav_p=clav_p-off if clav_p else None
    sh_p,sh_n=bone_pos(arm,('upperarm','upper_arm','shldr','shoulder'),'.l') or bone_pos(arm,('lshldr','upperarm.l'));sh_p=sh_p-off if sh_p else None
    wr_p,wr_n=bone_pos(arm,('wrist','hand'),'.l') or bone_pos(arm,('lhand','hand.l'));wr_p=wr_p-off if wr_p else None
    pelvis_z=(pelvis.z-off.z) if pelvis else h*0.55
    D=dict(ankle=0.05*h,knee=knee_p.z if knee_p else 0.30*h,hip=pelvis_z-0.10,pelvis=pelvis_z,
           chest=(clav_p.z-0.093) if clav_p else 0.75*h,shoulder=clav_p.z if clav_p else 0.82*h)
    D['neck']=D['shoulder']+0.09;D['head']=D['shoulder']+0.18;D['headtop']=h
    D['sh']=Vector((abs(sh_p.x),sh_p.y,sh_p.z)) if sh_p else Vector((0.17,0,D['shoulder']))
    D['wr']=Vector((abs(wr_p.x),wr_p.y,wr_p.z)) if wr_p else Vector((0.5,0,D['shoulder']-0.35))
    if slug=='lilith':
        D.update(dict(ankle=0.09,knee=0.586,hip=1.00,pelvis=1.10,chest=1.44,shoulder=1.534,neck=1.62,head=1.71,headtop=1.90))
        D['sh']=Vector((0.16,0.02,1.50));D['wr']=Vector((0.52,-0.02,1.16))
    print('TARGET',slug,'h',round(h,3),'D',{k:(round(v,3) if isinstance(v,float) else [round(x,3) for x in v]) for k,v in D.items()},'shbone',sh_n,'wrbone',wr_n,flush=True)
    zw=[(0.0,0.005)]+[(S[k],D[k]) for k in ('ankle','knee','hip','pelvis','chest','shoulder','neck','head','headtop')]
    def zwarp(z,zw=zw):
        if z<=zw[0][0]:
            (x0,y0),(x1,y1)=zw[0],zw[1];return y0+(z-x0)*(y1-y0)/(x1-x0)
        for (x0,y0),(x1,y1) in zip(zw,zw[1:]):
            if z<=x1:return y0+(z-x0)*(y1-y0)/(x1-x0)
        (x0,y0),(x1,y1)=zw[-2],zw[-1];return y1+(z-x1)*(y1-y0)/(x1-x0)
    tgt_prof=slice_prof(body,bvs,1.7)
    # source
    attire=cfg['attire']
    ref=imp(os.path.join(SRC,'alexa_attire.glb'),'ref_') if attire=='bianca' else None
    objs=imp(os.path.join(SRC,f'{attire}_attire.glb'),attire+'_')
    src_body=bpy.data.objects['ref_M_Body'] if attire=='bianca' else bpy.data.objects[attire+'_M_Body']
    src_prof=slice_prof(src_body,eval_verts(src_body),1.6)
    if ref:
        for o in ref:bpy.data.objects.remove(o,do_unlink=True)
    arms={}
    for side,sgn in (('L',1),('R',-1)):
        s_sh=Vector((sgn*S['sh'].x,S['sh'].y,S['sh'].z));s_wr=Vector((sgn*S['wr'].x,S['wr'].y,S['wr'].z))
        d_sh=Vector((sgn*D['sh'].x,D['sh'].y,D['sh'].z));d_wr=Vector((sgn*D['wr'].x,D['wr'].y,D['wr'].z))
        u,v=(s_wr-s_sh),(d_wr-d_sh)
        arms[side]=(s_sh,d_sh,u.normalized(),v.normalized(),v.length/u.length,u.normalized().rotation_difference(v.normalized()))
    fitted=[]
    for o in objs:
        if o.type!='MESH' or 'Icosphere' in o.name:o.hide_render=True;continue
        if any(k in o.name for k in HIDE_SRC):o.hide_render=True;print('HIDE src',o.name);continue
        ws=eval_verts(o);new=[]
        for i,p in enumerate(ws):
            z2=zwarp(p.z)
            shw,sfront,sback=prof_at(src_prof,min(p.z,1.42))
            dhw,dfront,dback=prof_at(tgt_prof,min(z2,1.55))
            sx=max(0.6,min(2.1,dhw/max(shw,1e-4)))
            sy=max(0.6,min(1.9,max(dback-dfront,1e-4)/max(sback-sfront,1e-4)))
            # clearance: push garment out 6mm from body profile (2K authored offset)
            base=Vector((p.x*sx,(dfront+dback)/2+(p.y-(sfront+sback)/2)*sy,z2))
            wl,wr,wh=arm_weights(o,i);out=base
            for w,side in ((wl,'L'),(wr,'R')):
                if w>0.001:
                    s_sh,d_sh,u,v,lscale,quat=arms[side]
                    rel=p-s_sh;a=rel.dot(u);perp=rel-u*a
                    arm_p=d_sh+quat@(u*(a*lscale)+perp*1.08);arm_p.z-=0.014*min(1.0,max(0.0,a/0.18));arm_p.y-=0.055*min(1.0,max(0.0,a/0.18))
                    out=out.lerp(arm_p,min(1.0,w))
            if wh>0.001:
                out=out.lerp(Vector((p.x*0.82,(p.y+0.04)*0.85,z2)),min(1.0,wh))
            new.append(out)
        if 'Brassiere' in o.name:
            for p in new:
                if p.y<0:p.y*=1.30
                p.z-=0.03
        if 'Tights' in o.name or 'Bottoms' in o.name:
            for p in new:
                if p.y<0 and p.z>0.70:p.y*=1.38
                p.z+=0.03
        for v,co_ in zip(o.data.vertices,new):v.co=co_
        for m in list(o.modifiers):o.modifiers.remove(m)
        o.parent=None;o.matrix_world.identity();o.data.update();fitted.append(o)
        print('FIT',o.name,'verts',len(new),flush=True)
    # body-hide: own gown/corset/loincloth/top/sleeves off (Lilith), own hair kept
    for o in girl:
        n=o.name.lower()
        if o.type=='MESH' and any(k in n for k in ('gown','corset','loincloth','veil_shoulders','shoulderpads')):
            o.hide_render=True;print('HIDE own',o.name)
    # weight transfer from target body (2K same-skeleton weights equivalent)
    kd=KDTree(len(bvs))
    for i,p in enumerate(bvs):kd.insert(p,i)
    kd.balance();src_groups=[g.name for g in body.vertex_groups]
    for o in fitted:
        for g in list(o.vertex_groups):o.vertex_groups.remove(g)
        vg={}
        for vi,v in enumerate(o.data.vertices):
            _,idx,_=kd.find(v.co)
            entries=sorted(body.data.vertices[idx].groups,key=lambda e:-e.weight)[:4]
            tot=sum(e.weight for e in entries) or 1.0
            for e in entries:
                name=src_groups[e.group]
                if name not in vg:vg[name]=o.vertex_groups.new(name=name)
                vg[name].add([vi],e.weight/tot,'REPLACE')
        mod=o.modifiers.new('Armature','ARMATURE');mod.object=arm;o.parent=None;o.matrix_world.identity()
    bpy.context.view_layer.update()
    # export fitted attire + armature
    bpy.ops.object.select_all(action='DESELECT');arm.select_set(True)
    for o in fitted:o.select_set(True)
    path=os.path.join(ROOT,'godot-proof','models',f'{slug}_2k_{attire}_fitted.glb')
    os.makedirs(os.path.dirname(path),exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_apply=False,export_animations=False)
    print('EXPORTED',path,os.path.getsize(path),flush=True)
    report[slug]=dict(attire=attire,height=round(h,3),pieces=[o.name for o in fitted],bytes=os.path.getsize(path))
    for im in bpy.data.images:
        w,hh=im.size
        if max(w,hh)>1024:
            f=1024/max(w,hh);im.scale(int(w*f),int(hh*f))
    shoot(sc,co,f'{slug}-2k-front.png',(0,-4.2,1.05),(0,0,0.92))
    shoot(sc,co,f'{slug}-2k-34.png',(-2.6,-3.0,1.35),(0,0,0.95))
json.dump(report,open(os.path.join(ROOT,'fit_report.json'),'w'),indent=1)
print('DONE',json.dumps(report))
