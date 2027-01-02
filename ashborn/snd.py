# score and effects for episode 1, all made here, laid under the voice
import numpy as np, scipy.signal as sg, json, sys, os
S=os.path.dirname(os.path.abspath(__file__));SR=48000;DUR=159.98;N=int(DUR*SR);rng=np.random.default_rng(4)
mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32)
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n<=0:return
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)*1.2
    b[i:i+n]+=(x[:n]*g).astype(np.float32)
T=lambda d:np.arange(int(d*SR))/SR
no=lambda d:rng.standard_normal(int(d*SR))
def bp(x,a,b,o=2):return sg.sosfilt(sg.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sg.sosfilt(sg.butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2):return sg.sosfilt(sg.butter(o,a,'high',fs=SR,output='sos'),x)
def env(d,a,r):
    t=T(d);return np.clip(t/a,0,1)**1.5*np.clip((d-t)/r,0,1)**1.3
nt=lambda m:440*2**((m-69)/12)
def saw(f,t,ph=0,vib=.004,vr=5):
    p=f*(t+vib/(2*np.pi*vr)*np.sin(2*np.pi*vr*t+ph))+ph;return 2*(p%1)-1
def choir(ms,d,a=.8,r=1.2,v='o'):
    F={'o':[(430,90,1),(820,110,.5),(2600,200,.10)],'a':[(740,120,1),(1180,140,.6),(2750,220,.16)],'u':[(320,70,1),(640,90,.25),(2400,200,.04)]}[v];t=T(d);out=np.zeros((len(t),2))
    for m in ms:
        for k in range(7):
            s=saw(nt(m)*(1+rng.normal(0,.0035)),t,rng.random()*6,.006+.003*rng.random(),4.6+rng.random()*1.2)+.10*rng.standard_normal(len(t));y=sum(g*bp(s,f-w,f+w,1) for f,w,g in F);p=rng.uniform(-.8,.8);out+=y[:,None]*[np.sqrt(.5*(1-p)),np.sqrt(.5*(1+p))]
    return out*env(d,a,r)[:,None]/len(ms)*.20
def strings(ms,d,a=.3,r=.6,cut=1900):
    t=T(d);out=np.zeros((len(t),2))
    for m in ms:
        for k in range(5):
            s=saw(nt(m)*(1+rng.normal(0,.0028)),t,rng.random()*6,.004,5.2+rng.random());p=rng.uniform(-.7,.7);out+=lp(s,cut,1)[:,None]*[np.sqrt(.5*(1-p)),np.sqrt(.5*(1+p))]
    return out*env(d,a,r)[:,None]/len(ms)*.055
def brass(ms,d,a=.08,r=.5):
    t=T(d);out=np.zeros(len(t))
    for m in ms:
        for k in range(3):
            s=saw(nt(m)*(1+rng.normal(0,.002)),t,rng.random()*6,.003);o=lp(s,500,2)+.7*bp(s,500,2200,1)*np.clip(t/.25,0,1)*np.exp(-t*.5);out+=o
    return np.tanh(out*env(d,a,r)/len(ms)*.55)*.22
def taiko(g=1,f=58):
    t=T(1.6);return (np.sin(2*np.pi*(f*t+26*(1-np.exp(-t*22))/22))*np.exp(-t*4.2)+.5*lp(no(1.6),900)*np.exp(-t*40))*.5*g
def bell(m,d=7,g=1):
    t=T(d);f=nt(m);return sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*q) for i,(r,a,q) in enumerate([(.5,.6,.5),(1,1,.7),(1.19,.6,.9),(1.5,.35,1.2),(2,.5,1.5),(2.74,.25,2.4),(3.76,.14,3.6)]))*.12*g*np.clip(t/.003,0,1)
def boom(d=4,f=34,g=1):
    t=T(d);return (np.tanh(2.2*np.sin(2*np.pi*(f*t+60*(1-np.exp(-t*9))/9))*np.exp(-t*1.5))*.7+.6*lp(no(d),240)*np.exp(-t*3))*g
def crash(d=3,lo=60,hi=3000,q=3):
    t=T(d);g=(rng.random(len(t))<30/SR*np.exp(-t*1.2)*30).astype(float);return bp(no(d),lo,hi,1)*np.exp(-t*q)*.9+bp(np.convolve(g,np.exp(-np.arange(1500)/200)*rng.standard_normal(1500))[:len(t)],120,2500,1)*np.exp(-t*1.4)*.8
def metal(g=1,base=2100,d=1.1):
    t=T(d);return (sum(a*np.sin(2*np.pi*base*r*t+i)*np.exp(-t*q) for i,(r,a,q) in enumerate([(1,.5,6),(1.48,.4,8),(2.13,.35,10),(2.9,.25,14),(3.7,.18,18),(.52,.3,7)]))*.28+hp(no(d),2500)*np.exp(-t*70)*.7)*g
