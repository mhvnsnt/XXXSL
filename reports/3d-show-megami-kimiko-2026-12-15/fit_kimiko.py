"""Stop hand-tool fitting: ONLY actual extracted WWE 2K26 parts (33-part set),
fitted the 2K way: separate slot meshes, weights transferred onto the girl's
own skeleton (same-skeleton equivalent), authored tight clearance (4mm snap
to morphed body surface, NOT loose profile scaling), body-hide faces under
tight slots exported as body_hide mesh + mask. No hand-made pieces.
Dani<-Thea Hail set, Eirie<-Chelsea Green set, Lilith<-Thea Hail set.
Own hair kept per girl (hair rule)."""
import bpy, os, math, json, sys, hashlib
from mathutils import Vector
from mathutils.kdtree import KDTree
from mathutils.bvhtree import BVHTree

ROOT=os.path.expanduser('~/workspace/3d-show-casting/landing/fit')
PARTS=os.path.expanduser('~/workspace/xxxsl-2k-cas-decode/parts')
CAP=os.path.join(ROOT,'captures'); os.makedirs(CAP,exist_ok=True)
SETS={
 'thea':[('thea-hail-2k26-brassiere.glb','brassiere',0.004),('thea-hail-2k26-tights.glb','tights',0.004),
         ('thea-hail-2k26-l_wrist.glb','l_wrist',0.005),('thea-hail-2k26-r_wrist.glb','r_wrist',0.005),
         ('thea-hail-2k26-shoes.glb','shoes',None)],
 'chelsea':[('chelsea-green-2k26-brassiere_skinned.glb','brassiere',0.004),('chelsea-green-2k26-tights_skinned.glb','tights',0.004),
         ('chelsea-green-2k26-l_kneepad_skinned.glb','l_kneepad',0.006),('chelsea-green-2k26-r_kneepad_skinned.glb','r_kneepad',0.006),
         ('chelsea-green-2k26-r_elbowpad_skinned.glb','r_elbowpad',0.006),('chelsea-green-2k26-l_a_acce_skinned.glb','l_a_acce',0.005),
         ('chelsea-green-2k26-shoes_skinned.glb','shoes',None)],
}
GIRLS={
 'dani': dict(path=os.path.expanduser('~/workspace/xxxsl-spawn-wiring/godot-proof/models/dani_anim.glb'),body='dani_vega_body',set='thea',over={}),
 'eirie':dict(path=os.path.expanduser('~/workspace/xxxsl-spawn-wiring/godot-proof/models/eirie_live_baked.glb'),body='CreatorPilot_Body',set='thea',over={'tpl_body_eirie':1.0,'tpl_face_nanami':1.0}),
 'kimiko':dict(path=os.path.expanduser('~/workspace/3d-show-casting/landing/decoded/kimiko-godot-png.glb'),body='Kiriko Mesh',set='thea',over={}),
 'lilith':dict(path=os.path.expanduser('~/workspace/xxxsl-spawn-wiring/godot-proof/models/lilith_anim.glb'),body='Lilith_Body_Fem',set='thea',over={'DAZ':1.0,'Top_Squish_THICC':1.0}),
}
ONLY=next((a.split('=')[1] for a in sys.argv if a.startswith('--only=')),None)
# source 2K26 body landmarks measured from part bboxes (waist=tights top 1.16-1.20,
# brassiere 1.32-1.71 straps to neck, cap top 2.0, kneepad z .47-.70)
S=dict(ankle=0.14,knee=0.58,hip=0.98,pelvis=1.10,chest=1.42,shoulder=1.55,neck=1.64,head=1.76,headtop=1.95)
S_SH=Vector((0.17,0.0,1.55)); S_WR=Vector((0.25,-0.08,1.08))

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
            val=over.get(kb.name,0.0) if over else kb.value
            if abs(val)<1e-4:continue
            for i in range(len(vs)):vs[i]+=(kb.data[i].co-basis.data[i].co)*val
    return [o.matrix_world@v for v in vs]

def eval_verts(o):
    dg=bpy.context.evaluated_depsgraph_get();eo=o.evaluated_get(dg)
    em=eo.to_mesh();ws=[eo.matrix_world@v.co for v in em.vertices];eo.to_mesh_clear();return ws

