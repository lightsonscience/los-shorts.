"""flies a camera through the five depths of the vista. python3 fly.py out.mp4 [frame numbers for stills]"""
import cv2,numpy as np,subprocess as sp,sys,math
D='/tmp/w2/'; W,H=1080,1920; FPS=24; DUR=10.0; N=int(DUR*FPS); cv2.setNumThreads(2)
def rd(l): a=cv2.imread(D+l+'.png',cv2.IMREAD_UNCHANGED); a=(a/257).astype(np.uint8) if a.dtype==np.uint16 else a; return a
L={l:rd(l) for l in('sky','far','mid','near','fg')}; LH,LW=L['fg'].shape[:2]
EY=eval([q for q in open('/tmp/w2.log') if q.startswith('F eyes')][-1][7:])
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def premul(a): 
    if a.shape[2]==3: return a.astype(np.float32)/255,None
    al=a[...,3:].astype(np.float32)/255; return a[...,:3].astype(np.float32)/255*al,al
P={k:premul(v) for k,v in L.items()}
_p,_a=P['fg']; _h=(_p.min(2)>.80); _h[:, :]&=True; _p[_h]=np.array([.42,.74,1.05],np.float32)   # lamp glass is warm
_p,_a=P['mid']; _h=(_p.min(2)>.72); _p[_h]=np.array([1.05,.95,.40],np.float32)
R=np.random.RandomState(4); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); cy0,cx0=LH/2,LW/2
DEP=dict(sky=1e6,far=1000.,mid=420.,near=175.,fg=21.)       # metres from the lens
F0=LH/2/math.tan(math.radians(33))
def cam(t):
    u=ss(t/DUR,0,1)*.6+.4*t/DUR; z=-.2+3.4*u; x=1.5*math.sin(u*1.7)-.2; y=-.12+.98*u; f=1.03+.10*ss(t,6.0,10); return x,y,z,f,(-1.6+2.6*u)*math.pi/180
def affine(l,t):
    x,y,z,f,ro=cam(t); d=DEP[l]; s=d/(d-z)*f if d<1e5 else f*(1+.01*t/DUR); s*=W/ (LW*.90); px=-x/d*F0*s; py=y/d*F0*s; c,s_=math.cos(ro)*s,math.sin(ro)*s; sh=[0,40][l=='fg']*0; return np.float32([[c,-s_,W/2+px-c*cx0+s_*cy0],[s_,c,H/2+py-s_*cx0-c*cy0+sh]])
def warp(l,t,dx=None):
    M=affine(l,t); p,a=P[l]
    if dx is None: q=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if a is None or l=='fg' else cv2.BORDER_CONSTANT); return q,(None if a is None else cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if l=='fg' else cv2.BORDER_CONSTANT))
    I=cv2.invertAffineTransform(M); mx=I[0,0]*xx+I[0,1]*yy+I[0,2]; my=I[1,0]*xx+I[1,1]*yy+I[1,2]; ex,ey=dx(mx,my,t); bm=cv2.BORDER_REPLICATE if l=='fg' else cv2.BORDER_CONSTANT; return cv2.remap(p,mx+ex,my+ey,cv2.INTER_LINEAR,borderMode=bm),cv2.remap(a,mx+ex,my+ey,cv2.INTER_LINEAR,borderMode=bm)
K=LW/1188.
def grass(mx,my,t): # wind goes over the field in waves. the boy and the lamp hold still
    k=ss(my,LH*.76,LH*.99); g=np.sin(mx*.012/K-t*2.6+my*.004)+.5*np.sin(mx*.031/K-t*3.9+1); hold=1-np.exp(-(((mx-KID[0])/(95*K))**2+((my-KID[1])/(190*K))**2)**2)-np.exp(-(((mx-LAMP[0])/(60*K))**2)**2)*(my<LAMP[1]); return 7*K*k*g*np.clip(hold,0,1),1.5*K*k*g*0
def flow(mx,my,t): return 0*mx,0*my
def nz(seed,w=270,h=480,o=5,sx=3,sy=5):
    r=np.random.RandomState(seed); z=np.zeros((h,w*2),np.float32); a=1
    for i in range(o): q=r.rand(sy*2**i+1,sx*2**(i+1)).astype(np.float32); q=np.hstack([q,q[:,:1]]); z+=a*cv2.resize(q,(w*2,h),interpolation=cv2.INTER_CUBIC); a*=.55
    z-=z.min(); return z/z.max()