def whoosh(d=.5,a=300,b=2600,g=1):
    n=int(d*SR);t=np.linspace(0,1,n);x=no(d);k=8;o=np.zeros(n)
    for i in range(k):
        c=a*(b/a)**(i/(k-1));o+=bp(x,c*.8,min(c*1.25,20000),1)*np.exp(-((t-.15-.6*i/(k-1))/.16)**2)
    return o*g*np.sin(np.pi*t)**.5
def roar(d=3,f=46,g=1,up=.25):
    t=T(d);x=np.cumsum(f*(1+up*np.sin(np.pi*np.clip(t/d,0,1)**.7)+.05*lp(no(d),14)*18+.0*t))/SR;s=2*(x%1)-1+.8*(2*((x*1.51)%1)-1)+.6*(2*((x*.5)%1)-1);s*=1+.7*lp(no(d),42)*9;y=bp(s,70,420,1)+.8*bp(s,500,1100,1)+.35*bp(s,1500,3200,1)+.35*bp(no(d),300,2600,1)*(1+.6*np.sin(2*np.pi*27*t));return np.tanh(y*1.5)*env(d,.14,d*.5)*.6*g
def growl(d,f=30,g=1):
    t=T(d);p=np.cumsum(f*(1+.08*lp(no(d),5)*40))/SR;e=np.exp(-((p%1))*7)*(.7+.5*rng.random(len(t)));return lp(bp(e*no(d),60,700,1)+.6*e-.1,600)*env(d,.4,.6)*g
def breath(d,g=1,c=380):return bp(no(d),c*.5,c*1.7,1)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**1.6*g
def step(g=1):
    t=T(.3);return (lp(no(.3),380)*np.exp(-t*26)*1.2+bp(no(.3),900,4200,1)*np.exp(-t*20)*.22)*g
def heart(g=1):
    x=np.zeros(int(.8*SR));t=T(.3)
    for o,a in((0,1),(.24,.7)):
        i=int(o*SR);x[i:i+len(t)]+=np.sin(2*np.pi*46*t)*np.exp(-t*15)*a*np.clip(t/.01,0,1)
    return x*g
