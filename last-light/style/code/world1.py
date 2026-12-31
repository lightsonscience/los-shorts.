"""the fantasy world: village under giant mushrooms, chained islands over a glowing sea, the castle, two moons. and one person standing still"""
import bpy,math,random,sys,os,time,numpy as np
from mathutils import Vector as V3,noise as mn,Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
R=random.Random(11); FPS=24; DUR=6.0
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection
def lin(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
FOGC=('#5a4f9c','#2fa6a8')
def fogit(m,sh,k=1):
    N=m.node_tree.nodes; L=m.node_tree.links.new; out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]; cd=N.new('ShaderNodeCameraData'); ge=N.new('ShaderNodeNewGeometry'); sp=N.new('ShaderNodeSeparateXYZ'); L(ge.outputs['Position'],sp.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='DIVIDE'; f.inputs[1].default_value=-230*k; L(cd.outputs['View Distance'],f.inputs[0]); e=N.new('ShaderNodeMath'); e.operation='EXPONENT'; L(f.outputs[0],e.inputs[0]); o=N.new('ShaderNodeMath'); o.operation='SUBTRACT'; o.inputs[0].default_value=1; L(e.outputs[0],o.inputs[1])
    q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.86; L(o.outputs[0],q.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-30; r.inputs[2].default_value=45; L(sp.outputs[2],r.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L(r.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=lin(FOGC[1]); mx.inputs[7].default_value=lin(FOGC[0]); em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=.42; L(mx.outputs[2],em.inputs[0]); ms=N.new('ShaderNodeMixShader'); L(q.outputs[0],ms.inputs[0]); L(sh,ms.inputs[1]); L(em.outputs[0],ms.inputs[2]); L(ms.outputs[0],out.inputs[0])
_M={}
def pbr(col,tex=None,sc=.2,bump=.4,rough=None,metal=0,em=0,emc=None,rnd=.12,coat=0,tr=0,moss=None):
    """colour x texture map, roughness map, height map, all box projected; each copy gets its own tone"""
    k=(col,tex,sc,bump,rough,metal,em,emc,rnd,coat,moss)
    if k in _M: return _M[k]
    m=bpy.data.materials.new('w'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b=N['Principled BSDF']; c=lin(col); b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Roughness'].default_value=rough or .6; oi=N.new('ShaderNodeObjectInfo'); rm=N.new('ShaderNodeMapRange'); rm.inputs[3].default_value=1-rnd; rm.inputs[4].default_value=1+rnd; L(oi.outputs['Random'],rm.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); L(rm.outputs[0],hs.inputs['Value']); hr=N.new('ShaderNodeMapRange'); hr.inputs[3].default_value=.5-rnd*.22; hr.inputs[4].default_value=.5+rnd*.22; L(oi.outputs['Random'],hr.inputs[0]); L(hr.outputs[0],hs.inputs['Hue']); hs.inputs['Color'].default_value=c
    if tex:
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,)*3; L(tc.outputs['Object'],mp.inputs[0])
        def im(k_,cs): t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/pbr/{tex}_{k_}.png',check_existing=True); t.image.colorspace_settings.name=cs; t.projection='BOX'; t.projection_blend=.3; L(mp.outputs[0],t.inputs[0]); return t.outputs[0]
        h=im('h','Non-Color'); mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mu.inputs[6].default_value=c; rr=N.new('ShaderNodeMapRange'); rr.inputs[1].default_value=.35; rr.inputs[2].default_value=.75; rr.inputs[3].default_value=.45; rr.inputs[4].default_value=1.35; rr.clamp=False; L(h,rr.inputs[0]); cb=N.new('ShaderNodeCombineColor'); [L(rr.outputs[0],cb.inputs[i]) for i in range(3)]; L(cb.outputs[0],mu.inputs[7]); L(mu.outputs[2],hs.inputs['Color'])
        if rough is None: L(im('r','Non-Color'),b.inputs['Roughness'])
        bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.12; L(h,bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    src=hs.outputs[0]
    if moss: # anything facing up grows
        ge=N.new('ShaderNodeNewGeometry'); sx=N.new('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.75; L(sx.outputs[2],mr.inputs[0]); mz=N.new('ShaderNodeMix'); mz.data_type='RGBA'; L(mr.outputs[0],mz.inputs[0]); L(src,mz.inputs[6]); mz.inputs[7].default_value=lin(moss); src=mz.outputs[2]
    L(src,b.inputs['Base Color'])
    if em: b.inputs['Emission Color'].default_value=lin(emc or col); b.inputs['Emission Strength'].default_value=em
    fogit(m,b.outputs[0]); _M[k]=m; return m
def glow(col,e,k=1.0,rnd=0):
    m=bpy.data.materials.new('g'); m.use_nodes=True; N=m.node_tree.nodes; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.02,.02,.02,1); b.inputs['Emission Color'].default_value=lin(col); b.inputs['Emission Strength'].default_value=e; fogit(m,b.outputs[0],k*2.2); return m
def obj(n,v,f,m,par=None,loc=(0,0,0),smooth=False,mi=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in v],[],f); [me.materials.append(x) for x in(m if isinstance(m,list) else [m])]
    if mi: me.polygons.foreach_set('material_index',mi)
    me.polygons.foreach_set('use_smooth',[smooth]*len(f)); me.update(); o=bpy.data.objects.new(n,me); COL.objects.link(o); o.parent=par; o.location=loc; return o
class B:
    """collects boxes, prisms and drums into one mesh"""
    def __init__(s): s.v=[];s.f=[];s.m=[]
    def add(s,v,f,m): k=len(s.v); s.v+=v; s.f+=[tuple(i+k for i in q) for q in f]; s.m+=[m]*len(f)
    def box(s,c,d,m,top=1,rz=0,shear=(0,0)):
        x,y,z=c; a,b_,h=d[0]/2,d[1]/2,d[2]; v=[]
        for q,k in((0,1),(1,top)):
            for i,j in((-1,-1),(1,-1),(1,1),(-1,1)): px,py=i*a*k+shear[0]*q,j*b_*k+shear[1]*q; v.append((x+px*math.cos(rz)-py*math.sin(rz),y+px*math.sin(rz)+py*math.cos(rz),z+h*q))
        s.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    def drum(s,c,prof,m,n=10,ph=0):
        x,y,z=c; v=[(x+r*math.cos(2*math.pi*i/n+ph),y+r*math.sin(2*math.pi*i/n+ph),z+h) for r,h in prof for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]+[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))]; s.add(v,f,m)
    def gable(s,c,w,d,h,m,sk=0): x,y,z=c; a,b_=w/2,d/2; s.add([(x-a,y-b_,z),(x+a,y-b_,z),(x+a,y+b_,z),(x-a,y+b_,z),(x+sk,y-b_*1.02,z+h),(x+sk*.6,y+b_*1.02,z+h)],[(3,2,1,0),(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],m)
    def make(s,n,mats,bev=.05): 
        o=obj(n,s.v,s.f,mats,mi=s.m)
        if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=2; q.limit_method='ANGLE'; o.data.polygons.foreach_set('use_smooth',[True]*len(s.f)); o.modifiers.new('w','WEIGHTED_NORMAL')
        return o
def inst(n,proto,pts,par=None):
    """procedural instancing. pts: (x,y,z, rz, scale)"""
    me=bpy.data.meshes.new(n); me.from_pydata([p[:3] for p in pts],[],[]); o=bpy.data.objects.new(n,me); COL.objects.link(o); o.parent=par; a=me.attributes.new('rot','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',[q for p in pts for q in(0,0,p[3])]); a=me.attributes.new('scl','FLOAT','POINT'); a.data.foreach_set('value',[p[4] for p in pts])
    g=bpy.data.node_groups.new(n,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=g.nodes; L=g.links.new; i=N.new('NodeGroupInput'); u=N.new('NodeGroupOutput'); ip=N.new('GeometryNodeInstanceOnPoints'); oi=N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value=proto; oi.inputs['As Instance'].default_value=True; r=N.new('GeometryNodeInputNamedAttribute'); r.data_type='FLOAT_VECTOR'; r.inputs['Name'].default_value='rot'; s=N.new('GeometryNodeInputNamedAttribute'); s.data_type='FLOAT'; s.inputs['Name'].default_value='scl'; e=N.new('FunctionNodeEulerToRotation'); L(r.outputs[0],e.inputs[0]); L(i.outputs[0],ip.inputs['Points']); L(oi.outputs['Geometry'],ip.inputs['Instance']); L(e.outputs[0],ip.inputs['Rotation']); L(s.outputs[0],ip.inputs['Scale']); L(ip.outputs[0],u.inputs[0]); o.modifiers.new('i','NODES').node_group=g; proto.location=(0,0,-900); return o
def fb(x,y,z=0,o=4): return mn.fractal(V3((x,y,z)),1.0,2.0,o)
# ------------------------------------------------ ground: a valley that stops at a cliff
def path(y): return 2.2*math.sin(y*.075)+1.0*math.sin(y*.17+1)
def gh(x,y):
    d=abs(x-path(y)); bank=max(0,d-3.4); h=.0+min(9,bank*.16+bank*bank*.011)+fb(x*.06,y*.06)*min(1,bank*.25)*1.5; edge=max(0,y-(52+4*fb(x*.05,3.3))); return h-edge*edge*.75-edge*2.2
nx,ny=150,130; v=[];f=[]
for j in range(ny+1):
    for i in range(nx+1): x=-58+116*i/nx; y=-22+86*j/ny; v.append((x,y,max(-40,gh(x,y))))
f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
obj('ground',v,f,pbr('#5a5470','plaster',.12,.8,moss='#1f6b58',rnd=0),smooth=True)
stone=pbr('#8f88a0','stone',.35,.5,rnd=.25); wood=pbr('#6e4a3c','door',.5,.5,rnd=.2); warm=glow('#ffb35a',7); dark=pbr('#2c2636','door',.4,.4)
b=B(); b.box((0,0,-.10),(1.25,.95,.16),0,top=.92); inst('cobble',b.make('p',[stone],.05),[(path(y)+q*1.15+R.uniform(-.18,.18),y,gh(path(y),y)+.02,R.uniform(-.4,.4),R.uniform(.75,1.1)) for y in np.arange(-20,52,.92) for q in(-2,-1,0,1,2)])
# ------------------------------------------------ houses with crooked roofs
wall=[pbr(c,'plaster',.3,.5,rnd=.2) for c in('#b9a58c','#8fa3a0','#a88a9c')]; roof=[pbr(c,'tile',.8,.7,rnd=.25) for c in('#5b3f7a','#2f6b78','#8a3f55')]
H=[]
for k in range(3):
    b=B(); w,d,h=[(4.4,4.0,3.2),(3.6,4.6,4.4),(5.0,4.2,3.0)][k]; b.box((0,0,-1.5),(w+.4,d+.4,1.8),2); b.box((0,0,.3),(w,d,h),0); [b.box((x,y,.3),(.26,.26,h),3) for x in(-w/2,w/2) for y in(-d/2,d/2)]; b.box((0,-d/2,.3+h*.5),(w+.1,.2,.2),3)
    b.box((0,-.2,.3+h),(w*1.12,d*1.14,h*.42),0,shear=(.12,0)); b.gable((.12,-.2,.3+h*1.42),w*1.55,d*1.45,h*.95,1,sk=[.5,-.6,.35][k]); b.box((w*.28,d*.2,h*1.6),(.6,.6,h*1.05),2,shear=(.18,0)); b.box((w*.28+.2,d*.2,h*2.62),(.8,.8,.16),2)
    b.box((-.9,-d/2-.05,.3),(1.05,.16,2.0),3); b.box((-.9,-d/2-.35,.05),(1.5,.7,.28),2)
    for x,z in((.95,1.35),(-1.2,h+.75),(.7,h+.75)): b.box((x,-d/2-(.05 if z<h else .30),z),(.82,.12,.95),4); b.box((x,-d/2-(.12 if z<h else .37),z+.42),(.86,.06,.07),3); b.box((x,-d/2-(.12 if z<h else .37),z),(.07,.06,.95),3); b.box((x,-d/2-(.16 if z<h else .41),z-.18),(1.1,.3,.14),3)
    [b.box((q*(w/2+.02),0,1.4),(.10,.8,.95),4) for q in(-1,1)]; H.append(b.make('house',[wall[k],roof[k],stone,wood,warm],.05))
P=[[],[],[]]; chim=[]; used=[]
for y in np.arange(4,48,5.6):
    for q in(-1,1):
        for row,dx in((0,7.0),(1,14.5),(2,23)):
            x=path(y)+q*(dx+R.uniform(-.8,.8)); yy=y+R.uniform(-1.2,1.2)+row*1.6
            if (row and R.random()<.18) or (y<9 and row==0): continue
            k=R.randrange(3); sc=R.uniform(.9,1.25); rz=q*(math.pi/2)*(.82 if row==0 else .7)+R.uniform(-.2,.2); P[k].append((x,yy,gh(x,yy)+.1,rz,sc)); used.append((x,yy)); chim.append((x,yy,gh(x,yy)+9.5*sc))
[inst('houses',H[k],P[k]) for k in range(3)]
free=lambda x,y,r: all((x-a)**2+(y-c)**2>r*r for a,c in used) and abs(x-path(y))>4
# ------------------------------------------------ giant mushrooms
stem=pbr('#d9cbb8','plaster',.18,.5,rnd=.1); gill=glow('#ff7ad0',1.5); caps=[pbr(c,'tile',.12,.35,coat=.4,em=.10,emc=c,rnd=.1) for c in('#7a2f8f','#2a7f9e','#b03a68')]; spot=glow('#ffd9f4',2.4); SH=[]
for k in range(3):
    b=B(); b.drum((0,0,-2),[(1.5,0),(1.05,3),(.85,8),(1.0,12.6),(1.3,13.4)],0,14); b.drum((0,0,11.2),[(1.0,0),(5.2,.5),(6.3,.35)],2,24); b.drum((0,0,11.5),[(6.35,0),(6.5,.5),(5.9,1.7),(4.6,2.9),(2.6,3.8),(.6,4.1)],1,24)
    for i in range(13): a=i*2.4; r=[1.6,3.1,4.6][i%3]; z={1.6:15.35,3.1:14.75,4.6:13.95}[r]; b.drum((r*math.cos(a),r*math.sin(a),z),[(.62,-.4),(.55,.22),(.2,.34)],3,10)
    SH.append(b.make('mush',[stem,caps[k],gill,spot],.06))
MP=[(-12.5,13,1.15),(13.5,20,1.45),(-17,31,1.8),(18.5,37,1.5),(-9.5,45,1.0),(27,14,1.9),(-30,18,2.0),(10.5,47,.8),(-26,42,1.6),(33,44,1.7)]
for k in range(3): inst('mushrooms',SH[k],[(x,y,gh(x,y),R.random()*6,s) for i,(x,y,s) in enumerate(MP) if i%3==k]+[(x,y,gh(x,y)+.1,R.random()*6,R.uniform(.05,.16)) for x,y in((R.uniform(-30,30),R.uniform(-14,48)) for _ in range(60)) if free(x,y,3)])
# ------------------------------------------------ crystals, grass, luminous trees
def cry(c,e): return pbr(c,None,rough=.08,coat=1,em=e,emc=c,rnd=.3)
C=[]
for c in('#0f86b8','#6a2bd0'):
    b=B()
    for i in range(7): a=i*.9; h=[4.2,3.0,2.4,1.9,2.7,1.4,1.1][i]; r=.0 if i==0 else .55+.12*i; t=(r*.7*math.cos(a),r*.7*math.sin(a)); x,y=r*math.cos(a),r*math.sin(a); w=.36*h**.5; n=6; p=[(w*.72,0),(w,h*.22),(w*.86,h*.72),(.02,h)]; vv=[(x+rr*math.cos(2*math.pi*j/n)+t[0]*z/h*1.4,y+rr*math.sin(2*math.pi*j/n)+t[1]*z/h*1.4,z-.3) for rr,z in p for j in range(n)]; b.add(vv,[(l*n+j,l*n+(j+1)%n,(l+1)*n+(j+1)%n,(l+1)*n+j) for l in range(3) for j in range(n)],0)
    C.append(b.make('crystal',[cry(c,.38)],0))
for k in(0,1): inst('crystals',C[k],[(x,y,gh(x,y),R.random()*6,R.uniform(.25,1.0)) for x,y in((R.uniform(-34,34),R.uniform(-16,50)) for _ in range(110)) if free(x,y,3.4)]+([(-5.0,-5.2,gh(-5,-5.2),.4,1.25),(6.4,1.5,gh(6.4,1.5),1.2,1.1)] if k==0 else [(5.6,-6.0,gh(5.6,-6),2.0,1.35),(-7.2,2.0,gh(-7.2,2),1,1.2)]))
b=B(); [b.box((.16*math.cos(i*1.7),.16*math.sin(i*1.7),0),(.07,.05,.75+.35*(i%3)),0,top=.15,rz=i,shear=(.16*math.cos(i*1.7),.16*math.sin(i*1.7))) for i in range(7)]; inst('grass',b.make('gr',[pbr('#2aa58a',None,rough=.6,em=.05,rnd=.4)],0),[(x,y,gh(x,y)-.02,R.random()*6,R.uniform(.6,1.4)) for x,y in((R.gauss(0,17),R.uniform(-15,52)) for _ in range(5200)) if abs(x-path(y))>3.0])
lt=[]
for c in('#58f0c8','#ffa6e6'):
    b=B(); b.drum((0,0,-.5),[(.55,0),(.34,2),(.28,5)],0,8)
    for i in range(16): a=i*2.4; r=.4+.16*i**.9; b.box((r*math.cos(a),r*math.sin(a),4.0+2.9*math.sin(i*1.3)*.5+.10*(16-i)),(2.0-.04*i,2.0-.04*i,1.35),1,rz=a,top=.8)
    lt.append(b.make('tree',[pbr('#4b3a52','door',.6,.8),pbr(c,'plaster',.5,.8,em=.42,emc=c,rnd=.3)],.12))
for k in(0,1): inst('trees',lt[k],[(x,y,gh(x,y),R.random()*6,R.uniform(.8,1.7)) for x,y in((R.choice([-1,1])*R.uniform(11,54),R.uniform(-8,50)) for _ in range(120)) if free(x,y,4.2)])
# lamps along the path, with a real light at the near ones
b=B(); b.box((0,0,-.3),(.6,.6,.5),0); b.drum((0,0,0),[(.13,0),(.09,3.4)],1,8); b.box((.45,0,3.3),(1.1,.12,.12),1); b.drum((.85,0,2.45),[(.20,0),(.27,.1),(.27,.55),(.10,.75)],2,8); b.drum((.85,0,3.15),[(.36,0),(.05,.3)],1,8); lp=[(path(y)+q*3.6,y,gh(path(y)+q*3.6,y),0 if q<0 else math.pi,1.0) for i,y in enumerate(np.arange(0,50,6.5)) for q in((-1,) if i%2 else (1,))]; inst('lamps',b.make('lamp',[stone,dark,glow('#ffc46b',16)],.02),lp)
def light(p,e,c,r=.3): l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=lin(c)[:3]; l.shadow_soft_size=r; l.use_shadow=False; o=bpy.data.objects.new('l',l); COL.objects.link(o); o.location=p; return o
for x,y,z,rz,_ in lp[:6]: light((x+(.85 if rz==0 else -.85),y,z+2.3),420,'#ff9f4a')
for x,y,s in MP[:4]: light((x,y,gh(x,y)+10*s),3800*s,'#ff5fc8',2)
light((-5,-5.0,2.2),160,'#49e0ff'); light((5.6,-6,2.4),160,'#a45bff')
# ------------------------------------------------ floating islands on chains, water that falls up
IS=[]
for k in range(3):
    n=40; v=[];f=[]; prof=[(0,1.1),(.35,1.0),(.70,.75),(.92,.35),(1.0,0),(.86,-.55),(.60,-1.3),(.34,-2.2),(.14,-3.1),(.0,-3.8)]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; q=1+.30*fb(math.cos(a)*1.3+k*9,math.sin(a)*1.3,z*.5); q2=1+(.35*fb(math.cos(a)*3+k*5,math.sin(a)*3,z*1.4) if z<0 else 0); v.append((r*q*q2*10*math.cos(a),r*q*q2*10*math.sin(a),z*(3.0 if z>0 else 6.0)*(1+.2*fb(a,k,z))))
    f=[(j*n+(i+1)%n,j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n) for j in range(len(prof)-1) for i in range(n)]; IS.append(obj('isl',v,[q[::-1] for q in f],pbr('#6a5f86','plaster',.10,1.0,moss='#2a8f74',rnd=.15),smooth=True))
NEAR=[(-34,84,15,1.5),(36,96,24,1.9),(-62,132,38,2.6),(70,150,12,2.3),(-22,170,52,1.7),(26,62,33,.75),(-19,66,27,.6),(48,190,58,2.4)]; BOB=[]
b=B(); n=10; m_=6
for t_ in(0,1):
    for i in range(n):
        for j in range(m_): a=2*math.pi*i/n; c=2*math.pi*j/m_; rr=.62+.17*math.cos(c); p=(rr*math.cos(a),.17*math.sin(c),1.35*rr*math.sin(a)+t_*1.45); b.v.append((p[1],p[0],p[2]) if t_ else p)
    k=t_*n*m_; b.f+=[(k+i*m_+j,k+((i+1)%n)*m_+j,k+((i+1)%n)*m_+(j+1)%m_,k+i*m_+(j+1)%m_) for i in range(n) for j in range(m_)]; b.m+=[0]*n*m_
chain=b.make('chain',[pbr('#5d5a66','brass',.6,.5,metal=.8)],0)
def fall(par,x,y,z0,z1,w):
    m=bpy.data.materials.new('fall'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b_=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,.10); mp.name='flow'; no=N.new('ShaderNodeTexNoise'); no.inputs['Detail'].default_value=3; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],no.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.70; r.inputs[3].default_value=.35; r.inputs[4].default_value=3.2; L(no.outputs[0],r.inputs[0]); b_.inputs['Emission Color'].default_value=lin('#7df3ff'); L(r.outputs[0],b_.inputs['Emission Strength']); b_.inputs['Base Color'].default_value=lin('#1c6f8a'); fogit(m,b_.outputs[0],1.6); n=12
    vv=[(x+w*(i/n-.5),y-.5*math.sin(math.pi*i/n)*w*.25,z) for z in np.linspace(z0,z1,14) for i in range(n+1)]; o=obj('fall',vv,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(13) for i in range(n)],m,par,smooth=True); FL.append(mp); return o
FL=[]; SEA=-26.0
for i,(x,y,z,s) in enumerate(NEAR):
    e=bpy.data.objects.new('E',None); COL.objects.link(e); e.location=(x,y,z); BOB.append((e,z,i)); o=bpy.data.objects.new('isl',IS[i%3].data); COL.objects.link(o); o.parent=e; o.scale=(s,)*3; o.rotation_euler[2]=i
    for q in(-1,1): L_=z-SEA-8*s; inst('chain',chain,[(x*0+q*5.5*s,0,-12*s*.6-k*2.9*.9*s*.6,0,s*.6*1.0) for k in range(int(L_/(2.9*.9*s*.6))+1)],e)
    if i in(0,1,3): fall(e,2*s,-8.6*s,SEA-z,1.0*s,3.4*s)
    for k in(0,1): inst('itree',lt[k],[(r*math.cos(a),r*math.sin(a),2.6*s*(1-(r/(9*s))**2)+.2,a,R.uniform(.5,1.1)*s*.7) for r,a in((R.uniform(1,7)*s,R.random()*6.3) for _ in range(9))],e)
    if i%2==0: inst('ihouse',H[i%3],[(q*2.6*s,-3.5*s+q*.6*s,2.2*s,q*.4,.55*s) for q in(-1,.2,1.3)],e)
for k in range(3): IS[k].location=(0,0,-900); inst('far',IS[k],[(R.uniform(-230,230),R.uniform(190,420),R.uniform(-4,120),R.random()*6,R.uniform(.5,3.4)) for _ in range(26)]); inst('rocks',IS[k],[(R.uniform(-60,60),R.uniform(58,150),R.uniform(2,60),R.random()*6,R.uniform(.03,.13)) for _ in range(36)])
# ------------------------------------------------ the castle, and the bridge to it
ck=pbr('#6d6690','stone',.10,.7,rnd=.1); cr=pbr('#3a2a6e','tile',.3,.6); wn=glow('#ffc871',9); b=B(); cx,cy,cz=4,235,34
b.drum((0,0,-70),[(16,0),(26,30),(33,58),(40,68),(39,71)],0,18,ph=.2)
for x,y,w,h in((0,0,9,46),(-13,-6,6,30),(13,-4,6.4,34),(-22,2,5,20),(22,4,5,23),(-7,9,5,38),(8,10,5,41),(-16,-15,4.2,15),(16,-15,4.2,16),(0,-9,7,26)):
    b.drum((x,y,0),[(w*.56,0),(w*.5,h*.1),(w*.47,h*.9),(w*.62,h*.93),(w*.62,h)],0,10); b.drum((x,y,h),[(w*.72,0),(w*.42,w*.9),(.05,w*2.5)],1,10)
    for q in range(int(h/4.2)): a=-math.pi/2+(q%3-1)*.62; b.box((x+w*.49*math.cos(a),y+w*.49*math.sin(a),2.6+q*4.0),(.62,.62,1.35),2,rz=a)
for x0,x1,y in((-22,22,-14),(-22,-13,0),(13,22,0)): b.box(((x0+x1)/2,y,0),(x1-x0,2.4,9),0); [b.box((x0+1+2*i,y,9),(1.1,2.5,1.3),0) for i in range(int((x1-x0)/2))]
cs=b.make('castle',[ck,cr,wn],0); cs.location=(cx,cy,cz)
b=B(); 
for i in range(60): b.box((0,i*3.0,0),(4.4,2.9,.5),0); [b.box((q*2.1,i*3.0,.5),(.28,2.9,.75),0) for q in(-1,1)]
for i in range(0,60,6): [b.box((q*2.1,i*3.0,.5),(.6,.6,2.2),0) or b.drum((q*2.1,i*3.0,2.7),[(.28,0),(.36,.4),(.1,.8)],1,8) for q in(-1,1)]; b.box((0,i*3.0,-9),(2.0,2.2,9.2),0,top=2.0)
br=b.make('bridge',[ck,glow('#7fe9ff',12)],0); br.location=(path(51),50,gh(path(51),50)-.1); br.rotation_euler=(math.atan2(cz-3-br.location[2],166),0,-math.atan2(cx-path(51),166))
# ------------------------------------------------ the sea that glows
m=bpy.data.materials.new('sea'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b_=N['Principled BSDF']; b_.inputs['Base Color'].default_value=lin('#06303c'); b_.inputs['Roughness'].default_value=.10; ge=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.name='sea'; mp.inputs['Scale'].default_value=(.045,)*3; L(ge.outputs['Position'],mp.inputs[0]); vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2; ad=N.new('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; L(mp.outputs[0],no.inputs[0]); L(no.outputs['Color'],ad.inputs[0]); ad.inputs[1].default_value=(.9,)*3; L(mp.outputs[0],ad.inputs[2]); L(ad.outputs[0],vo.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.16; r.inputs[3].default_value=2.1; r.inputs[4].default_value=.10; L(vo.outputs[0],r.inputs[0]); b_.inputs['Emission Color'].default_value=lin('#22e6d2'); L(r.outputs[0],b_.inputs['Emission Strength']); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.3; L(no.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b_.inputs['Normal']); fogit(m,b_.outputs[0],.9); SEAM=mp
obj('sea',[(-700,40,SEA),(700,40,SEA),(700,900,SEA),(-700,900,SEA)],[(0,1,2,3)],m)
# ------------------------------------------------ sky: nebula, stars, aurora, two moons, a ringed planet
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links.new; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sx.inputs[0]); rp=N.new('ShaderNodeValToRGB'); L(sx.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=lin('#3fa7b5'); e[1].position=1; e[1].color=lin('#0a0b2e')
for p,c in((.10,'#7a5fc0'),(.24,'#4a2f8f'),(.48,'#1c1a5a')): q=e.new(p); q.color=lin(c)
nb=N.new('ShaderNodeTexNoise'); nb.inputs['Scale'].default_value=2.3; nb.inputs['Detail'].default_value=7; nb.inputs['Distortion'].default_value=.8; L(tc.outputs['Generated'],nb.inputs[0]); nr=N.new('ShaderNodeValToRGB'); L(nb.outputs[0],nr.inputs[0]); e=nr.color_ramp.elements; e[0].position=.47; e[0].color=(0,0,0,1); e[1].position=.78; e[1].color=lin('#ff6fd0'); q=e.new(.62); q.color=lin('#5a2aa8')
st=N.new('ShaderNodeTexVoronoi'); st.inputs['Scale'].default_value=130; L(tc.outputs['Generated'],st.inputs[0]); sr=N.new('ShaderNodeMapRange'); sr.inputs[1].default_value=.05; sr.inputs[2].default_value=.12; sr.inputs[3].default_value=2.2; sr.inputs[4].default_value=0; L(st.outputs[0],sr.inputs[0])
am=N.new('ShaderNodeMapping'); am.name='aur'; am.inputs['Scale'].default_value=(3.2,3.2,.35); L(tc.outputs['Generated'],am.inputs[0]); an=N.new('ShaderNodeTexNoise'); an.inputs['Scale'].default_value=2.6; an.inputs['Detail'].default_value=3; an.inputs['Distortion'].default_value=1.6; L(am.outputs[0],an.inputs[0]); ar=N.new('ShaderNodeValToRGB'); L(an.outputs[0],ar.inputs[0]); e=ar.color_ramp.elements; e[0].position=.52; e[0].color=(0,0,0,1); e[1].position=.66; e[1].color=(0,0,0,1); q=e.new(.59); q.color=lin('#3dffb8'); hb=N.new('ShaderNodeValToRGB'); L(sx.outputs[2],hb.inputs[0]); e=hb.color_ramp.elements; e[0].position=.12; e[0].color=(0,0,0,1); e[1].position=.75; e[1].color=(0,0,0,1); q=e.new(.36); q.color=(.9,.9,.9,1)
def mixc(a,c,mode,f=1): n=N.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; n.inputs[0].default_value=f; L(a,n.inputs[6]); L(c,n.inputs[7]); return n.outputs[2]
cs_=N.new('ShaderNodeCombineColor'); [L(sr.outputs[0],cs_.inputs[i]) for i in range(3)]; c=mixc(rp.outputs[0],nr.outputs[0],'ADD',.55); c=mixc(c,mixc(ar.outputs[0],hb.outputs[0],'MULTIPLY'),'ADD',.95); c=mixc(c,cs_.outputs[0],'ADD'); L(c,bg.inputs[0]); bg.inputs[1].default_value=.62; AUR=am
def moon(p,r,c,e_,ring=None):
    m=bpy.data.materials.new('moon'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2/r; no.inputs['Detail'].default_value=8; L(tc.outputs['Object'],no.inputs[0]); rr=N.new('ShaderNodeValToRGB'); L(no.outputs[0],rr.inputs[0]); e=rr.color_ramp.elements; e[0].position=.36; e[0].color=tuple(x*.35 for x in lin(c)[:3])+(1,); e[1].position=.62; e[1].color=lin(c); ge=N.new('ShaderNodeNewGeometry'); vm=N.new('ShaderNodeVectorMath'); vm.operation='DOT_PRODUCT'; vm.inputs[1].default_value=V3((.62,-.55,.42)).normalized(); L(ge.outputs['Normal'],vm.inputs[0]); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=-.15; q.inputs[2].default_value=.75; q.inputs[3].default_value=.03; q.inputs[4].default_value=e_; L(vm.outputs['Value'],q.inputs[0]); em=N.new('ShaderNodeEmission'); L(rr.outputs[0],em.inputs[0]); L(q.outputs[0],em.inputs[1]); L(em.outputs[0],[n for n in N if n.type=='OUTPUT_MATERIAL'][0].inputs[0])
    n,k=48,24; v=[(r*math.sin(math.pi*j/k)*math.cos(2*math.pi*i/n),r*math.sin(math.pi*j/k)*math.sin(2*math.pi*i/n),r*math.cos(math.pi*j/k)) for j in range(k+1) for i in range(n)]; o=obj('moon',v,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(k) for i in range(n)],m,None,p,True); o.visible_shadow=False
    if ring:
        for a,b_,c2,e2 in ring: n=96; o=obj('ring',[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),0) for q in(a*r,b_*r) for i in range(n)],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],glow(c2,e2,99),None,p); o.rotation_euler=(math.radians(68),math.radians(24),0); o.visible_shadow=False
moon((-150,900,360),88,'#cfe4ff',2.0); moon((150,980,300),36,'#ffb6a0',1.8); moon((330,1000,560),120,'#8f7ae0',.85,[(1.35,1.72,'#d9b8ff',.8),(1.80,2.05,'#8fd0ff',.5)])
l=bpy.data.lights.new('sun','SUN'); l.energy=2.6; l.color=(.62,.78,1); l.angle=.02; o=bpy.data.objects.new('sun',l); COL.objects.link(o); o.rotation_euler=(V3((.30,-.62,-.66))).to_track_quat('-Z','Y').to_euler()
l=bpy.data.lights.new('sun2','SUN'); l.energy=.8; l.color=(1,.45,.75); l.angle=.05; l.use_shadow=False; o=bpy.data.objects.new('s2',l); COL.objects.link(o); o.rotation_euler=(V3((-.7,.5,-.3))).to_track_quat('-Z','Y').to_euler()
# ------------------------------------------------ what floats: lanterns, spirits, fireflies, chimney smoke
b=B(); b.drum((0,0,0),[(.30,0),(.42,.25),(.42,.85),(.26,1.05)],0,8); LA=b.make('lantern',[glow('#ff9a3d',9)],0); b=B(); b.drum((0,0,-.5),[(.12,0),(.45,.22),(.5,.5),(.45,.78),(.12,1)],0,8); FF=b.make('orb',[glow('#a8ffe8',14)],0); b=B(); b.drum((0,0,-.5),[(.2,0),(.5,.25),(.55,.5),(.45,.8),(.15,1)],0,9)
sm=bpy.data.materials.new('smoke'); sm.use_nodes=True; q=sm.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=lin('#8a86a8'); q.inputs['Alpha'].default_value=.16; q.inputs['Roughness'].default_value=1; SK=b.make('smoke',[sm],0)
la=[(R.uniform(-45,45),R.uniform(14,130),R.uniform(4,55),0,R.uniform(.7,1.3),R.random()*6,R.uniform(.7,1.4)) for _ in range(130)]; ff=[(R.gauss(0,12),R.uniform(-9,46),R.uniform(.5,8),0,R.uniform(.06,.17),R.random()*6,R.uniform(.5,1.4)) for _ in range(260)]; sk=[(x,y,z,i) for x,y,z in chim for i in range(6)]
LO=inst('lanterns',LA,la); FO=inst('spirits',FF,ff); SO=inst('smokes',SK,[(x,y,z,0,.5+.35*i) for x,y,z,i in sk])
# windmill
b=B(); b.drum((0,0,-1),[(2.6,0),(1.9,8.5)],0,8); b.drum((0,0,7.5),[(2.4,0),(.1,3)],1,8); wm_=b.make('mill',[wall[0],roof[2]],.05); X,Y=-20.5,24; wm_.location=(X,Y,gh(X,Y)); b=B(); [b.box((0,0,0),(.2,.2,.1),0)]
for i in range(4):
    a=i*math.pi/2; vv=[]; 
    for r0,r1,w0,w1 in((.3,6.4,-.07,.07),(1.2,6.2,.07,1.15)): vv=[(r*math.cos(a)-w_*math.sin(a),0.02,r*math.sin(a)+w_*math.cos(a)) for r,w_ in((r0,w0),(r1,w0),(r1,w1),(r0,w1))]; b.add(vv,[(0,1,2,3)],0 if w1<1 else 1)
SAIL=b.make('sail',[wood,pbr('#d8c9b0','plaster',.5,.3)],0); SAIL.location=(X+1.6,Y-2.4,gh(X,Y)+8); SAIL.rotation_euler[2]=.6
# banners on the lamps' side of the street
BN=[]
for i,y in enumerate((6,17,28,39)):
    q=1 if i%2 else -1; x=path(y)+q*4.4; n=10; m=pbr(('#a02a4a','#2a5fa0')[i%2],None,rough=.8,rnd=0); o=obj('ban',[(0,0,0)]*((n+1)*2),[(k*2,k*2+1,k*2+3,k*2+2) for k in range(n)],m,None,(x,y,gh(x,y)),True); BN.append((o,q)); b=B(); b.drum((x,y,gh(x,y)-.3),[(.10,0),(.08,6.6)],0,6); b.make('pole',[dark],0)
# ------------------------------------------------ the one wrong thing
import kit; from kit import *
import cast,outfit,wax,char2
kit.USE_FOG=False; cal=outfit.plain('cl','#d8d2c8','#1b1c22','#131318','#141012','dd_smile',1.30,'#d8d2c8'); cast.setface; cal['root'].location=(path(43),43.0,gh(path(43),43)+.05); cal['root'].scale=(1.10,1.10,1.22); wax.Wax(cal); cal['neck'].rotation_euler=(math.radians(4),math.radians(17),0); outfit.suit(cal); kit.elbows(); char2.upgrade([cal]); NK=cal['neck']
l=bpy.data.lights.new('back','SPOT'); l.energy=5200; l.color=(.45,.9,1); l.spot_size=.7; o=bpy.data.objects.new('back',l); COL.objects.link(o); o.location=(path(43)+3,54,14); o.rotation_euler=(V3((path(43),43,4))-o.location).to_track_quat('-Z','Y').to_euler()
# ------------------------------------------------ camera: a crane out of the crystals
c=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',c); COL.objects.link(cam); S.camera=cam; c.angle=math.radians(58); c.clip_end=3000; c.dof.use_dof=False
KP=[(0,V3((-2.6,-10.5,1.5)),V3((1.0,12,5.0))),(2.6,V3((-.6,-3,3.6)),V3((.6,30,8.5))),(6.0,V3((1.4,13.5,6.0)),V3((.6,48,8.6)))]
def sm_(q): q=max(0,min(1,q)); return q*q*(3-2*q)
def camat(t):
    P=[k[1] for k in KP]; G=[k[2] for k in KP]; u=t/DUR; u=.5*u+.5*sm_(u); q=lambda A:(1-u)**2*A[0]+2*u*(1-u)*(A[1]*2-(A[0]+A[2])*.5)+u*u*A[2]; return q(P)+V3((.05*math.sin(t*1.1),0,.04*math.sin(t*1.7))),q(G)
def setpts(o,co): o.data.vertices.foreach_set('co',np.asarray(co,np.float32).ravel()); o.data.update()
def at(t):
    p,g=camat(t); cam.location=p; cam.rotation_euler=((g-p).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(5*sm_((t-3)/3)),3,'Z')).to_euler()
    for e,z,i in BOB: e.location[2]=z+.9*math.sin(t*.55+i*1.7); e.rotation_euler[2]=.03*math.sin(t*.4+i)
    setpts(LO,[(x+.7*math.sin(t*.6+a),y,z+t*.9*s) for x,y,z,_,_,a,s in la]); setpts(FO,[(x+1.0*math.sin(t*s+a),y+.8*math.cos(t*s*.8+a),z+.6*math.sin(t*1.3*s+a*2)) for x,y,z,_,_,a,s in ff]); setpts(SO,[(x+.35*(i+(t*.8)%1)+.2*math.sin(i+t),y,z-.5+1.15*(i+(t*.8)%1)) for x,y,z,i in sk])
    for q in FL: q.inputs['Location'].default_value[2]=-t*.55
    SEAM.inputs['Location'].default_value=(t*.03,t*.02,0); AUR.inputs['Location'].default_value=(t*.05,0,t*.015); SAIL.rotation_euler[1]=t*.7
    for o,q in BN: n=10; setpts(o,[(q*(.1+2.2*0)+ (k/n)*q*2.4,.35*math.sin(t*4-k*.7)*(k/n),6.2-j*1.5-.12*k/n) for k in range(n+1) for j in(0,1)])
    tw=1 if abs(t-4.6)<.03 else 0; NK.rotation_euler=(math.radians(4),math.radians(17+9*tw),math.radians(-7*tw))   # it does not move. except once
e=S.eevee; S.render.engine='BLENDER_EEVEE'; W=int(os.environ.get('W','540')); S.render.resolution_x,S.render.resolution_y=W,W*16//9; e.taa_render_samples=int(os.environ.get('SP','8')); e.use_shadows=True; e.shadow_ray_count=1; e.shadow_step_count=4; e.use_raytracing=os.environ.get('RT','0')=='1'; S.render.use_persistent_data=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(os.environ.get('EX','.3')); S.render.filter_size=1.5; S.render.image_settings.file_format='PNG'
if __name__=='__main__':
    OUT=os.environ.get('OUT','/tmp/w1'); os.makedirs(OUT,exist_ok=True)
    for i in eval(os.environ.get('FR','[0,72,143]')):
        f=f'{OUT}/{i:04d}.png'
        if os.path.exists(f): continue
        t0=time.time(); at(i/FPS); S.render.filepath=f; bpy.ops.render.render(write_still=True); print('F',i,round(time.time()-t0,1),flush=True)