FG1,FG2,FG3=nz(1),nz(2,sy=7),nz(3,sx=2,sy=9)
def mist(n,sp_,t): o=int(t*sp_)%270; fr=t*sp_-int(t*sp_); a=n[:,o:o+270]*(1-fr)+n[:,(o+1):(o+1)+270]*fr if o+271<=540 else n[:,o:o+270]; return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
fl=np.argwhere(np.abs(L['fg'][...,3].astype(int)-255)<1); 
KID=(LW*.585,LH*.80); LAMP=(LW*.32,LH*.86)
lan=[(R.uniform(-1.3,1.3),R.uniform(-1.4,1.0),R.uniform(60,420),R.uniform(.02,.06),R.rand()*6) for _ in range(75)]; pet=[(R.uniform(-1.2,1.2),R.uniform(-1.2,1.2),R.uniform(5,26),R.rand()*6,R.uniform(.5,1.3)) for _ in range(85)]; orb=[(R.uniform(-1.1,1.1),R.uniform(.25,1.05),R.uniform(7,20),R.rand()*6,R.uniform(.4,1.2)) for _ in range(46)]
def dot(o,x,y,r,c,a):
    r_=int(r*3.2)+2; x0,y0=int(x)-r_,int(y)-r_; x1,y1=x0+2*r_+1,y0+2*r_+1
    if x1<=0 or y1<=0 or x0>=W or y0>=H: return
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1); gy,gx=np.mgrid[Y0:Y1,X0:X1]; d2=(gx-x)**2+(gy-y)**2; g=np.exp(-d2/(r*r*.42))+.30*np.exp(-d2/(r*r*2.6)); o[Y0:Y1,X0:X1]+=(g*a)[...,None]*np.array(c,np.float32)
def pr(px,py,d,t): x,y,z,f,ro=cam(t); s=f/(d-z)*d; X=px*W*.5*s-x/(d-z)*F0*f; Y=py*H*.5*s+y/(d-z)*F0*f; return W/2+X,H/2+Y,s
def eyes(o,t):
    k=ss(t,7.55,8.25); 
    if k<=0: return o
    M=affine('far',t); lx=.5+.5*0
    for i,(u,v,_) in enumerate(EY):
        kk=k if i==0 else ss(t,8.05,8.75)                       # one, then the other
        x,y=M@np.array([u*LW,(1-v)*LH,1]); w=26*M[0,0]*K*1.0; h=w*.46*kk; r_=int(w*7); X0,Y0,X1,Y1=int(x-r_),int(y-r_),int(x+r_),int(y+r_)
        if kk<=0 or X0<0 or X1>W or Y0<0: continue
        gy,gx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); a=(gx-x)/w; b=(gy-y)/max(h,.5); m=ss(1-(a*a+np.abs(b)**1.6),0,.25); pu=1-ss(np.hypot((gx-x)/(w*.10),(gy-y)/(w*.40)),.8,1.15)*1.0; core=m[...,None]*np.array([.06,.36,.95],np.float32)*(1.25-.5*np.abs(a))[...,None]*(1-.95*pu)[...,None]; gl=np.exp(-((gx-x)**2+(gy-y)**2)/(w*w*5))[...,None]*np.array([.01,.09,.30],np.float32)*kk*.7; o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-m[...,None])+core+gl
    return o
