"""the vista. one kid at the edge, and a country that turns out to be somebody"""
import os,sys
src=open('/home/claude/ll4/mac/world1.py').read(); exec(src[:src.index('# ------------------------------------------------ ground:')].replace("os.path.abspath(__file__)","'/home/claude/ll4/mac/world2.py'").replace('-230*k','-560*k').replace('default_value=-30; r.inputs[2].default_value=45','default_value=-110; r.inputs[2].default_value=90'))
from skimage.measure import marching_cubes
LAY=os.environ['LAY']; W=int(os.environ.get('W','540')); SP=int(os.environ.get('SP','16')); OUT=os.environ.get('OUT','/tmp/w2'); os.makedirs(OUT,exist_ok=True); rs=np.random.RandomState(5)
FOGC=('#6a6fc0','#58c2c4'); G={}
def reg(l,*o): G.setdefault(l,[]).extend(o); return o[0]
def ngrid(seed,n,o=6,ridge=False,p=.5):
    r=np.random.RandomState(seed); z=np.zeros((n,n)); a=1; import cv2
    for i in range(o): k=4*2**i+3; q=cv2.resize(r.rand(k,k).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); q=np.clip(q,0,1); z+=a*((1-abs(2*q-1))**1.6 if ridge else q); a*=p
    return (z-z.min())/(z.max()-z.min())
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def grid(n,X,Y,Z,m): ny,nx=Z.shape; v=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel(); f=np.stack([i,i+1,i+nx+1,i+nx],1); me=bpy.data.meshes.new(n); me.from_pydata(v.tolist(),[],f.tolist()); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new(n,me); COL.objects.link(o); return o
def many(n,proto,P): o=inst(n,proto,P); return o
# ---------------- the valley
NN=520; Xg,Yg=np.meshgrid(np.linspace(-620,620,NN),np.linspace(60,1150,NN)); LAKE=-92.
def rx(y): return 60*np.sin(y/170.)+30*np.sin(y/71.+1)
rd=ngrid(3,NN,7,True); hl=ngrid(4,NN,6); d=np.abs(Xg-rx(Yg)); side=ss(d,120,430); Zg=-87+16*hl+side*(60+250*rd**1.5)*ss(Yg,60,240)+ss(Yg,620,980)*60*hl
lk=np.hypot((Xg-10)/170,(Yg-300)/115); Zg=np.where(lk<1.35,Zg*(ss(lk,.86,1.35))+(LAKE-9)*(1-ss(lk,.86,1.35)),Zg); rv=np.exp(-((Xg-rx(Yg)-20*np.sin(Yg/40.))/7.5)**2)*(Yg>380); Zg=Zg*(1-rv)+(np.minimum(Zg,-86+(Yg-380)*.022)-3)*rv
from scipy.ndimage import map_coordinates
def zz(x,y): q=map_coordinates(Zg,[(np.atleast_1d(y)-60.)/1090*(NN-1),(np.atleast_1d(x)+620.)/1240*(NN-1)],order=1,mode='nearest'); return q if np.ndim(x) else float(q[0])
if LAY in('mid','far'):
    vg=grid('valley',Xg,Yg,Zg,pbr('#5c5a78','plaster',.012,.9,moss='#1f7a5c',rnd=0)); reg('mid',vg)
    m=bpy.data.materials.new('lake'); m.use_nodes=True; b_=m.node_tree.nodes['Principled BSDF']; b_.inputs['Base Color'].default_value=lin('#04161f'); b_.inputs['Roughness'].default_value=.03; b_.inputs['Metallic'].default_value=.0; b_.inputs['Specular IOR Level'].default_value=1.0; nn=m.node_tree.nodes.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=.25; bu=m.node_tree.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.03; m.node_tree.links.new(nn.outputs[0],bu.inputs['Height']); m.node_tree.links.new(bu.outputs[0],b_.inputs['Normal']); fogit(m,b_.outputs[0],2.2); reg('mid',obj('lake',[(-260,150,LAKE),(280,150,LAKE),(280,470,LAKE),(-260,470,LAKE)],[(0,1,2,3)],m))
    ys=np.linspace(385,1100,240); xs=rx(ys)+20*np.sin(ys/40.); w_=6.0+2.4*np.sin(ys/33.); v=[(x+q*w,y,float(zz(x,y))+3.4) for x,y,w in zip(xs,ys,w_) for q in(-1,1)]; reg('mid',obj('river',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(239)],glow('#5df2ff',5.5,1.3)))
    # forests: canopy like an ocean. three kinds, every one its own size, turn and tone
    TR=[]
    for c,e in(('#1f9e86',.06),('#c45aa6',.10),('#d99a45',.08),('#2f6fb0',.08)):
        b=B(); b.drum((0,0,-.5),[(.16,0),(.10,1.6)],0,5); [b.box((.30*math.cos(i*2.1)*(i<4),.30*math.sin(i*2.1)*(i<4),1.0+.34*i),(1.25-.16*i,1.25-.16*i,.62),1,rz=i*.8,top=.72) for i in range(6)]; TR.append(b.make('tr',[pbr('#4b3a52',None,rough=.8),pbr(c,None,rough=.7,em=e,emc=c,rnd=.35)],0))
    n=420000; x=rs.uniform(-600,600,n); y=65+1050*rs.rand(n)**1.25; z=zz(x,y); sl=np.hypot(zz(x+4,y)-z,zz(x,y+4)-z)/4; import cv2
    dn=ngrid(8,NN,5); kd=ngrid(9,NN,4); gv=lambda A: map_coordinates(A,[(y-60)/1090*(NN-1),(x+620)/1240*(NN-1)],order=1); ok=(z>LAKE+3)&(sl<1.25)&(gv(dn)>.30)&(np.abs(x-rx(y)-20*np.sin(y/40.))>13)&(z<150); kk=gv(kd)+rs.normal(0,.04,n); ty=np.where(kk<.40,3,np.where(kk<.56,0,np.where(kk<.70,1,2)))
    for k in range(4): s=ok&(ty==k); reg('mid',many('forest',TR[k],np.stack([x,y,z,rs.rand(n)*6.3,rs.uniform(2.2,6.2,n)],1)[s].tolist()))
    print('F trees',int(ok.sum()))
    # towns round the lake: every window lit
    HO=[]
    for k in range(3):
        b=B(); w,h=[(1.5,1.6),(1.2,2.6),(1.9,1.4)][k]; b.box((0,0,-1),(w,w*1.1,h+1),0); b.gable((0,0,h),w*1.4,w*1.5,h*.8,1,sk=.2); [b.box((q*.32*w,-w*.56,h*z),(.24,.05,.32),2) for q in(-1,1) for z in(.25,.65)]; [b.box((q*w*.51,0,h*.45),(.05,.24,.32),2) for q in(-1,1)]; HO.append(b.make('ho',[pbr('#b8a890',None,rough=.8,rnd=.25),pbr(('#5b3f8a','#2f6b88','#9a3f55')[k],None,rough=.6,rnd=.3),glow('#ffb45a',14,1.4)],0))
    P=[[],[],[]]
    for cx,cy,r,q in((-120,215,48,260),(135,330,60,420),(-60,428,45,300),(30,520,60,380),(-150,560,50,240),(150,620,70,330)):
        for _ in range(q):
            a=rs.rand()*6.3; rr=r*rs.rand()**.6; X=cx+rr*math.cos(a); Y=cy+rr*math.sin(a)*.8; Z=float(zz(X,Y))
            if Z>LAKE+1.5: P[rs.randint(3)].append((X,Y,Z,rs.uniform(-.6,.6),rs.uniform(1.3,2.6)))
    [reg('mid',many('town',HO[k],P[k])) for k in range(3)]
