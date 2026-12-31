"""Ten Doors. test set: the hall"""
import sys,os,time,math,random
import film107; from film107 import *; import q,bpy,kit
from props32 import man
OUT=os.environ.get('OUT','/tmp/t301.png'); W=int(os.environ.get('W','540')); SP=int(os.environ.get('SP','12'))
reset(False); S_=bpy.context.scene
def pmat(n,sc=.25,bump=.35,metal=0,tint=None,rnd=0,coat=0,stretch=(1,1,1)):
    """PBR: colour, roughness and height maps, projected from three sides so nothing needs unwrapping"""
    m=bpy.data.materials.new('pbr_'+n); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links.new; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); ge=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=[sc*k for k in stretch]
    if rnd:   # every copy looks at another part of the map
        oi=N.new('ShaderNodeObjectInfo'); wn=N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='1D'; L(oi.outputs['Random'],wn.inputs['W']); ad=N.new('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; L(wn.outputs['Color'],ad.inputs[0]); ad.inputs[1].default_value=(7,7,7); L(tc.outputs['Object'],ad.inputs[2]); L(ad.outputs[0],mp.inputs[0])
    else: L(ge.outputs['Position'],mp.inputs[0])
    def im(k,cs):
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/pbr/{n}_{k}.png',check_existing=True); t.image.colorspace_settings.name=cs; t.projection='BOX'; t.projection_blend=.25; L(mp.outputs[0],t.inputs[0]); return t.outputs[0]
    c=im('c','sRGB')
    if tint or rnd:
        hs=N.new('ShaderNodeHueSaturation'); L(c,hs.inputs['Color']); c=hs.outputs[0]; hs.inputs['Value'].default_value=tint or 1
        if rnd: mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=(tint or 1)*(1-rnd); mr.inputs[4].default_value=(tint or 1)*(1+rnd); L(oi.outputs['Random'],mr.inputs[0]); L(mr.outputs[0],hs.inputs['Value'])
    L(c,b.inputs['Base Color']); L(im('r','Non-Color'),b.inputs['Roughness']); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.08; L(im('h','Non-Color'),bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08; return m
def scatter(name,proto,pts,rots=None,scales=None):
    """procedural instancing: one mesh, copied by geometry nodes on to every point"""
    me_=bpy.data.meshes.new(name); me_.from_pydata(pts,[],[]); o=bpy.data.objects.new(name,me_); S_.collection.objects.link(o)
    a=me_.attributes.new('rot','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',[v for r in(rots or [(0,0,0)]*len(pts)) for v in r]); a=me_.attributes.new('scl','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',[v for r in(scales or [(1,1,1)]*len(pts)) for v in r])
    g=bpy.data.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=g.nodes; L=g.links.new
    i=N.new('NodeGroupInput'); u=N.new('NodeGroupOutput'); ip=N.new('GeometryNodeInstanceOnPoints'); oi=N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value=proto; oi.inputs['As Instance'].default_value=True
    def at(n): t=N.new('GeometryNodeInputNamedAttribute'); t.data_type='FLOAT_VECTOR'; t.inputs['Name'].default_value=n; return t.outputs[0]
    e=N.new('FunctionNodeEulerToRotation'); L(at('rot'),e.inputs[0]); L(i.outputs[0],ip.inputs['Points']); L(oi.outputs['Geometry'],ip.inputs['Instance']); L(e.outputs[0],ip.inputs['Rotation']); L(at('scl'),ip.inputs['Scale']); L(ip.outputs[0],u.inputs[0]); o.modifiers.new('i','NODES').node_group=g; proto.hide_render=True; return o
R=random.Random(4); HW=5.4; LEN=46; H=13.5; DW=3.3; DH=7.6; DY=[5.5,12.5,19.5,26.5,33.5]
Mt=pmat('tile',.55,.25,rnd=.20,coat=.5); Mp=pmat('plaster',.10,.7,tint=.62); Ms=pmat('stone',.22,.30,rnd=.16,tint=.42,coat=.35); Md=pmat('door',.24,.6,stretch=(1,1,1),tint=1.05); Mb=pmat('brass',.8,.3,metal=1); Mdk=mat('#14130f',.8)
def near(y,z): return any(abs(y-d)<DW/2+.42 for d in DY) and z<DH+.42
# glazed wall tiles, a rail, then bare plaster
t=box('pt_',(.12,.96,.46),Mt,None,(0,0,-50),bev=.035,seg=2); P=[];Q=[]
for q_ in(-1,1):
    for r in range(13):
        for k in range(int(LEN)+8):
            y=-7+k*1.0+(r%2)*.5; z=.62+r*.5
            if not near(y,z): P.append((q_*(HW+R.uniform(-.012,.012)),y,z)); Q.append((R.uniform(-.012,.012),R.uniform(-.015,.015),0))
scatter('tiles',t,P,Q); nt_=len(P)
f=box('pf_',(1.72,1.72,.2),Ms,None,(0,0,-50),bev=.05,seg=2); P=[(-6.2+i*1.77,-7+j*1.77,-.1+R.uniform(-.008,.008)) for i in range(8) for j in range(32)]; scatter('floor',f,P,[(R.uniform(-.004,.004),R.uniform(-.004,.004),R.choice([0,1,2,3])*math.pi/2) for _ in P]); nt_+=len(P)
box('gr1',(14,56,.1),Mdk,None,(0,19,-.16),bev=0)
for q_ in(-1,1): # the wall behind, cut round the doors
    x=q_*(HW+.35); ys=[-9]+[v for d in DY for v in(d-DW/2,d+DW/2)]+[LEN]
    for a,b_ in zip(ys[::2],ys[1::2]): box('wl1',(.5,b_-a,H),Mp,None,(x,(a+b_)/2,H/2),bev=0)
    for d in DY: box('wl1',(.5,DW,H-DH),Mp,None,(x,d,DH+(H-DH)/2),bev=0)
    box('rail',(.34,56,.22),Mdk,None,(q_*(HW-.02),19,7.05+.95),bev=.05); box('skir',(.3,56,.38),Mdk,None,(q_*(HW-.03),19,.19),bev=.05)
box('wl1',(13,.5,H),Mp,None,(0,LEN-4,H/2),bev=0); box('wl1',(13,56,.4),Mp,None,(0,19,H+.1),bev=0)
c=box('pc_',(11.6,.7,.9),Mdk,None,(0,0,-50),bev=.06); scatter('beams',c,[(0,y,H-.4) for y in range(-4,44,4)]); nt_+=12
c=lathe('pp_',[(.24,0),(.24,3.8),(.32,3.8),(.32,4),(.24,4)],Mb,None,(0,0,-50),k=20); scatter('pipes',c,[(x,y,H-1.2) for x in(-4.6,-3.9) for y in range(-6,42,4)],[(-math.pi/2,0,0)]*24); nt_+=24
def em(c,e):
    m=bpy.data.materials.new('em'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=lin(c); b.inputs['Emission Strength'].default_value=e; return m
from kit import lin
Er=em('#ff2a14',7); Ew=em('#ffdca0',26); Mn=em('#e9dfc6',.10); LAST=3
def spot(p,g,e,c,ang,blend=.7,vol=1.0,size=.12):
    l=bpy.data.lights.new('sp','SPOT'); l.energy=e; l.color=c; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=size; l.volume_factor=vol; o=bpy.data.objects.new('sp',l); S_.collection.objects.link(o); o.location=p; o.rotation_euler=(V(*g)-V(*p)).to_track_quat('-Z','Y').to_euler(); return o
for i in range(10):
    q_=-1 if i<5 else 1; y=DY[i%5]; n=i+1; on=n==LAST; x=q_*HW
    D=empty('door',None,(x,y,0),(0,0,-q_*math.pi/2 if q_>0 else math.pi/2)) # local -y looks into the hall
    D.rotation_euler=(0,0,q_*-math.pi/2)
    box('dr',(DW-.1,.28,DH-.1),Md,D,(0,.30,DH/2),bev=.03)
    for z,h in((2.0,2.6),(5.35,2.9)): 
        for q2 in(-1,1): box('drp',(1.16,.10,h),Md,D,(q2*.76,.13,z),bev=.05)
    for q2 in(-1,1): box('frm',(.42,.62,DH+.42),Mdk,D,(q2*(DW/2+.16),.05,(DH+.42)/2),bev=.05)
    box('frm',(DW+.74,.62,.42),Mdk,D,(0,.05,DH+.2),bev=.05)
    lathe('knb',[(0,0),(.20,.0),(.20,.05),(.08,.09),(.08,.24),(.20,.32),(.21,.44),(.12,.54),(0,.55)],Mb,D,(1.18,.15,3.7),(math.pi/2,0,0),k=28)
    lathe('plq',[(0,0),(.70,0),(.74,.04),(.70,.10),(.60,.12),(0,.12)],Mb,D,(0,.10,6.0-.1),(math.pi/2,0,0),k=48); lathe('plq',[(0,.12),(.60,.12),(.59,.15),(0,.15)],mat('#e6dcc4',.35),D,(0,.10,5.9),(math.pi/2,0,0),k=48); text(str(n),.80,mat('#15120e',.5),D,(0,-.07,5.88),ex=.01)
    lathe('lmp',[(0,.42),(.12,.42),(.16,.32),(.46,.02),(.50,-.04),(.44,-.02),(.14,.26),(0,.28)],Mdk,D,(0,-.85,DH+1.55),k=36); box('arm',(.08,.95,.08),Mdk,D,(0,-.35,DH+1.95),bev=.02); ball('glb',.21,Ew if on else Er,D,(0,-.85,DH+1.50),(1,1,1.15),4)
    wx=x-q_*.85
    if on: spot((wx,y,DH+1.30),(wx-q_*.9,y-.4,0),9500,(1,.78,.46),84,vol=1.0); spot((wx-q_*.5,y-.3,DH+1.2),(x,y,3.2),2600,(1,.80,.50),64,vol=.3); spot((x-q_*.7,y-3.2,7.4),(-1.7,15.6,8.6),1500,(1,.80,.52),40,vol=.0); spot((-3.4,9.5,2.4),(-1.7,15.2,10.2),1500,(1,.80,.56),22,vol=.0,size=.4)
    else: spot((wx,y,DH+1.30),(x-q_*.25,y,.4),2300,(1,.13,.06),70,vol=.7)
# far window, high up: the only cold light
box('win',(3.2,.2,3.2),em('#9fc4ff',5),None,(0,LEN-4.3,9.6),bev=0); [box('wbr',(.16,.3,3.4),Mdk,None,(k*.8,LEN-4.45,9.6),bev=0) for k in(-1,0,1)]; box('wbr',(3.4,.3,.16),Mdk,None,(0,LEN-4.45,9.6),bev=0); spot((0,LEN-4.7,10.4),(0,14,0),9000,(.50,.70,1),34,vol=1.25,size=.5)
lights(0,.0); S_.world.node_tree.nodes['Background'].inputs[1].default_value=.0
# people
import outfit; kid=outfit.plain('k301','#e8bd98','#c79a1e','#31435f','#2a1a12','kd_shock',.74,'#9c7612'); stand(kid,1.0,1.7,-8,nod=2,turn=-6)
cal=outfit.plain('cl','#d8d2c8','#1b1c22','#131318','#141012','dd_smile',1.30,'#d8d2c8'); stand(cal,-1.7,15.6,6,nod=-4,tilt=9); cal['root'].scale=(1.34,1.30,1.42)
import char2,wax,outfit; wx_=wax.Wax(cal); cal['neck'].rotation_euler=(math.radians(8),math.radians(19),math.radians(-6)); outfit.suit(cal); outfit.hoodie(kid)
# portrait light: warm from the open lamp side, cold behind, a small eye light
area((-2.6,-2.2,6.6),(1.0,1.7,4.6),150,(1,.74,.46),.8); area((4.4,4.6,7.2),(1.0,1.7,4.8),260,(1,.22,.12),.6); area((.2,-4.2,4.8),(1.0,1.7,4.6),26,(.8,.88,1),.6)
finish(True)
char2.upgrade()
for o in S_.objects:
    if o.name.startswith(('lmp','glb','arm','hat','brim','crown','band')): o.visible_shadow=False
    if o.type=='LIGHT' and o.data.type=='AREA': o.data.volume_factor=0
area((-1.0,-5,11.5),(0,14,3),900,(.42,.55,.80),7).data.volume_factor=0
cu=camu((-.55,-6.6,4.2),(-.55,-6.6,4.2),(-.30,8,5.3),(-.30,8,5.3),46,0); cu(0,0); cm=S_.camera
# planar reflection on the floor
try:
    pr=bpy.data.lightprobes.new('mirror','PLANE'); po=bpy.data.objects.new('mirror',pr); S_.collection.objects.link(po); po.location=(0,17,.012); po.scale=(6.5,26,1); pr.influence_distance=.25; pr.clip_start=.03; print('F planar ok')
except Exception as e: print('F planar',e)
# air
vb=box('air',(14,60,15),mat('#ffffff'),None,(0,17,7.2),bev=0); vm=bpy.data.materials.new('air'); vm.use_nodes=True; n=vm.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); v=n.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=.0085; v.inputs['Anisotropy'].default_value=.35; v.inputs['Color'].default_value=(.9,.93,1,1); n.links.new(v.outputs[0],o.inputs['Volume']); vb.data.materials.clear(); vb.data.materials.append(vm); vb.visible_shadow=False
e=S_.eevee; S_.render.engine='BLENDER_EEVEE'; S_.render.resolution_x,S_.render.resolution_y=W,W*16//9; S_.render.resolution_percentage=100; e.taa_render_samples=SP; e.use_shadows=True; e.shadow_ray_count=2; e.shadow_step_count=6; e.use_raytracing=True; e.ray_tracing_method='SCREEN'; e.use_fast_gi=False; e.fast_gi_distance=6; e.volumetric_tile_size='4'; e.volumetric_samples=64; e.volumetric_start=.5; e.volumetric_end=60; e.use_volumetric_shadows=True; e.volumetric_shadow_samples=6
S_.view_settings.view_transform='AgX'; S_.view_settings.look='AgX - Medium High Contrast'; S_.view_settings.exposure=float(os.environ.get('EX','0')); cm.data.dof.use_dof=True; cm.data.dof.aperture_fstop=2.4; cm.data.dof.focus_distance=8.0
# bloom and grade in Blender's own compositor
try:
    g=bpy.data.node_groups.new('grade','CompositorNodeTree'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); rl=g.nodes.new('CompositorNodeRLayers'); gl=g.nodes.new('CompositorNodeGlare'); ou=g.nodes.new('NodeGroupOutput'); gl.inputs['Type'].default_value='Bloom'; gl.inputs['Threshold'].default_value=1.1; gl.inputs['Strength'].default_value=.55; gl.inputs['Size'].default_value=.62
    cb=g.nodes.new('CompositorNodeColorBalance'); print('F cb',[i.name for i in cb.inputs][:12]); g.links.new(rl.outputs['Image'],gl.inputs['Image']); g.links.new(gl.outputs['Image'],cb.inputs['Image']); g.links.new(cb.outputs['Image'],ou.inputs[0])
    for nm,v in(('Lift',(.985,1.0,1.03,1)),('Gamma',(1.0,1.0,1.0,1)),('Gain',(1.05,1.0,.95,1))):
        for s in cb.inputs:
            if s.name==nm and s.type=='RGBA': s.default_value=v
    S_.compositing_node_group=g; S_.render.use_compositing=True; print('F comp ok')
except Exception as e_: print('F comp',e_)
print('F instances',nt_,flush=True)
S_.render.image_settings.file_format='PNG'
def shoot(n,p,g,fov,foc):
    camu(p,p,g,g,fov,0)(0,0) if 0 else None; cm.location=p; cm.rotation_euler=((V(*g)-V(*p)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(5 if n==1 else -9),3,'Z')).to_euler(); cm.data.angle=math.radians(fov); cm.data.dof.focus_distance=foc; S_.render.filepath=OUT.replace('.png',f'_{n}.png'); t0=time.time(); bpy.ops.render.render(write_still=True); print('F took',n,round(time.time()-t0,1),flush=True)
A0=math.degrees(cm.data.angle)
for n in os.environ.get('SH','12'):
    if n=='1': shoot(1,(-.55,-6.6,4.2),(-.30,8,5.2),A0,8.3)
    if n=='2':
        for o in kid['root'].children_recursive: o.hide_render=True
        shoot(2,(.35,9.2,3.0),(-1.62,15.4,8.15),30,8.0)