D=38 # D2
def music():
    m=lambda *a:[D+x for x in a]
    put(mus,bell(50,8,1.3),0.02);put(mus,taiko(.9),0.02);put(mus,strings(m(-12,0),11.0,.15,.4,700),0,1.3);put(mus,choir(m(12,15,19),10.4,1.2,.5,'o'),.3,.8);put(mus,bell(50,7,.8),6.2)
    put(mus,strings(m(12,13),10.72-7,2.8,.05,2600),7,.9)
    put(mus,choir(m(0,7,12),12.5,1.6,1.6,'u'),12,.9);put(mus,strings(m(0,7,15),6,1.6,1.5,1200),12.2,.8);put(mus,strings(m(-4,8,12),6.4,1.4,1.5,1200),18,.8)
    # the march
    ch=[(0,7,12,15),(-4,8,12,15),(3,10,15,19),(-2,5,10,14)]
    for i in range(10):
        c=ch[i%4];t0=24.4+i*2.6;put(mus,strings(m(*c),3.1,.5,.8,1500),t0,1.0)
        if 1<i<7:put(mus,choir(m(c[0]+12,c[2]+12,c[3]+12),3.2,.8,1,'a'),t0,.9*(1.2 if i in(2,3) else .7))
        for b in range(4):put(mus,taiko(.34 if b else .6,54),t0+b*.65,.8)
        for b in range(8):put(mus,strings([D+12+c[b%4]],.3,.02,.18,2400),t0+b*.325,.55)
    put(mus,bell(50,7,.8),28.95)
    put(mus,strings(m(0,1),9.2,3,.8,900),50.0,1.1);put(mus,choir(m(0,6),8.6,4,.6,'u'),50.6,.9)
    # it stands
    put(mus,strings(m(-12,-11),3.2,1.6,.1,900),71.0,1.2)
    for t,c in((74.25,(0,7,12,15,19)),(76.25,(1,8,13,17,20)),(78.3,(-4,8,12,15,20))):put(mus,brass(m(*[x for x in c[:3]]),2.2),t,1.5);put(mus,choir(m(*[x+12 for x in c]),2.4,.12,.6,'a'),t,2.4);put(mus,strings(m(*c),2.2,.1,.3,3000),t,1.5);put(mus,bell(50,5,.9),t);put(mus,taiko(1.3,48),t)
    bt=60/132;t0=80.5;i=0
    while t0+i*bt/2<99.3:
        t=t0+i*bt/2;c=[(0,7,12,15),(1,8,13,16),(-2,5,10,13),(-4,3,8,12)][(i//16)%4]
        if not(81.05<t<81.28):
            put(mus,strings([D+12+c[[0,2,3,2,1,2,3,1][i%8]]],.22,.01,.12,3200),t,1.1);
            if i%8 in(0,3,6):put(mus,taiko(1.0,50),t,.9)
            if i%2==1:put(mus,taiko(.35,84),t,.8)
            if i%16==0:put(mus,brass(m(c[0],c[1],c[2]),1.7),t,1.4);put(mus,choir(m(*[x+12 for x in c]),3.6,.15,.5,'a'),t,2.0)
        i+=1
    put(mus,strings(m(12,13,19,20),1.85,1.5,.03,4200),99.4,1.6)
    put(mus,choir(m(0,12,19,24),6.4,1.2,1.4,'o'),106.7,1.5);put(mus,choir(m(-4,12,20,24),3.6,1,.8,'o'),109.8,1.5)
    put(mus,choir(m(0,7,12,15),5.0,1.6,1.6,'u'),115.6,1.5);put(mus,strings(m(-12,0),9.2,2,1.0,500),115.8,1.4);put(mus,choir(m(-2,5,10,17),5,1.2,1.2,'u'),120.2,1.5)
    for i,c in enumerate([(0,7,15),(-4,8,15),(-7,5,12),(-5,7,11)]):put(mus,strings(m(*[x+(12 if k else 0) for k,x in enumerate(c)]),4.3,1,1.3,1300),127.9+i*3.6,.95)
    put(mus,strings(m(0,1,6),7,2.5,.5,1000),143.6,1.2);put(mus,choir(m(0,1,6),6.0,2,.6,'u'),144.6,1.3);put(mus,strings(m(-12,0),5.2,.6,.4,500),150.4,1.2)
    put(mus,choir(m(0,7,12,13,19,24),4.3,2.6,.06,'a'),155.2,3.0);put(mus,brass(m(-12,0,7),4.3,2.5,.06),155.2,1.5);put(mus,strings(m(-12,0,12,13),4.3,2.5,.06,2600),155.2,1.5)
def crackle(d=.7,seed=0):
    r=np.random.default_rng(seed);n=int(d*SR);x=r.standard_normal(n);g=np.zeros(n);p=0
    while p<n:
        l=int(SR*r.uniform(.002,.014));g[p:p+l]=r.uniform(.3,1);p+=l+int(SR*r.exponential(.012+.05*p/n))
    t=np.arange(n)/SR;return (hp(x,1800)*.8+bp(x,300,900)*.7)*lp(g,1400)*np.exp(-t*4/d)
def caw(seed=0):
    r=np.random.default_rng(seed);d=r.uniform(.2,.32);t=np.arange(int(d*SR))/SR;f=r.uniform(560,720)*(1-.35*t/d);p=2*np.pi*np.cumsum(f)/SR
    return bp(np.tanh(3*np.sin(p+2*np.sin(p*.5)))+.5*r.standard_normal(len(t)),700,2600,1)*np.sin(np.pi*t/d)**.6
def effects():
    put(fx,bp(no(DUR),120,700,1)*(.5+.5*np.interp(T(DUR),np.linspace(0,DUR,70),rng.random(70)))*np.interp(T(DUR),[0,54,60,74,76,106,107,113,116,160],[1,1,.12,.05,1,1,.3,.3,.6,.8]),0,.016)
    def steps(a,b,p,g):
        t=a
        while t<b:put(fx,step(g*rng.uniform(.7,1.1)),t+rng.uniform(-.03,.03),1,rng.uniform(-.5,.5));t+=p
    steps(.1,7,.24,.40);steps(24.4,45,.26,.16);steps(45,59.5,.3,.14);put(fx,step(.9),.02);steps(89,91,.32,.5);steps(91,95.9,.17,.55);steps(96,97.1,.14,.6)
    put(fx,bp(no(1.8),800,5000,1)*env(1.8,.5,.7),7.7,.10)
    put(fx,boom(2.5,48),10.75,.8);put(fx,crash(1.2,300,6000,6),10.75,.5);put(fx,whoosh(.3,400,4000),10.55,.5)
    for t in(12.2,13.0,15.2,17):put(fx,bp(no(1.1),500,3800,1)*env(1.1,.1,.8),t,.09)
    put(fx,bp(no(1.9),900,7000,1)*env(1.9,.2,1.4),22.7,.16);put(fx,breath(1.9,1,900),22.8,.25)
    # the hill breathes
    for t,g in((51.5,.18),(55.2,.26),(60.9,.34),(63.6,.45),(66.6,.5),(69.3,.55)):put(fx,breath(2.5,1,150),t,g*1.6);put(fx,lp(no(2.4),60)*env(2.4,1,1),t,g*2.2)
    for t in(60.2,61.6,63.0,64.4,65.8,67.2,68.6,70.0,71.2,72.3):put(fx,heart(),t,.55)
    put(fx,growl(1.9,24),71.4,.35);put(fx,boom(4,30),72.95,1.15);put(fx,crash(2,80,1800,3),72.95,.5);put(fx,whoosh(.35,200,1500),72.7,.5)
    put(fx,lp(no(4.6),110)*env(4.6,.3,1.6),74.1,1.6);put(fx,crash(3.6,50,2400,1.2),74.35,1.0);put(fx,crash(3,40,1600,1.5),75.1,.8);put(fx,roar(3.4,40,1.15),74.9,1);put(fx,roar(1.6,52,.7),78.3,.8);put(fx,whoosh(1.3,60,700),75.7,1.2);put(fx,whoosh(1.1,60,800),77.1,.9)
    put(fx,whoosh(.7,80,1200),80.7,1.1);put(fx,boom(4,32),81.30,1.5);put(fx,crash(3),81.30,1.15);put(fx,metal(1,420,2.2),81.30,.9);put(fx,metal(1,1300),81.31,.5)
    for i in range(7):t=83.98+i*.2214;put(fx,whoosh(.16,900,7000),t-.07,.35,(-.5,.5)[i%2]);put(fx,metal(1,rng.uniform(1700,2900),.7),t,.42,(-.4,.4)[i%2]);put(fx,taiko(.5,90),t,.5)
    put(fx,growl(1.6,27),85.3,.8);put(fx,roar(1.3,50,.5),88.7,.7)
    
    put(fx,boom(2.5,40),82.92,1.0);put(fx,crash(1.6),82.92,.6);put(fx,metal(1,520,1.6),82.92,.8)
    put(fx,whoosh(.35,150,1800),85.66,1);put(fx,whoosh(.8,90,1600),86.1,1.2);put(fx,boom(2.4,44),86.22,.9);put(fx,crash(1.4,200,3000,4),86.3,.5)
    put(fx,taiko(.9,70),89.86,.9);put(fx,whoosh(.4,200,2000),89.8,.6)
    d=.72;t=T(d);put(fx,bp(no(d),200,2400,1)*(t/d)**2,92.2,.9);put(fx,whoosh(.45,300,5000),92.84,1.1)
    put(fx,boom(3,36),93.26,1.4);put(fx,metal(1.2,760,2.6),93.26,1.2);put(fx,metal(1,1900,1.6),93.27,.7)
    d=1.12;t=T(d);put(fx,(bp(no(d),700,7000,1)*.5+lp(no(d),260)*1.5)*(.8+.2*np.sin(2*np.pi*23*t))*env(d,.02,.06),93.28,.75);put(fx,sum(np.sin(2*np.pi*f*t*(1+.06*t))for f in(880,1318,1975))*env(d,.3,.05),93.28,.035)
    put(fx,metal(1.3,1500,2.8),94.36,1.3);put(fx,taiko(1.4,64),94.36,1.2);put(fx,whoosh(.2,500,6000),94.34,1)
    put(fx,boom(4,30),94.58,1.5);put(fx,crash(2.8),94.58,1.2);put(fx,roar(1.5,62,1),94.66,1);put(fx,boom(2.5,36),95.38,1.0);put(fx,crash(1.8),95.38,.7)
    put(fx,bp(no(.8),1800,7000,1)*env(.8,.05,.1),96.0,.22);put(fx,metal(1,1700,1.3),96.78,1);put(fx,whoosh(.14,900,7000),96.70,.7);put(fx,boom(2,44),97.13,.9)
    put(fx,sum(np.sin(2*np.pi*f*T(2.6))*np.exp(-T(2.6)*k) for f,k in((587,1.5),(880,1.8),(1174,2.2),(1760,3))),126.79,.10)
    put(fx,roar(1.2,56,.8),97.05,.9);put(fx,whoosh(.9,200,2400),97.1,1);put(fx,bp(no(2.4),200,1400,1)*env(2.4,.4,.3),97.3,.13)
    d=1.75;t=T(d);put(fx,bp(no(d),180,1600,1)*(t/d)**2*.8+lp(no(d),90)*(t/d)**1.5*1.2,99.45,.7)
    put(fx,boom(5,30),101.3,1.5);d=12.0;t=T(d);f=lp(no(d),320,1)*1.6+bp(no(d),300,2200,1)*.5*(1+.5*np.sin(2*np.pi*11*t+3*np.sin(t*7)));put(fx,f*np.interp(t,[0,.08,1.6,5,5.4,11.2,12],[0,1,.9,.75,.20,.20,0]),101.3,.50);put(fx,crash(3),101.3,1)
    for k in range(60):put(fx,bp(no(.06),1200,8000,1)*np.exp(-T(.06)*70),106.5+rng.random()*6.3,.12,rng.uniform(-.8,.8))
    put(fx,bp(no(3),2500,8000,1)*env(3,.05,2.6),113.1,.05);put(fx,boom(2,46),114.86,.6);put(fx,breath(3.4,1,170),116.2,.9);put(fx,growl(3.6,22),116,.35)
    put(fx,boom(3.5,30),119.5,1.0);put(fx,crash(2.2,40,900,2.4),119.5,.6);put(fx,breath(2.4,1,140),121.2,.55);put(fx,breath(2.2,1,140),123.4,.45)
    put(fx,whoosh(.16,500,6000),126.64,.8);put(fx,boom(4.5,30),126.78,1.6);put(fx,metal(1,900,2.4),126.78,1);put(fx,crash(2.2,90,2600,3),126.80,1);put(fx,breath(3,1,120),127.3,.8)
    put(fx,boom(3,27),145.1,.9)
    for k in range(40):put(fx,bp(no(.05),500,2600,1)*np.exp(-T(.05)*90),145.1+2.1*rng.random()**1.2,.40,rng.uniform(-.9,.9))
    for t in(148,149.2,150.4,151.6,152.7,153.7,154.6):put(fx,heart(),t,.6)
    put(fx,growl(4.4,26),155.3,.7);put(fx,whoosh(1.9,50,600),156.0,1.1);put(fx,crash(2.6,40,1200,1.2),156.2,.5);put(fx,bell(38,3,1.2),155.3)
# ---- recorded sounds laid over the made ones: the recording gives the texture, the made one the weight
import subprocess
SM={}
def smp(n,d=None,rate=1.,g=1,off=0,fo=.25):
    if n not in SM:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{S}/sfx/{n}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
        if n not in('wind','village','fire','run'):
            p=np.abs(x);i=int(np.argmax(p>.12*p.max()));x=x[max(0,i-200):]
        SM[n]=x/np.sqrt(np.percentile(np.convolve(x**2,np.ones(2400)/2400,'same')[::200],97))*.3
    x=SM[n][int(off*SR):]
    if rate!=1:x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    if d:x=x[:int(d*SR)]
    x=x.copy();k=min(len(x),int(fo*SR));x[-k:]*=np.linspace(1,0,k)**1.5;return x*g
def over(a,b,w):
    n=max(len(a),len(b));o=np.zeros(n);o[:len(a)]+=a*w;q=np.abs(a).max()+1e-6;o[:len(b)]+=b*(.95*q/(np.abs(b).max()+1e-6));return o
_ro,_gr,_bo,_cr,_me=roar,growl,boom,crash,metal
def roar(d=3,f=46,g=1,up=.25):return over(_ro(d,f,g,up),smp('roar' if d>1.7 else 'shriek',d+1.0,np.clip(f/46,.72,1.25),fo=.9),.30)
def growl(d,f=30,g=1):return over(_gr(d,f,g),smp('growl',d+.6,f/28,fo=.8),.35)
def boom(d=4,f=34,g=1):return over(_bo(d,f,g),smp('thud',min(d,3.4),np.clip(f/36,.7,1.3),fo=.8),.75)
def crash(d=3,lo=60,hi=3000,q=3):return over(_cr(d,lo,hi,q),smp('house',d+.8,1,fo=.9),.35)
def metal(g=1,base=2100,d=1.1):return over(_me(g,base,d),smp('clash',d,np.clip(base/1700,.55,1.5),fo=.2),.42)
music();effects()
W_=smp('wind');w_=np.concatenate([W_[:-SR*2]]*8)[:N];wl=np.interp(np.arange(N)/SR,[0,54,60,72,76,100,106.5,113,118,160],[1,1,.35,.25,.8,.8,.15,.3,.9,1]);put(fx,w_*wl,0,.13)
# feet in the grass whenever they run
for a,b,g_ in((.1,7,.5),(89,95.9,.6),(96,97.1,.7),(126.0,126.3,.5)):put(fx,smp('run',b-a,1.05,1,.6),a,g_*.8)
# wings, blades, lightning, fire
for a,d,g_ in((75.6,3.0,1.1),(97.2,2.2,.6)):put(fx,smp('wings',d,.8,1,2.3),a,g_)
for i in (0,2,4,6):put(fx,metal(1,rng.uniform(1900,2900),.6),83.98+(i+.3)*.2214,.34,.3)
for i in range(7):put(fx,smp('slash',.55,rng.uniform(.95,1.35)),83.98+i*.2214-.14,.55,(-.5,.5)[i%2])
for t,g_ in((96.66,.9),(126.10,.5)):put(fx,smp('slash',.9,.9),t,g_)
for h,g_ in((81.30,1.0),(82.92,.6),(89.86,.3),(93.26,1.0),(94.36,.9),(94.58,1.0),(96.78,.6),(97.13,.7),(101.30,1.1),(126.78,1.2)):put(fx,smp('bolt',1.6,rng.uniform(.9,1.15),fo=.7),h,g_*.85)
put(fx,smp('stab',1.6,.8),126.76,1.5);put(fx,smp('shriek',2.4,.72,fo=1),126.95,.7)
put(fx,smp('fire',1.16,1.1,1,.5,fo=.08),93.26,1.0);put(fx,smp('fire',5.6,.85,1,.4,fo=1.2),101.3,1.25);put(fx,lp(smp('fire',6.5,.7,1,.6,fo=.5),420),106.6,.45)
# the buildings coming down
for t,n_,r_,g_,d in((75.05,'tower',.85,1.3,5),(94.72,'tower',.9,1.2,4),(95.38,'house',.85,1.1,2.6),(101.60,'tower',.8,1.2,6),(101.62,'house',.8,1.0,4)):put(fx,smp(n_,d,r_,fo=1.4),t,g_)
for t,d,g_ in((79.46,.5,.7),(86.22,.4,.9),(90.86,.55,.9),(95.08,.5,1),(96.42,.45,.9),(97.15,1.0,.7),(126.24,.45,.9),(127.14,.55,1)):put(fx,whoosh(d,220,3200),t,g_)
for t,g_ in((80.18,1),(86.60,.8),(91.44,.9),(95.58,.8),(127.71,1.1)):put(fx,step(1.6),t,g_);put(fx,taiko(.8,60),t,.6*g_)
def verb(x,d,wet,cut):
    n=int(d*SR);t=np.arange(n)/SR;o=x.copy()
    for c in(0,1):
        ir=lp(rng.standard_normal(n),cut,1)*np.exp(-t*6.5/d)*np.clip(t/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]+=wet*sg.fftconvolve(x[:,c],ir)[:len(x)]
    for j,(h,g) in enumerate([(81.30,1.1),(82.92,.8),(84.42,.5),(84.87,.5),(85.31,.6),(86.22,.7),(87.9,.3),(89.86,.35),(93.26,1.1),(94.36,1),(94.58,1.1),(95.38,.7),(96.78,.75),(97.13,.9),(101.30,1.2),(126.78,1.3)]):
        put(fx,crackle(.5+.5*g,j),h,.55*g,(-1)**j*.25);put(fx,boom(1.6,29),h,.45*g)
    rr=np.random.default_rng(5)
    for a,b in ((3.5,7),(24.6,58.5),(74.4,78)):
        u=a
        while u<b:
            for q in range(rr.integers(1,4)):put(fx,caw(rr.integers(1e6)),u+q*.38,rr.uniform(.015,.04),rr.uniform(-.8,.8))
            u+=rr.uniform(2.2,5)
    return o
mus=verb(mus,3.4,.75,5200);fx=verb(fx,2.0,.28,3800)
g=lambda p:np.interp(np.arange(N)/SR,*zip(*p)).astype(np.float32)[:,None]
# silence before the blows, and after the last frame
mus*=g([(0,1),(10.55,1),(10.72,.0),(11.4,.0),(12,1),(59,1),(60.6,.15),(72.6,.3),(74.1,.9),(80.95,1),(81.1,.05),(81.3,1),(93.12,1),(93.2,.1),(93.26,1),(101.05,1),(101.15,0),(101.3,0),(106.6,1),(112.9,1),(113.6,0),(115.5,1),(125.2,1),(125.7,0),(126.8,0),(127.8,1),(159.45,1),(159.56,0)])
fx*=g([(0,1),(81.05,1),(81.15,.15),(81.28,.15),(81.3,1),(101.18,1),(101.24,0),(101.295,0),(101.3,1),(125.3,1),(125.7,.06),(126.2,.06),(126.26,.5),(126.64,1),(159.5,1),(159.6,0)])
d_=g([(0,1),(90.3,1),(90.4,.8),(95.7,.8),(96.05,.55),(96.95,.55),(97.05,1),(101.4,1),(101.6,.5),(102.5,.5),(102.8,1)]);fx*=d_;mus*=np.sqrt(d_)
vo=np.fromfile(S+'/vo/vo1e.f32',np.float32);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
e=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3.5,'low',fs=SR,output='sos'),vo**2),0));k=np.clip(e/(np.percentile(e[e>1e-3],60)),0,1)[:,None]
vr=np.sqrt((vo[np.abs(vo)>.02]**2).mean());vo=vo*(.17/vr)
def rms(x,a,b):return np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())
mus*=.125/rms(mus,74.3,79);fx*=.17/rms(fx,74.3,79)
# ---- the story cut in after "There used to be three hundred": sixteen and a half seconds on its own clock
import subprocess
ED=16.5;I0=int(round(695/24*SR));XL=[(0.,3.40,.25,"The dragons burned the world down before I could hold a sword."),(3.94,6.12,3.30,"So the kingdom built the Order to kill them."),(6.62,8.58,5.43,"The Order made a deal instead."),(9.02,13.56,7.48,"Now they come to your village, and they take the children, and they walk them up the mountain."),(14.06,15.46,11.63,"Nobody comes back down."),(15.96,17.52,13.30,"We were the ones who said no."),(18.04,19.70,14.91,"That's why there's five of us.")]
M0,F0,N0=mus,fx,N;N=int(ED*SR);sv=np.zeros(N,np.float32);tl=[]
for a_,b_,at_,w_ in XL:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a_),'-to',str(b_),'-i',S+'/vo/ez5.mp3','-af','atempo=1.2','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy();n=600;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    x*=.17/np.sqrt((x[np.abs(x)>.02]**2).mean());i=int(at_*SR);sv[i:i+len(x)]+=x[:N-i];tl.append(dict(t=at_,e=round(at_+len(x)/SR,3),w=w_))
sv[:]=np.fromfile(S+'/vo/vo1x.f32',np.float32)[:N] # the more emotional takes, already fitted
mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);D_=D;m=lambda *a:[D_+x for x in a]
put(mus,choir(m(0,1,7,12,15),3.6,.5,.6,'a'),0,2.0);put(mus,strings(m(-12,0,12,13),3.3,.3,.3,2200),0,1.3);put(mus,brass(m(-12,0,3),2.4),.1,1.0)
for i in range(8):put(mus,taiko(.9 if i%4==0 else .5,52),3.15+i*.27,1.0)
put(mus,brass(m(0,7,12),2.0),3.15,1.3);put(mus,strings(m(-4,8,12),2.6,.3,.5,1500),3.15,1.1)
put(mus,choir(m(1,8,13),2.4,.5,.6,'u'),5.2,1.7);put(mus,bell(50,5,1),5.25);put(mus,strings(m(-11,1),2.3,.4,.5,600),5.2,1.3)
put(mus,choir(m(12,15,19),4.6,1.2,1,'o'),7.2,1.5);put(mus,strings(m(0,7,15),4.4,1,.8,1200),7.2,1.0);put(mus,strings(m(-2,10,13),2.2,.5,.8,1000),11.4,1.0);put(mus,bell(50,4,.7),11.45)
put(mus,strings(m(0,7,12,15),3.6,.5,.8,1800),13.1,1.2);put(mus,choir(m(0,12,15,19),3.6,.6,1,'a'),13.1,1.3)
for i in range(6):put(mus,taiko(.34 if i%4 else .6,54),13.1+i*.65,.8)
put(fx,roar(2.6,38,1.1,.2),.15,.9);put(fx,lp(no(3.3),900)*env(3.3,.2,.4),0,.5);put(fx,bp(no(2.3),150,1800,1)*env(2.3,.12,.5),.9,.55);put(fx,crash(2.4,60,2200,2),1.3,.8);put(fx,whoosh(1.1,60,700),.2,1.0);put(fx,whoosh(1.1,60,700),1.9,.9)
for i in range(6):put(fx,step(1.2),3.2+i*.36,.9,(-.3,.3)[i%2]);put(fx,metal(.4,900,.3),3.24+i*.36,.12,(.3,-.3)[i%2])
put(fx,growl(2,26),5.25,.7);put(fx,breath(1.6,1,300),5.5,.5);put(fx,step(1.6),6.2,1)
for i in range(13):put(fx,step(.5),7.3+i*.32,.5,(-.3,.3)[i%2])
put(fx,bp(no(9),300,900,1)*env(9,1.5,1),7.2,.07)
for i in range(7):put(fx,step(.8),13.2+i*.48,.7,(-.2,.2)[i%2])
put(fx,smp('village',4.0,1,1,20,fo=.8),0,.55);put(fx,smp('fire',2.3,.9,1,.5,fo=.6),.75,.8);put(fx,smp('tower',3.4,.9,fo=1.2),1.15,1.2);put(fx,smp('wings',2.6,.8,1,2.3),.1,.8)
put(fx,smp('march',2.4,1,1,9.5),3.15,1.0);put(fx,smp('march',4.4,.95,1,6.5,fo=1),7.2,.6);put(fx,smp('wind',ED,1),0,.07)
mus=verb(mus,3.4,.75,5200);
_v=verb;fx=fx+.0
mus*=.060/rms(mus,0,ED);fx*=.060/rms(fx,0,ED)
q=int(1.4*SR);fo=np.linspace(1,0,q)[:,None]**2
for X,Y in((mus,M0),(fx,F0)):X[:q]+=Y[I0:I0+q]*fo;X[-q:]+=Y[I0-q:I0]*fo[::-1]
mus=np.concatenate([M0[:I0],mus,M0[I0:]]);fx=np.concatenate([F0[:I0],fx,F0[I0:]]);vo=np.concatenate([vo[:I0],sv,vo[I0:]]);N=len(vo);vo=np.pad(np.fromfile(S+'/vo/slow1.f32',np.float32),(0,N))[:N] # the unhurried Ezra
j=int(.02*SR)
e=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3.5,'low',fs=SR,output='sos'),vo**2),0));k=np.clip(e/(np.percentile(e[e>1e-3],60)),0,1)[:,None]
# ---- the score: one recorded piece for each feeling in the story, all in D minor, placed on the finished timeline
def trk(n,t0,lv,pts,off=0.):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(off),'-i',f'{S}/mus/{n}.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
    r=np.sqrt(np.convolve((x**2).mean(1)[::48],np.ones(1000)/1000,'same'));x*=lv/np.percentile(r,85)
    # lift the quiet bars a little so the tune survives under a voice
    e=np.repeat(r,48)[:len(x)]*lv/np.percentile(r,85);e=np.pad(e,(0,len(x)-len(e)),'edge');x*=(np.clip(lv*.9/np.maximum(e,lv*.14),.8,2.2)**.55)[:,None]
    x*=np.interp(t0+np.arange(len(x))/SR,*zip(*pts))[:,None];i=int(t0*SR);n_=min(len(x),N-i);score[i:i+n_]+=x[:n_]