# ---------------- the titan: marched out of a field, then weathered
if LAY in('mid','far'):
    n=210; ax=np.linspace(-5.2,5.2,n); ay=np.linspace(-6.0,3.2,int(n*.9)); az=np.linspace(-.6,10.4,int(n*1.06)); X,Y,Z=np.meshgrid(ax,ay,az,indexing='ij'); Pt=np.stack([X,Y,Z],-1)
    def cap(a,b,r0,r1): a,b=np.array(a),np.array(b); ba=b-a; h=np.clip(((Pt-a)@ba)/(ba@ba),0,1); return np.linalg.norm(Pt-a-h[...,None]*ba,axis=-1)-(r0+(r1-r0)*h)
    def ell(c,r): q=(Pt-np.array(c))/np.array(r); return (np.linalg.norm(q,axis=-1)-1)*min(r)
    def su(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
    D=cap((0,.2,.9),(0,-.1,5.0),1.75,1.55); D=su(D,cap((-2.0,.0,5.35),(2.0,.0,5.35),.98,.98),.7); D=su(D,cap((0,-.3,5.9),(0,-1.0,7.0),.72,.60),.5); D=su(D,ell((0,-1.35,7.75),(.92,1.02,1.22)),.35); D=su(D,ell((0,-2.02,7.22),(.50,.42,.42)),.25); D=su(D,cap((-.55,-2.20,8.12),(.55,-2.20,8.12),.17,.17),.16); D=su(D,cap((0,-2.28,8.05),(0,-2.50,7.62),.11,.17),.10)
    for q in(-1,1): D=np.maximum(D,-ell((q*.36,-2.36,7.92),(.24,.20,.13))) if 1 else D
    D=np.maximum(D,-ell((0,-2.46,7.30),(.36,.16,.045)))
    for A in(((-1.1,-.2,1.0),(-1.75,-3.3,3.5),.95,.75),((-1.75,-3.3,3.5),(-1.7,-3.9,0),.74,.55),((-1.7,-3.9,.1),(-1.8,-5.0,.05),.45,.35),((1.1,-.2,1.0),(2.5,-3.5,2.5),.95,.72),((2.5,-3.5,2.5),(2.8,-4.5,0),.70,.52),((2.8,-4.4,.1),(3.0,-5.4,.05),.42,.33),((-2.4,0,5.2),(-3.5,-1.5,3.5),.80,.62),((-3.5,-1.5,3.5),(-1.9,-3.4,4.35),.62,.44),((2.4,0,5.2),(3.9,-1.3,3.6),.80,.62),((3.9,-1.3,3.6),(3.4,-3.3,3.35),.62,.42)): D=su(D,cap(*A),.35)
    D=su(D,ell((3.3,-3.95,3.35),(.62,.72,.20)),.2)
    for i in range(4): D=su(D,cap((2.86+.30*i,-4.5,3.36),(2.80+.34*i,-5.25,3.62+.05*i),.15,.11),.08); D=su(D,cap((-2.25+.26*i,-3.75,4.35),(-2.3+.26*i,-4.35,3.75),.15,.11),.08)
    nz3=np.zeros_like(D); 
    for f_,a in((1.1,.16),(2.4,.09),(5.1,.05),(9.7,.026)):
        r=np.random.RandomState(int(f_*10)); L_=[max(3,int(f_*s)+2) for s in(10.4,9.2,11)]; q=r.rand(*L_); c=[np.linspace(0,l-1.001,s) for l,s in zip(L_,D.shape)]; nz3+=a*(1-2*np.abs(2*map_coordinates(q,np.meshgrid(*c,indexing='ij'),order=1)-1))
    strata=.035*np.sin(Z*15+3*nz3*6); face=np.exp(-(((X)/.9)**2+((Y+2.1)/.7)**2+((Z-7.7)/1.0)**2)); D-=(nz3+strata)*(1-.72*face)
    v,f,_,_=marching_cubes(D,0); sc=np.array([10.4/(n-1),9.2/(D.shape[1]-1),11./(D.shape[2]-1)]); v=v*sc+np.array([-5.2,-6.0,-.6]); TS=50.; T0=np.array([44.,1010.,-78.]); v=v*TS+T0
    me=bpy.data.meshes.new('titan'); me.from_pydata(v.tolist(),[],f[:,::-1].tolist()); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(pbr('#7d78a0','plaster',.012,1.0,moss='#2c8f78',rnd=0)); ti=bpy.data.objects.new('titan',me); COL.objects.link(ti); reg('far',ti)
    # what grows on him, and who lives on him
    me.calc_loop_triangles(); fn=np.cross(v[f[:,2]]-v[f[:,0]],v[f[:,1]]-v[f[:,0]]); fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9; fn*=np.sign((fn*0+1)[:,:1]); up=np.abs(fn[:,2]); c_=v[f].mean(1); cand=np.where((fn[:,2]*(1 if fn[c_[:,2]>v[:,2].max()-12][:,2].mean()>0 else -1)>.62)&(c_[:,2]>-40)&~((np.abs(c_[:,0]-44)<44)&(c_[:,1]<935)&(c_[:,2]>245)&(c_[:,2]<375)))[0]; pk=cand[rs.randint(len(cand),size=9000)]
    for k in range(4): q=pk[k::4]; reg('far',many('tforest',TR[(0,3,1,0)[k]],np.concatenate([c_[q],rs.rand(len(q),1)*6.3,rs.uniform(3.0,7.5,(len(q),1))],1).tolist()))
    hp=T0+np.array([3.3,-3.95,3.55])*TS; reg('far',many('palmcity',HO[1],[(hp[0]+rs.normal(0,14),hp[1]+rs.normal(0,16),hp[2]-2,rs.rand()*.8,rs.uniform(1.6,3.4)*(1+1.2*(rs.rand()<.12))) for _ in range(330)]))
    b=B()
    for i in range(9): a=(i-4)*.40; h=[1.0,1.5,1.2,2.0,2.7,1.8,1.35,1.6,.8][i]; x,y,z=.80*math.sin(a),-1.25+.35*(1-math.cos(a)),8.72-.15*abs(math.sin(a)); p=T0+np.array([x,y,z])*TS; w=8.; n6=6; vv=[(p[0]+rr*math.cos(j*math.pi/3)+math.sin(a)*zz_*.35,p[1]+rr*math.sin(j*math.pi/3),p[2]+zz_) for rr,zz_ in((w*.8,-14),(w,h*20),(w*.8,h*42),(.3,h*58)) for j in range(6)]; b.add(vv,[(l*6+j,l*6+(j+1)%6,(l+1)*6+(j+1)%6,(l+1)*6+j) for l in range(3) for j in range(6)],0)
    reg('far',b.make('crown',[pbr('#6fe6ff',None,rough=.05,coat=1,em=1.1,emc='#58d8ff',rnd=.1)],0))
    EY=[T0+np.array([q*.36,-2.30,7.92])*TS for q in(-1,1)]; np.save(OUT+'/eyes.npy',np.array(EY))
    # range behind range
    for i,(y0,hh,s) in enumerate(((1250,260,21),(1700,430,22),(2300,640,23))):
        r=ngrid(s,300,7,True); xx,yy=np.meshgrid(np.linspace(-1700,1700,300),np.linspace(y0-160,y0+320,300)); Z_=-160+hh*r**1.4*ss(yy,y0-160,y0+40)*(1-.55*np.exp(-((xx-40)/330)**2)); reg('far',grid('range',xx,yy,Z_,pbr('#6d6a9a','plaster',.004,1.0,moss='#d5e4ff',rnd=0)))
# ---------------- floating islands, nearer, and thousands further off
if LAY in('near','far'):
    IS=[]
    for k in range(4):
        n=90; v=[];f=[]; prof=[(0,.9),(.3,.95),(.55,.75),(.75,.45),(.90,.18),(1.0,0),(.97,-.35),(.84,-.75),(.68,-1.2),(.50,-1.8),(.34,-2.5),(.20,-3.3),(.08,-4.0),(0,-4.4)]
        for r,z in prof:
            for i in range(n): a=2*math.pi*i/n; q=1+.34*fb(math.cos(a)*1.3+k*9,math.sin(a)*1.3,z*.3)+(.16*fb(math.cos(a)*5+k*5,math.sin(a)*5,z*2.2) if z<0 else 0); v.append((r*q*10*math.cos(a),r*q*10*math.sin(a),z*(2.6 if z>0 else 5.2)*(1+.35*fb(math.cos(a)*2,math.sin(a)*2+k,z))))
        f=[(j*n+(i+1)%n,j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n) for j in range(len(prof)-1) for i in range(n)]; IS.append(obj('isl',v,[q[::-1] for q in f],pbr('#75698f','plaster',.09,1.0,moss='#2a9a78',rnd=.15),smooth=True))
if LAY=='far': 
    for k in range(4): P=[(rs.choice([-1,1])*rs.uniform(150,900),rs.uniform(620,2000),rs.uniform(40,620),rs.rand()*6,rs.uniform(.8,6.5)) for _ in range(46)]; reg('far',many('farisl',IS[k],P))
if LAY=='near':
    src2=src[src.index("b=B(); n=10; m_=6"):src.index("FL=[]; SEA=-26.0")]; exec(src2); FL=[]
    lt=[]
    for c in('#35e0b4','#ff8fd8'):
        b=B(); b.drum((0,0,-.5),[(.55,0),(.34,2),(.28,5)],0,8)
        for i in range(26): a=i*2.4; r=.3+.17*i**.9; b.box((r*math.cos(a),r*math.sin(a),3.9+1.6*math.sin(i*1.3)+.09*(26-i)),(1.7-.03*i,1.7-.03*i,1.15),1,rz=a,top=.8)
        lt.append(b.make('tree',[pbr('#4b3a52','door',.6,.8),pbr(c,'plaster',.5,.8,em=.30,emc=c,rnd=.3)],.10))
    b=B(); w=3.4; b.box((0,0,-1),(3.4,3.6,4.2),0); b.gable((0,0,3.2),5,5,3,1,sk=.4); [b.box((q*.9,-1.85,z),(.6,.1,.8),2) for q in(-1,1) for z in(.4,1.9)]; b.box((0,-1.85,-.0),(.8,.12,1.6),1); hs=b.make('h',[pbr('#b8a48c','plaster',.3,.5,rnd=.2),pbr('#6a3f8a','tile',.8,.7,rnd=.3),glow('#ffb45a',12)],.04)
    for i,(x,y,z,s,wf) in enumerate(((-46,150,34,2.3,1),(60,205,62,3.0,1),(-78,260,86,2.6,1),(34,120,-12,1.0,0),(96,150,4,1.7,1),(-30,330,120,2.2,0),(-104,170,-16,1.6,0))):
        e=bpy.data.objects.new('E',None); COL.objects.link(e); e.location=(x,y,z); o=bpy.data.objects.new('isl',IS[i%4].data); COL.objects.link(o); o.parent=e; o.scale=(s,)*3; o.rotation_euler[2]=i*1.3; A=[o]
        for q in(-1,1): A.append(inst('chain',chain,[(q*5.0*s,0,-9*s-k*2.61*s*.42,0,s*.42) for k in range(int((z+95-9*s)/(2.61*s*.42))+1)],e))
        A.append(inst('it',lt[i%2],[(r*math.cos(a),r*math.sin(a),2.2*s*(1-(r/(9.4*s))**2)*.8,a,rs.uniform(.35,.95)*s*.6) for r,a in((9*s*rs.rand()**.5,rs.rand()*6.3) for _ in range(34))],e)); A.append(inst('ih',hs,[(r*math.cos(a),r*math.sin(a)-2*s,2.0*s*(1-(r/(9*s))**2),rs.uniform(-.5,.5),.30*s) for r,a in((5.5*s*rs.rand()**.5,rs.rand()*6.3) for _ in range(11))],e))
        if wf: A.append(fall(e,1.5*s,-9.0*s,-100-z,.8*s,2.6*s))
        reg('near',e,*A)
    for q in FL: q.inputs['Scale'].default_value=(.9,.9,.05)
    for k in range(4): reg('near',inst('bits',IS[k],[(rs.uniform(-110,110),rs.uniform(90,320),rs.uniform(-40,150),rs.rand()*6,rs.uniform(.03,.22)) for _ in range(40)]))
# ---------------- the edge he is standing on
if LAY=='fg':
    n=260; xx,yy=np.meshgrid(np.linspace(-34,34,n),np.linspace(-14,40,n)); h=ngrid(31,n,6); h2=ngrid(33,n,7,True); edge=19.5+5*np.sin(xx*.16+.6)+3*np.sin(xx*.41)-.018*xx**2; e_=np.maximum(0,yy-edge); Z_=1.6*h+.30*np.exp(-((xx-1.2)/4)**2)*0-(e_*2.4+e_**2*.9)-2.2*h2*np.clip(e_,0,1.2); g=grid('edge',xx,yy,np.maximum(Z_,-60),pbr('#77708c','plaster',.16,1.0,moss='#2b9c74',rnd=0)); reg('fg',g)
    def ez_(x,y): return float(map_coordinates(Z_,[[(y+14)/54*(n-1)],[(x+34)/68*(n-1)]],order=1)[0])
    inside=lambda x,y: y<19.5+5*math.sin(x*.16+.6)+3*math.sin(x*.41)-.018*x*x-.5
    def tuft(c,e): 
        b=B(); [b.box((.16*math.cos(i*1.7),.16*math.sin(i*1.7),0),(.06,.04,.7+.4*(i%3)),0,top=.12,rz=i,shear=(.10+.22*math.cos(i*1.7),.2*math.sin(i*1.7))) for i in range(8)]; return b.make('gr',[pbr(c,None,rough=.6,em=e,rnd=.4)],0)
    P=[(rs.uniform(-33,33),rs.uniform(-6,30)) for _ in range(30000)]; P=[(x,y,ez_(x,y)-.03,rs.rand()*6.3,rs.uniform(.5,1.25)*(1 if abs(x-1.4)>2 else .45)) for x,y in P if inside(x,y)]; [reg('fg',inst('grass',tuft(c,.03),P[k::3])) for k,c in enumerate(('#2fae84','#1f8f86','#6fbf63'))]
    for c in('#ff7fc4','#ffd45e','#8f8bff'): b=B(); b.box((0,0,0),(.03,.03,.7),0); [b.box((.10*math.cos(i*1.26),.10*math.sin(i*1.26),.68),(.13,.13,.05),1,rz=i) for i in range(5)]; q=b.make('fl',[pbr('#2fae84'),pbr(c,None,em=.35,emc=c,rnd=.2)],0); reg('fg',inst('flowers',q,[(x,y,z,a,rs.uniform(.8,1.5)) for x,y,z,a,_ in [P[i] for i in rs.randint(len(P),size=520)] if abs(x-1.4)>1.6]))
    C=[]
    for c,e in(('#1690c8','#38d8ff'),('#7a35e0','#b476ff')):
        b=B()
        for i in range(8): a=i*.9; h_=[4.4,3.0,2.4,1.9,2.7,1.4,1.1,1.7][i]; r=0 if i==0 else .55+.10*i; x,y=r*math.cos(a),r*math.sin(a); w=.34*h_**.5; vv=[(x+rr*math.cos(j*math.pi/3)+x*z/h_*1.1,y+rr*math.sin(j*math.pi/3)+y*z/h_*1.1,z-.3) for rr,z in((w*.72,0),(w,h_*.22),(w*.86,h_*.72),(.02,h_)) for j in range(6)]; b.add(vv,[(l*6+j,l*6+(j+1)%6,(l+1)*6+(j+1)%6,(l+1)*6+j) for l in range(3) for j in range(6)],0)
        m=bpy.data.materials.new('cr'); m.use_nodes=True; q=m.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=lin(c); q.inputs['Roughness'].default_value=.04; q.inputs['Transmission Weight'].default_value=.75; q.inputs['IOR'].default_value=1.6; q.inputs['Emission Color'].default_value=lin(e); q.inputs['Emission Strength'].default_value=.30; vn=m.node_tree.nodes.new('ShaderNodeTexVoronoi'); vn.inputs['Scale'].default_value=2.6; bu=m.node_tree.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; m.node_tree.links.new(vn.outputs[0],bu.inputs['Height']); m.node_tree.links.new(bu.outputs[0],q.inputs['Normal']); C.append(b.make('crystal',[m],0))
    reg('fg',inst('cr0',C[0],[(-8.2,3.5,ez_(-8.2,3.5),.5,1.5),(9.6,9.5,ez_(9.6,9.5),1.6,1.2),(-12,14,ez_(-12,14),2,1.0),(6.1,16.2,ez_(6.1,16.2),2,.5)])); reg('fg',inst('cr1',C[1],[(8.4,1.8,ez_(8.4,1.8),2.2,1.7),(-9.6,9.2,ez_(-9.6,9.2),1,1.2),(13.5,14,ez_(13.5,14),1,1.5),(-5.4,16.6,ez_(-5.4,16.6),3,.45)]))
    import kit; from kit import *; import cast,outfit,char2; kit.USE_FOG=False; k_=set(bpy.data.objects); r=outfit.plain('k301','#e8bd98','#e0ac1c','#31435f','#2a1a12','kd_calm',.50,'#9c7612'); outfit.hoodie(r); r['root'].location=(1.4,17.2,ez_(1.4,17.2)); r['root'].rotation_euler=(0,0,math.pi+.12); r['neck'].rotation_euler=(math.radians(-12),0,0); r['armL'].rotation_euler=(0,-.10,0); r['armR'].rotation_euler=(0,.10,0); kit.elbows(); kit.draw_limbs(); char2.upgrade([r]); reg('fg',*[o for o in bpy.data.objects if o not in k_])
    b=B(); b.box((0,0,-.3),(.5,.5,.6),0); b.drum((0,0,.2),[(.09,0),(.06,4.2)],1,8); b.box((.42,0,4.2),(1.0,.10,.10),1); b.drum((.82,0,3.35),[(.18,0),(.25,.1),(.25,.55),(.10,.72)],2,8); la_=b.make('lamp',[pbr('#8f88a0','stone',.35,.5),pbr('#2c2636'),glow('#ffb35a',30)],.02); la_.location=(-2.6,15.2,ez_(-2.6,15.2)); reg('fg',la_); l=light=bpy.data.lights.new('l','POINT'); l.energy=420; l.color=lin('#ff9f4a')[:3]; l.shadow_soft_size=.25; o=bpy.data.objects.new('l',l); COL.objects.link(o); o.location=(-1.78,15.2,ez_(-2.6,15.2)+3.6)
# ---------------- sky
sk=src[src.index("w=bpy.data.worlds.new('w')"):src.index("moon((-150,900,360)")]; exec(sk)
MO=[]; _m=moon
moon((-820,3600,1900),330,'#d6e8ff',1.7); moon((560,3700,1500),130,'#ffb8a2',1.6); moon((1180,3900,2650),420,'#9a86ea',.95,[(1.35,1.70,'#d9b8ff',.55),(1.78,2.02,'#8fd0ff',.4)]); SKY=[o for o in bpy.data.objects if o.name.split('.')[0] in('moon','ring')]
for nm_,e_,c,dv,an in(('sun',3.4,(.70,.82,1),(.42,.55,-.60),.03),('back',2.6,(1,.62,.42),(-.55,-.75,-.32),.06),('fil',.9,(1,.5,.8),(-.8,.3,-.25),.2)): l=bpy.data.lights.new(nm_,'SUN'); l.energy=e_; l.color=c; l.angle=an; o=bpy.data.objects.new(nm_,l); COL.objects.link(o); o.rotation_euler=V3(dv).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',c); COL.objects.link(cam); S.camera=cam; c.clip_end=9000; c.sensor_fit='VERTICAL'; c.angle=math.radians(66); cam.location=(0,-3.5,7.2); cam.rotation_euler=(V3((0,60,14.5))-cam.location).to_track_quat('-Z','Y').to_euler()
keep=set(G.get(LAY,[]))
for o in S.objects:
    if o.type in('MESH','EMPTY') and o not in keep and o.parent not in keep: 
        if o in SKY: o.visible_camera=(LAY=='sky'); o.visible_shadow=False; o.visible_diffuse=False
        elif LAY=='mid' and o in G.get('far',[]): o.visible_camera=False   # still there for the lake to reflect
        elif o.location[2]>-800 or o.name.startswith(('isl',)): o.hide_render=o.location[2]<=-800 or LAY=='sky' or o.type=='MESH' and o not in keep and not any(m.type=='NODES' for m in o.modifiers) and o.location[2]>-800
S.render.engine='CYCLES'; y=S.cycles; y.device='CPU'; y.samples=SP; y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.max_bounces=5; y.diffuse_bounces=2; y.glossy_bounces=3; y.transmission_bounces=5; y.sample_clamp_indirect=4; y.use_light_tree=True
try: y.denoiser='OPENIMAGEDENOISE'
except Exception as e: print('F dn',e)
S.render.film_transparent=LAY!='sky'; S.render.resolution_x,S.render.resolution_y=W,W*16//9; S.render.resolution_percentage=100; S.render.use_persistent_data=False; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.45; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
print('F vis',LAY,[(o.name,o.hide_render,tuple(round(x,1) for x in o.dimensions)) for o in S.objects if o in keep][:9],tuple(cam.location),S.camera.name)
S.render.filepath=f'{OUT}/{LAY}.png'; t0=time.time(); print('F start',LAY,flush=True); bpy.ops.render.render(write_still=True); print('F took',LAY,round(time.time()-t0,1),flush=True)
if LAY=='far':
    from bpy_extras.object_utils import world_to_camera_view as wc; print('F eyes',[tuple(round(q,4) for q in wc(S,cam,V3(tuple(e)))) for e in EY])
