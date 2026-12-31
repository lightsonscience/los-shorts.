"""The man who calls the names, second try. No outlines, no cartoon eyes. A block head with a face pulled over it: sockets that go in, small dead eyes, a mouth stretched past where a mouth stops."""
import numpy as np,cv2,math,os,bpy
from mathutils import Vector as Vec
from mathutils.bvhtree import BVHTree
import kit
from kit import lin,mesh,empty,box
from wax import wm,Wax
HERE=os.path.dirname(os.path.abspath(__file__))
X0,X1,Z0,Z1=-.56,.56,.04,1.20; NX,NZ=1800,1864
EYE=((-.232,.735,.082,.047,-.05),(.246,.690,.078,.052,.10))   # one lower, a little too far apart
def st(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(seed,s,o=4):
    R=np.random.RandomState(seed); z=np.zeros((NZ,NX),np.float32); a=1
    for i in range(o): k=int(s*2**i)+2; z+=a*cv2.resize(R.randn(k,k).astype(np.float32),(NX,NZ),interpolation=cv2.INTER_CUBIC); a*=.5
    return z/1.6
def paint(open_=1.0):
    x,z=np.meshgrid(np.linspace(X0,X1,NX),np.linspace(Z1,Z0,NZ)); x=x.astype(np.float32); z=z.astype(np.float32); C=np.ones((NZ,NX,3),np.float32)*np.array([.60,.52,.44],np.float32); H=np.zeros((NZ,NX),np.float32); G=np.full((NZ,NX),.40,np.float32)
    def mul(m,c): 
        nonlocal C; C=C*(1-m[...,None])+C*np.array(c,np.float32)*m[...,None]
    def put(m,c):
        nonlocal C; C=C*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
    mul(np.clip(nz(1,5)*.5+.3,0,1)*.5,(.82,.80,.86)); mul(np.clip(nz(2,9)-.2,0,1)*.45,(.95,.72,.66)); mul(st(z,.55,.05)*.35,(.75,.70,.72))
    v=np.abs(nz(5,6,3)); mul((1-st(v,0,.05))*.30*st(nz(6,3,2),.0,.8),(.62,.64,.86))    # veins under it
    H+=.030*np.exp(-((z-.86)/.07)**2)*np.exp(-(x/.42)**4)                                 # brow shelf
    for ex,ez,w,h,rt in EYE:
        c,s=math.cos(rt),math.sin(rt); u=((x-ex)*c+(z-ez)*s); q=(-(x-ex)*s+(z-ez)*c); d=np.hypot(u/.150,(q-.005)/.128); sk=np.exp(-d**2.6*1.1); H-=.105*sk; mul(np.clip(sk*1.15,0,1),(.24,.17,.17)); mul(np.exp(-((d-1.0)/.22)**2)*.35,(.72,.52,.55)); H+=.022*np.exp(-((q+.155)/.045)**2)*np.exp(-(u/.13)**2)
        for k in range(5): mul(np.exp(-((q+.075+.020*k+.05*(u/.12)**2)/.0035)**2)*np.exp(-(u/.10)**4)*.45,(.35,.25,.25)); H-=.004*np.exp(-((q+.075+.020*k+.05*(u/.12)**2)/.005)**2)*np.exp(-(u/.10)**4)
        up=h*np.sqrt(np.clip(1-(u/w)**2,0,1))*.86; lo=-h*np.clip(1-(u/w)**2,0,1)**.8; ins=st(up-q,0,.0035)*st(q-lo,0,.0035)*(np.abs(u)<w); r=np.hypot(u-.020,q-.008); ball=np.sqrt(np.clip(1-(u/w)**2*.55-(q/h)**2*.35,0,1)); H=np.where(ins>.5,-.082+.030*ball,H)
        eye=np.stack([.56-.10*(1-ball),.53-.15*(1-ball),.46-.15*(1-ball)],-1); red=np.clip(1-np.abs(nz(8+int(ex>0),26,2))/.16,0,1)*st(r,.03,.075)*.55; eye*=1-red[...,None]*np.array([.15,.62,.62]); ir=1-st(r,.0285,.0325); eye=eye*(1-ir[...,None])+np.stack([.34-.10*st(r,.012,.03)]*3,-1)*ir[...,None]*np.array([1,1,.96]); pu=1-st(r,.0075,.0095); eye*=1-pu[...,None]*.97; sh=st(up-q,.022,0)*.75; eye*=1-sh[...,None]
        C=C*(1-ins[...,None])+eye*ins[...,None]; G=np.where(ins>.5,.55,G); e=np.exp(-((q-up)/.006)**2)*(np.abs(u)<w*1.02); mul(e*.8,(.20,.10,.10)); e=np.exp(-((q-lo+.004)/.006)**2)*(np.abs(u)<w); C=C*(1-e[...,None]*.7)+np.array([.36,.13,.12])*e[...,None]*.7
    # mouth
    a=np.abs(x); W=.500; zm=.262+.26*(a/W)**2*.62+.115*(a/W)**6; hh=(.050*open_)*np.clip(1-(a/W)**3.4,0,1)**.62; q=z-zm-.004*np.sin(x*23); ins=st(hh-np.abs(q),0,.003)*(a<W); H-=.055*np.exp(-((np.abs(q)-hh)/.030)**2)*0; H+=.016*np.exp(-((np.abs(q)-hh-.012)/.012)**2)*st(W+.03-a,0,.08)
    mul(np.exp(-((np.abs(q)-hh)/.020)**2)*st(W+.02-a,0,.05)*.65,(.62,.34,.34))
    for k,(o_,am) in enumerate(((.040,.75),(.074,.5),(.108,.3))):  # skin that has been pulled aside
        sx=np.sign(x); cx=W-.012+o_*.55; cr=np.exp(-((a-cx-.35*(z-zm)*((z-zm)>0)+.9*(z-zm)*((z-zm)<0)*-.5)/.0065)**2)*np.exp(-((z-.52)/.13)**2)*(a<.555); mul(cr*am,(.38,.27,.27)); H-=.010*cr*am
    tw=.0235; i=np.floor(x/tw); fx=(x/tw-i-.5)*2; md=.0035*np.sin(i*0)+zm; up_=(q>.0022); gum=st(np.abs(q),hh*.70,hh*.92); te=st(1-np.abs(fx)**5,.0,.35)*ins; ty=np.clip(np.abs(q)/(hh+1e-6),0,1); dk=np.exp(-(q/.0032)**2); tooth=np.stack([.62-.10*ty,.56-.13*ty,.40-.12*ty],-1)*(.72+.28*np.sqrt(np.clip(1-fx**2*.85,0,1)))[...,None]; tooth*=(1-.55*st(a,.20,.48))[...,None]
    T=np.ones_like(C)*np.array([.028,.010,.010],np.float32); T=T*(1-te[...,None])+tooth*te[...,None]; T=T*(1-gum[...,None]*.92)+np.array([.17,.045,.05])*gum[...,None]*.92; T*=(1-.93*dk)[...,None]; T*=(1-.60*st(q,hh*.2,hh))[...,None]
    C=C*(1-ins[...,None])+T*ins[...,None]; H=np.where(ins>.5,-.020+.016*te*np.sqrt(np.clip(1-fx**2,0,1))*(1-gum)-.02*dk,H); G=np.where(ins>.5,.22,G)
    # the edge of the face: it was put on
    ed=np.minimum(np.minimum((.512-a)*1.0,(z-.075)),1.150-z+.05*x)+.006*nz(12,7,3)*.6; se=np.exp(-(ed/.0045)**2); mul(se*.92,(.12,.07,.07)); H-=.018*se; H+=.010*st(ed,0,.02); mul(np.exp(-(ed/.030)**2)*.5,(.66,.48,.48))
    dr=np.exp(-((x-.255-.012*np.sin(z*30))/.0045)**2)*st(z,.42,.50)*st(.655-z,0,.02)*.75; mul(dr,(.30,.12,.12))                # one thin line that ran from the low eye
    C*=(1+.035*nz(20,60,2))[...,None]; G=np.clip(G+.07*nz(21,20,3),.12,.9); os.makedirs(HERE+'/pbr',exist_ok=True); cv2.imwrite(HERE+'/pbr/wax_c.png',(np.clip(C,0,1)[...,::-1]*255).astype(np.uint8)); cv2.imwrite(HERE+'/pbr/wax_r.png',(np.clip(G,0,1)*255).astype(np.uint8)); f=nz(22,120,2)*.0011+nz(23,30,2)*.0010; cv2.imwrite(HERE+'/pbr/wax_h.png',(np.clip((H+f)*3+.5,0,1)*65535).astype(np.uint16)); return H
class Man(Wax):
    def __init__(o,r):
        o.r=r; N=r['neck']; h=r['head']; W=o.W=wm('wax','#9a8a79',.42,.10,.15); S_=wm('seam','#1c0f0d',.9)
        h.data.materials[0]=W
        for q in N.children_recursive:
            if q.type=='MESH' and any(k in q.name for k in('_ear','_nk')): q.data.materials[0]=W
        bpy.context.view_layer.update(); e=h.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); M=N.matrix_world.inverted()@h.matrix_world; bv=BVHTree.FromPolygons([M@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear(); o.bv=bv
        H=paint(); F=o.F=empty('mask',N); nx,nz_=230,240; v=[];uv=[]
        for j in range(nz_+1):
            for i in range(nx+1):
                u,w=i/nx,j/nz_; x=X0+(X1-X0)*u; z=Z0+(Z1-Z0)*w; g=bv.ray_cast(Vec((x,-4,z)),Vec((0,1,0))); p=g[0] if g[0] else bv.find_nearest(Vec((x,-.4,z)))[0]; n=g[1] if g[0] else Vec((0,-1,0)); ed=min(.545-abs(x),z-.06,1.18-z); k=max(0,min(1,ed/.05)); d=float(H[min(NZ-1,int((1-w)*(NZ-1))),min(NX-1,int(u*(NX-1)))]); q=Vec(p)+n*(.018*k-.02*(1-k))+Vec((0,-1,0))*d*k; v.append(tuple(q)); uv.append((u,w))
        f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz_) for i in range(nx)]
        m=wm('face',"#ffffff",.4,.12,.12); nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']
        def im(k,cs): t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/pbr/wax_{k}.png',check_existing=True); t.image.colorspace_settings.name=cs; t.interpolation='Cubic'; t.extension='EXTEND'; return t.outputs[0]
        L(im('c','sRGB'),b.inputs['Base Color']); L(im('r','Non-Color'),b.inputs['Roughness']); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.10; L(im('h','Non-Color'),bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
        o.face=mesh('wface',v,f,m,F,bev=0); l=o.face.data.uv_layers.new(name='uv'); [l.data[k].__setattr__('uv',uv[q.vertex_index]) for k,q in enumerate(o.face.data.loops)]
        N.location[2]+=.34; kit.lathe('wneck',[(.36,-.66),(.29,-.30),(.28,-.05),(.32,.16)],W,N,k=30); [kit.lathe('wcrease',[(.300,z-.012),(.284,z),(.300,z+.012)],S_,N,k=30) for z in(-.34,-.22,-.12)]
        for k,s in(('L',-1),('R',1)):
            E_=r['elb'+k]; hd=[c for c in E_.children if '_hd' in c.name][0]; hd.data.materials[0]=W; z0=hd.location[2]; r['arm'+k].scale[2]=1.13
            for i in range(4):
                p=empty('fg',E_,((-.195+.13*i),0,z0-.20),(math.radians(4+3*i),0,0))
                for j in range(4): L_=(.20,.18,.16,.15)[j]; box('wfg',(.112-.010*j,.125-.010*j,L_),W,p,(0,0,-L_/2),bev=.03,seg=4); p=empty('fg',p,(0,0,-L_+.012),(math.radians((-7,13,16,12)[j]),0,0))
            p=empty('fg',E_,(-s*.29,-.05,z0+.02),(0,math.radians(s*20),0)); [box('wfg',(.12,.13,.19),W,p,(0,0,-.10-.17*j),bev=.03,seg=4) for j in range(2)]
if __name__=='__main__': paint()