score=np.zeros((N,2),np.float32)
trk('lament',0,.085,[(0,1),(10.55,1),(10.72,0),(11.6,0),(13,1),(28.3,1),(29.6,0)],.45)
trk('elegy',28.95,.11,[(28.9,0),(29.3,1),(46,1),(50.5,0)])
trk('dread',50.0,.075,[(50,0),(52,1),(76,1),(78,.55),(88.9,.75),(89.3,0)])
trk('battle',90.62,.175,[(90,1),(97.45,1),(97.6,.25),(97.8,1),(109.6,1),(109.7,.25),(109.78,1),(112.3,1),(112.5,.6),(113.5,.6),(113.8,1),(117.5,1),(117.66,0)])
trk('awe',120.2,.11,[(120.2,0),(122.5,1),(129.4,1),(130.2,.45),(132.2,1),(141.7,1),(142.2,0)])
trk('after',144.2,.095,[(144.2,0),(144.9,1),(160,1),(173.5,1),(175.9,1),(176.0,0)])
j0=int(171.7*SR);q=M0[int(155.2*SR):];q=q*(.09/(np.sqrt((q**2).mean())+1e-9))*np.linspace(.3,1,len(q))[:,None];n_=min(len(q),N-j0);score[j0:j0+n_]+=q[:n_]
mus=score*.42 # the owner asked for quieter music: 7.5 dB down everywhere
fx=fx*.5 # the owner asked for quieter effects: 6 dB down everywhere
mix=vo[:,None]+mus*(1-.60*k)+fx*(1-.68*k)
np.save(S+'/vo/stems.npy',np.stack([rms(mus,i,i+2) for i in range(0,158,2)]))
# even loudness, soft ceiling
pk=np.abs(mix).max(1);w=int(.004*SR);import scipy.ndimage as nd
lim=.86/np.maximum(nd.maximum_filter1d(pk*1.15,w*2+1),.86);lim=nd.uniform_filter1d(nd.minimum_filter1d(lim,int(.05*SR)),int(.05*SR));mix=np.tanh(mix*1.15*lim[:,None]*1.0)/np.tanh(1)*.86
from scipy.io import wavfile;wavfile.write(S+'/vo/mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
for i in range(0,176,8):print(i,'vo %.3f mus %.3f fx %.3f mix %.3f'%tuple(rms(x,i,i+8) for x in(vo,mus,fx,mix)))

b=lambda x:bp(x,300,4000)
V_,R_=b(vo),b((mus*(1-.60*k)+fx*(1-.68*k)).mean(1));o=json.load(open(S+'/eng/slow1.json'));bad=[]
for l in o:
    a=l['t'];e_=a+l['e']-l['t'];q=20*np.log10(rms(V_,a,e_)/(rms(R_,a,e_)+1e-9))
    if q<5:bad.append((round(a,1),round(q,1),l['w'][:30]))
print('voice under 5 dB over the rest:',bad)