TORSO_KEYS=('spine','chest','pelvis','hip','thigh','shin','foot','toe','j_hips','j_spine','j_chest','j_leg','j_knee','j_foot','j_toe','def-','abdomen','waist','glute','buttock','femur','tibia','breast','pectoral')
ARM_KEYS=('shoulder','elbow','wrist','bicep','delt','upper_arm','forearm','hand','upperarm','lowerarm','clavicle')
def slice_prof(pts,zmax=1.65):
    out={};z=0.0
    while z<zmax:
        sel=[p for p in pts if abs(p.z-(z+0.025))<0.035]
        if len(sel)>20:
            xs=sorted(abs(p.x) for p in sel);ys=sorted(p.y for p in sel)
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
        if o.type=='MESH' and o.data.shape_keys and cfg['over']:
            for kb in o.data.shape_keys.key_blocks[1:]:kb.value=cfg['over'].get(kb.name,0.0)
    bpy.context.view_layer.update()
    body=bpy.data.objects[slug+'_'+cfg['body']];arm=body.find_armature()
    bvs=morphed_world(body,cfg['over'])
    zmin=min(v.z for v in bvs)
    pelvis,_=bone_pos(arm,('pelvis','hip'))
    off=Vector((pelvis.x,pelvis.y,zmin)) if pelvis else Vector((0,0,zmin))
    bvs=[v-off for v in bvs]
    for o in girl:
        if o.parent is None:o.location=o.location-off
    bpy.context.view_layer.update()
    h=max(v.z for v in bvs)
    knee_p,_=bone_pos(arm,('shin','calf'),'.l');knee_p=knee_p-off if knee_p else None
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
    print('TARGET',slug,'h',round(h,3),'bodyverts',len(bvs),'D',{k:(round(v,3) if isinstance(v,float) else [round(x,3) for x in v]) for k,v in D.items()},flush=True)
    zw=[(0.0,0.005)]+[(S[k],D[k]) for k in ('ankle','knee','hip','pelvis','chest','shoulder','neck','head','headtop')]
    def zwarp(z,zw=zw):
        if z<=zw[0][0]:
            (x0,y0),(x1,y1)=zw[0],zw[1];return y0+(z-x0)*(y1-y0)/(x1-x0)
        for (x0,y0),(x1,y1) in zip(zw,zw[1:]):
            if z<=x1:return y0+(z-x0)*(y1-y0)/(x1-x0)
        (x0,y0),(x1,y1)=zw[-2],zw[-1];return y1+(z-x1)*(y1-y0)/(x1-x0)
    # target profile: torso/leg verts only (exclude arms by dominant group)
    keep=[]
    for i,p in enumerate(bvs):
        v=body.data.vertices[i];g=''
        if v.groups:g=body.vertex_groups[max(v.groups,key=lambda e:e.weight).group].name.lower()
        if any(k in g for k in TORSO_KEYS) and not any(k in g for k in ARM_KEYS):keep.append(p)
    if len(keep)<500:keep=list(bvs)
    tgt_prof=slice_prof(keep,1.7)
    # import actual 2K26 parts
    part_objs=[]
    for fname,slot,offset in SETS[cfg['set']]:
        objs=imp(os.path.join(PARTS,fname),slug+'26_')
        for o in objs:
            if o.type=='MESH':
                o['slot']=slot;o['snap_offset']=offset if offset is not None else -1.0
                part_objs.append(o)
            else:o.hide_render=True
    # source profile from tight parts envelope (they hug source body)
    src_pts=[]
    for o in part_objs:
        if o['slot'] in ('tights','brassiere'):src_pts+=eval_verts(o)
    # recenter source x (parts authored ~-0.03 off centre)
    xs=sorted(p.x for p in src_pts if abs(p.x)<0.3)
    xoff=-(xs[len(xs)//20]+xs[19*len(xs)//20])/2.0
    print('SRC xoff',round(xoff,4),'src_pts',len(src_pts),flush=True)
    src_prof=slice_prof([Vector((p.x+xoff,p.y,p.z)) for p in src_pts],1.65)
    arms={}
    for side,sgn in (('L',1),('R',-1)):
        s_sh=Vector((sgn*S_SH.x,S_SH.y,S_SH.z));s_wr=Vector((sgn*S_WR.x,S_WR.y,S_WR.z))
        d_sh=Vector((sgn*D['sh'].x,D['sh'].y,D['sh'].z));d_wr=Vector((sgn*D['wr'].x,D['wr'].y,D['wr'].z))
        u,v=(s_wr-s_sh),(d_wr-d_sh)
        arms[side]=(s_sh,d_sh,u.normalized(),v.normalized(),v.length/u.length,u.normalized().rotation_difference(v.normalized()))
    # body BVH for tight snap + clearance + body-hide
    polys=[tuple(p.vertices) for p in body.data.polygons]
    bvh=BVHTree.FromPolygons([tuple(p) for p in bvs],polys,all_triangles=False)
    fitted=[];slot_stats={}
    for o in part_objs:
        slot=o['slot'];offset=o['snap_offset']
        ws=[Vector((p.x+xoff,p.y,p.z)) for p in eval_verts(o)]
        centroid=sum(ws,Vector((0,0,0)))/max(len(ws),1)
        print('SRCBBOX',slug,slot,[round(min(p[i] for p in ws),3) for i in range(3)],[round(max(p[i] for p in ws),3) for i in range(3)],'centroid',[round(c,3) for c in centroid],flush=True)
        new=[]
        shoe_heel={}
        if slot=='shoes':
            # v2 boot: v1 profile warp covered shin fine; ONLY foot depth was
            # ski-stretched. Keep warp for x/z/shin, blend foot y to authored
            # length (leg-ratio scale) anchored at girl heel. See post-loop.
            s_len=max(0.75,min(1.15,D['knee']/S['knee']))
            for sgn in (1,-1):
                ga=[q for q in bvs if (q.x>=0)==(sgn>0) and q.z<0.16]
                heel_girl=max(q.y for q in ga) if ga else 0.09
                toe_girl=min(q.y for q in ga) if ga else -0.16
                s_len_side=max(0.75,min(1.25,max(s_len,(heel_girl-toe_girl+0.025)/0.307)))
                heel_src=max(q.y for q in ws if (q.x>=0)==(sgn>0) and q.z<0.15)
                shoe_heel[sgn]=(heel_girl,heel_src,s_len_side)
                print('SHOE26SIDE',slug,sgn,'heel',round(heel_girl,3),'toe',round(toe_girl,3),'s_len_side',round(s_len_side,3),flush=True)
        for p in ws:

            z2=zwarp(p.z)
            shw,sfront,sback=prof_at(src_prof,min(max(p.z,0.05),1.42))
            dhw,dfront,dback=prof_at(tgt_prof,min(max(z2,0.05),1.55))
            sx=max(0.55,min(2.2,dhw/max(shw,1e-4)))
            sy=max(0.55,min(2.0,max(dback-dfront,1e-4)/max(sback-sfront,1e-4)))
            base=Vector((p.x*sx,(dfront+dback)/2+(p.y-(sfront+sback)/2)*sy,z2))
            if slot in ('l_wrist','r_wrist','r_elbowpad','l_a_acce'):
                side='L' if slot.startswith('l_') else 'R';sgn=1 if side=='L' else -1
                s_sh,d_sh,u,v,lscale,quat=arms[side]
                d_wr=Vector((sgn*D['wr'].x,D['wr'].y,D['wr'].z))
                # extracted arm parts are in T-pose (arm horizontal); anchor by
                # measured centroid, rotate T-pose arm axis to target arm axis
                if 'wrist' in slot: dst_c=d_wr
                elif 'elbow' in slot: dst_c=d_sh+(d_wr-d_sh)*0.52
                else: dst_c=d_sh+(d_wr-d_sh)*0.35
                q_arm=Vector((sgn,0,0)).rotation_difference(v)
                base=dst_c+q_arm@((p-centroid)*0.95)
            new.append(base)
        if slot=='shoes':
            fixed=[]
            for p,q in zip(ws,new):
                sgn=1 if p.x>=0 else -1
                heel_girl,heel_src,s_len_side=shoe_heel[sgn]
                foot_y=(heel_girl+0.008)+(p.y-heel_src)*s_len_side
                t=max(0.0,min(1.0,(p.z-0.12)/0.16))
                fixed.append(Vector((q.x, foot_y*(1-t)+q.y*t, q.z)))
            new=fixed
            print('SHOE26',slug,'depth_cm',round((max(p.y for p in new)-min(p.y for p in new))*100,1),'width_cm',round((max(p.x for p in new)-min(p.x for p in new))*100,1),flush=True)
            # boot shin must sit OUTSIDE tights (+4mm): push inside verts to
            # same-leg surface+12mm, capped+smoothed (no cross-leg bridging)
            adj=[[] for _ in new]
            for e in o.data.edges:
                a,b=e.vertices;adj[a].append(b);adj[b].append(a)
            for sgn in (1,-1):
                faces=[tuple(poly.vertices) for poly in body.data.polygons
                       if (sum(bvs[vi].x for vi in poly.vertices)/len(poly.vertices)>=0)==(sgn>0)
                       and sum(bvs[vi].z for vi in poly.vertices)/len(poly.vertices)<0.90]
                sbvh=BVHTree.FromPolygons([tuple(p) for p in bvs],faces,all_triangles=False)
                for _round in range(2):
                    disp=[Vector((0,0,0)) for _ in new]
                    for i,p in enumerate(new):
                        if (p.x>=0)!=(sgn>0) or p.z<=0.14:continue
                        loc,norm,idx,dist=sbvh.find_nearest(p)
                        if loc is None or dist>0.10:continue
                        if (p-Vector(loc)).dot(Vector(norm))<0.012:
                            d=Vector(loc)+Vector(norm)*0.012-p
                            if d.length>0.06:d=d.normalized()*0.06
                            disp[i]=d
                    for _ in range(3):
                        disp=[d*0.5+(sum((disp[j] for j in adj[i]),Vector((0,0,0)))/max(len(adj[i]),1))*0.5 if adj[i] else d for i,d in enumerate(disp)]
                    new=[p+d for p,d in zip(new,disp)]
            print('SHOEPUSH26',slug,'depth_cm',round((max(p.y for p in new)-min(p.y for p in new))*100,1),flush=True)
        if offset>=0:
            # tight snap displacement, smoothed over adjacency (authored detail kept)
            disp=[]
            for p in new:
                loc,norm,idx,dist=bvh.find_nearest(p)
                if loc is None or dist>0.07:disp.append(Vector((0,0,0)));continue
                tgt=Vector(loc)+Vector(norm)*offset
                w=1.0 if dist<0.035 else max(0.0,1.0-(dist-0.035)/0.035)
                disp.append((tgt-p)*w)
            adj=[[] for _ in new]
            for e in o.data.edges:
                a,b=e.vertices;adj[a].append(b);adj[b].append(a)
            for _ in range(3):
                disp=[d*0.5+ (sum((disp[j] for j in adj[i]),Vector((0,0,0)))/max(len(adj[i]),1))*0.5 if adj[i] else d for i,d in enumerate(disp)]
            new=[p+d for p,d in zip(new,disp)]
            # v2 hard projection: any vert still inside body (signed dist <
            # offset) is pushed to surface+offset; repeat with light smooth.
            # v1 smoothing alone left Eirie 568/4303 tights verts inside.
            for _round in range(3):
                moved=0
                for i,p in enumerate(new):
                    loc,norm,idx,dist=bvh.find_nearest(p)
                    if loc is None or dist>0.07: continue
                    signed=(p-Vector(loc)).dot(Vector(norm))
                    if signed<offset:
                        new[i]=Vector(loc)+Vector(norm)*offset; moved+=1
                print('SNAP26',slug,slot,'round',_round,'projected',moved,flush=True)
                if moved==0: break
                if _round<2:
                    new=[p*0.7+(sum((new[j] for j in adj[i]),Vector((0,0,0)))/max(len(adj[i]),1))*0.3 if adj[i] else p for i,p in enumerate(new)]
        for v,co_ in zip(o.data.vertices,new):v.co=co_
        for m in list(o.modifiers):o.modifiers.remove(m)
        o.parent=None;o.matrix_world.identity();o.data.update();fitted.append(o)
        # clearance measure vs body surface
        clears=[]
        for p in new:
            loc,norm,idx,dist=bvh.find_nearest(p)
            if loc is not None:clears.append((p-Vector(loc)).dot(Vector(norm)))
        clears.sort()
        if clears:
            slot_stats[slot]=dict(verts=len(new),inside=sum(1 for c in clears if c<-0.001),
                min_mm=round(clears[0]*1000,1),median_mm=round(clears[len(clears)//2]*1000,1),
                p90_mm=round(clears[int(0.9*len(clears))]*1000,1))
        print('FIT26',slug,slot,slot_stats.get(slot),flush=True)
    # body-hide: faces fully under tight slots (2K body-hide equivalent)
    # v2: hide ONLY under opaque parts. Fishnet is transparent; v1 hiding
    # skin under fishnet legs punched holes (Eirie). Brief region = tights
    # verts above pelvis-0.12; fishnet below keeps skin.
    tight_pts=[]
    for o in fitted:
        if o['slot'] in ('brassiere','shoes'):tight_pts+=[v.co.copy() for v in o.data.vertices]
        elif o['slot']=='tights':tight_pts+=[v.co.copy() for v in o.data.vertices if v.co.z>D['pelvis']-0.12]
    kd_t=KDTree(len(tight_pts))
    for i,p in enumerate(tight_pts):kd_t.insert(p,i)
    kd_t.balance()
    hide_faces=[]
    for pi,poly in enumerate(body.data.polygons):
        cz=sum(bvs[vi].z for vi in poly.vertices)/len(poly.vertices)
        if cz<0.13:  # feet inside boots (2K body-hide)
            hide_faces.append(pi);continue
        ok=True
        for vi in poly.vertices:
            _,_,dist=kd_t.find(bvs[vi])
            if dist>0.0055:ok=False;break
        if ok:hide_faces.append(pi)
    print('BODYHIDE',slug,'faces',len(hide_faces),'of',len(body.data.polygons),flush=True)
    # body_hide copy with faces deleted (shape keys preserved by bmesh delete)
    import bmesh
    bh=body.copy();bh.data=body.data.copy();bh.name=slug+'_'+cfg['body']+'_hide'
    sc.collection.objects.link(bh)
    bm=bmesh.new();bm.from_mesh(bh.data);bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=[bm.faces[i] for i in hide_faces],context='FACES_ONLY')
    bm.to_mesh(bh.data);bm.free()
    # hide own clothes/gown; original body hidden in proof (body_hide shown)
    for o in girl:
        n=o.name.lower()
        if o.type=='MESH' and any(k in n for k in ('gown','corset','loincloth','veil_shoulders','shoulderpads','sleeves')) or o is body:
            o.hide_render=True;print('HIDE own',o.name)
    # weight transfer from target body (2K same-skeleton weights equivalent)
    kd=KDTree(len(bvs))
    for i,p in enumerate(bvs):kd.insert(p,i)
    kd.balance();src_groups=[g.name for g in body.vertex_groups]
    def side_of(name):
        n=name.lower()
        if n.endswith('.l') or '_l_' in n or n.endswith('_l') or 'left' in n or (len(name)>1 and name[0]=='l' and name[1].isupper()):return 1
        if n.endswith('.r') or '_r_' in n or n.endswith('_r') or 'right' in n or (len(name)>1 and name[0]=='r' and name[1].isupper()):return -1
        return 0
    SLOT_KEYS={
     'tights':('pelvis','hip','thigh','shin','foot','toe','glute','buttock','femur','tibia','knee','leg','tarsal','ankle','calf','genital','anus'),
     'shoes':('shin','foot','toe','tarsal','ankle','calf','knee','leg','metatars'),
     'brassiere':('chest','spine','breast','pectoral','clavicle','collar','neck','abdomen','waist','shoulder','delt'),
     'l_wrist':('forearm','wrist','hand','elbow','lowerarm','upperarm','upper_arm','bicep'),
     'r_wrist':('forearm','wrist','hand','elbow','lowerarm','upperarm','upper_arm','bicep'),
    }
    for o in fitted:
        slot=o['slot']; keys=SLOT_KEYS.get(slot,())
        # initial nearest-vert weights, region+side filtered
        W=[]
        for vi,v in enumerate(o.data.vertices):
            _,idx,_=kd.find(v.co)
            ent={}
            for e in body.data.vertices[idx].groups:
                name=src_groups[e.group]
                if keys and not any(k in name.lower() for k in keys):continue
                sd=side_of(name)
                if abs(v.co.x)>0.02 and sd!=0 and sd!=(1 if v.co.x>0 else -1):continue
                ent[name]=ent.get(name,0)+e.weight
            if slot=='shoes':
                vz=v.co.z
                if vz<0.10: ent={k:val for k,val in ent.items() if any(t in k.lower() for t in ('foot','toe','tarsal','ankle','metatars'))}
                elif vz>0.32: ent={k:val for k,val in ent.items() if any(t in k.lower() for t in ('shin','knee','calf','leg','tibia'))}
            if not ent:
                e=max(body.data.vertices[idx].groups,key=lambda e:e.weight)
                ent={src_groups[e.group]:1.0}
            tot=sum(ent.values()) or 1.0
            W.append({k:val/tot for k,val in ent.items()})
        # adjacency smoothing (authored-gradient equivalent): kills hip-crease
        # pelvis/thigh weight cliffs that tore fishnet in idle/walk pose
        adj=[[] for _ in W]
        for e in o.data.edges:
            a,b=e.vertices;adj[a].append(b);adj[b].append(a)
        for _ in range(2 if slot=='shoes' else 6):
            NW=[]
            for i,w in enumerate(W):
                acc=dict(w)
                if adj[i]:
                    for nb in adj[i]:
                        for k,val in W[nb].items():acc[k]=acc.get(k,0)+val*0.55/len(adj[i])
                    for k in list(acc):acc[k]*= (1.0/1.55) if k in w else 1.0
                # re-apply side filter after smoothing
                vx=o.data.vertices[i].co.x
                if abs(vx)>0.02:
                    acc={k:val for k,val in acc.items() if side_of(k) in (0,1 if vx>0 else -1)}
                tot=sum(acc.values()) or 1.0
                NW.append({k:val/tot for k,val in acc.items() if val/tot>0.005})
            W=NW
        for g in list(o.vertex_groups):o.vertex_groups.remove(g)
        vg={}
        for vi,w in enumerate(W):
            top=sorted(w.items(),key=lambda kv:-kv[1])[:4]
            tot=sum(val for _,val in top) or 1.0
            for name,val in top:
                if name not in vg:vg[name]=o.vertex_groups.new(name=name)
                vg[name].add([vi],val/tot,'REPLACE')
        mod=o.modifiers.new('Armature','ARMATURE');mod.object=arm;o.parent=None;o.matrix_world.identity()
        print('WEIGHTS26',slug,slot,'groups',len(vg),flush=True)
    bpy.context.view_layer.update()
    for im in bpy.data.images:
        w,hh=im.size
        if max(w,hh)>1024:
            f=1024/max(w,hh);im.scale(int(w*f),int(hh*f))
    bpy.ops.object.select_all(action='DESELECT');arm.select_set(True)
    for o in fitted:o.select_set(True)
    path=os.path.join(ROOT,'godot-proof','models',f'{slug}_2k26_{cfg["set"]}_fitted.glb')
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_apply=False,export_animations=False)
    print('EXPORTED',path,os.path.getsize(path),flush=True)
    bpy.ops.object.select_all(action='DESELECT');arm.select_set(True);bh.select_set(True)
    bh_path=os.path.join(ROOT,'godot-proof','models',f'{slug}_body_hide.glb')
    bpy.ops.export_scene.gltf(filepath=bh_path,export_format='GLB',use_selection=True,export_apply=False,export_animations=False)
    print('EXPORTED',bh_path,os.path.getsize(bh_path),flush=True)
    report[slug]=dict(set=cfg['set'],height=round(h,3),slots=slot_stats,
        bodyhide_faces=len(hide_faces),body_faces=len(body.data.polygons),
        fitted_bytes=os.path.getsize(path),bodyhide_bytes=os.path.getsize(bh_path),
        fitted_sha256=hashlib.sha256(open(path,'rb').read()).hexdigest())
    shoot(sc,co,f'{slug}-26-blender-front.png',(0,-4.2,1.05),(0,0,0.92))
json.dump(report,open(os.path.join(ROOT,'fit26_v2_report.json'),'w'),indent=1)
print('DONE26',json.dumps(report))