VG=None
def frame(i):
    t=i/FPS; o,_=warp('sky',t); sh=.90+.22*np.sin(yy*.004+xx*.006+t*.9)*np.exp(-((yy/H-.2)/.25)**2); gm=np.clip(o[...,1]-np.maximum(o[...,2],o[...,0]*.75),0,1); o=o*(1+(sh-1)[...,None]*np.clip(gm*6,0,1)[...,None])
    c=np.clip(mist(FG3,5.5,t)-.46,0,1)*2.0*np.exp(-((yy/H-.36)/.13)**2); o=o*(1-(c*.55)[...,None])+(c*.55)[...,None]*np.array([.80,.58,.72],np.float32)
    def over(o,l,dx=None): p,a=warp(l,t,dx); a=a.reshape(H,W,1); return o*(1-a)+p
    o=over(o,'far'); o=eyes(o,t)
    m=np.clip(mist(FG1,9,t)-.38,0,1)*np.exp(-((yy/H-.60)/.085)**2)*1.25; o=o*(1-m[...,None])+m[...,None]*np.array([.80,.72,.50],np.float32)
    o=over(o,'mid'); m=np.clip(mist(FG2,14,t)-.42,0,1)*np.exp(-((yy/H-.665)/.06)**2)*.95; o=o*(1-m[...,None])+m[...,None]*np.array([.82,.80,.62],np.float32)
    for px,py,d,v,a in lan:
        if d>200: X,Y,s=pr(px+.02*math.sin(t*.7+a),py-v*t,d,t); dot(o,X,Y,900/d*1.5,(.16,.46,1.0),.85*(.85+.15*math.sin(t*5+a)))
    p,a=warp('near',t,lambda mx,my,t:(0*mx,2.2*K*math.sin(t*.6)*np.ones_like(my))); a=a.reshape(H,W,1); fa=(p.min(2)>.50*np.maximum(a[...,0],.01))&(a[...,0]>.5)&(p[...,1]>p[...,2]*1.02); st=.80+.42*np.sin(yy*.045/1.0-t*-17+3*np.sin(xx*.09))*.5+.12*np.sin(yy*.013+t*11+xx*.05); p=np.where(fa[...,None],p*st[...,None],p); o=o*(1-a)+p
    m=np.clip(mist(FG1[::-1],20,t)-.40,0,1)*np.exp(-((yy/H-.80)/.075)**2)*.8; o=o*(1-m[...,None])+m[...,None]*np.array([.80,.80,.62],np.float32)
    for px,py,d,v,a in lan:
        if d<=200: X,Y,s=pr(px+.03*math.sin(t*.7+a),py-v*1.6*t,d,t); dot(o,X,Y,900/d*1.35,(.16,.46,1.0),.95*(.85+.15*math.sin(t*5+a)))
    o=over(o,'fg',grass)
    for px,py,d,a,s_ in orb: X,Y,s=pr(px+.05*math.sin(t*s_+a),py+.03*math.sin(t*1.4*s_+a*2),d,t); dot(o,X,Y,46/d*1.6,(.75,1.0,.55),.75*(.5+.5*math.sin(t*2.2*s_+a)))
    for px,py,d,a,s_ in pet:
        X=((px+1.3+.13*t*s_)%2.6)-1.3; Y=((py+1.3+.075*t*s_+.03*math.sin(t*1.7+a))%2.6)-1.3; X,Y,s=pr(X,Y,d,t); r=62/d
        if 0<X<W and 0<Y<H: q=cv2.ellipse2Poly((int(X),int(Y)),(max(2,int(r*1.7)),max(1,int(r*(.35+.6*abs(math.sin(t*3*s_+a)))))),int((t*90*s_+a*57)%360),0,360,30); cv2.fillPoly(o,[q],(.80,.58,1.0),cv2.LINE_AA) if False else cv2.fillConvexPoly(o,q,(.78,.56,.98))
    # bloom, shafts, colour, lens
    s=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); br=np.clip(s.max(2)-.70,0,1)[...,None]*s*1.6; b=cv2.GaussianBlur(br,(0,0),5)*.55+cv2.GaussianBlur(br,(0,0),18)*.75+cv2.GaussianBlur(br,(0,0),46)*.6; o=o+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)
    sx_=(xx-(-.15*W))*.55+(yy+.05*H)*-.83; ry=np.clip(np.sin((xx*.80+yy*.36)*.0105+.6*math.sin(t*.25))*.5+.5*np.sin((xx*.80+yy*.36)*.023+1+t*.12),0,1)*ss(yy/H,.10,.45)*ss(1-yy/H,.12,.5)*.085; o+=ry[...,None]*np.array([.95,.80,.60],np.float32)
    dr=ss(t,7.3,9.2); g=o.mean(2,keepdims=True); o=g+(o-g)*(1.24-.50*dr); o=o*(1-.10*dr)*np.array([1+.05*dr,1.0,1-.10*dr],np.float32)
    v=np.clip(np.hypot((xx/W-.5)*1.1,(yy/H-.5)*1.0)-.34,0,1); o*=(1-(.75+.7*dr)*v**1.35)[...,None]; o=np.where(o>.80,.80+.20*np.tanh((o-.80)/.24),o); return (np.clip(o,0,1)*255+np.random.RandomState(i).normal(0,1.1,(H,W,1))).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>2: cv2.imwrite('/tmp/w.png',np.hstack([cv2.resize(frame(int(k)),(480,853),interpolation=cv2.INTER_AREA) for k in sys.argv[2:]])); sys.exit()
    from multiprocessing import Pool
    w=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','slow','-crf','15','-movflags','+faststart',sys.argv[1]],stdin=sp.PIPE)
    with Pool(2) as p:
        for f in p.imap(frame,range(N)): w.stdin.write(f.tobytes())
    w.stdin.close(); w.wait(); print('done')
