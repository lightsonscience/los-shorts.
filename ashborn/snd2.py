# episode 2: score and effects under the voice, laid out on the finished cut in edl.py
import os,json,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
S=os.path.dirname(os.path.abspath(__file__));src=open(S+'/snd.py').read()
head=src[:src.index('D=38 # D2')].replace('DUR=159.98','DUR=%.3f'%__import__('edl').DUR);exec(head)
k0=src.index('def crackle(');exec(src[k0:src.index('def caw(')])
a=src.index('import subprocess\nSM={}');exec(src[a:src.index('music();effects()')])
import sys;sys.path.insert(0,S);from edl import F,inn,DUR as DUR_
def p(x,t,g=1,pan=0):
    if inn(t):put(fx,x,F(t),g,pan)
def sizz(d):
    t=T(d);return (hp(no(d),3200)*.5+bp(no(d),900,2600,1)*.5)*(.6+.4*lp(no(d),9)*14)*env(d,.3,.8)
def sand(d):return bp(no(d),700,5200,1)*(.7+.3*np.sin(2*np.pi*.7*T(d)))*env(d,.5,.9)
def toll(g=1,m=38,d=9):return np.pad(bell(m,d,2.4*g),(0,0))+.5*g*bell(m-12,d,2.2)+.25*np.pad(metal(1,420,1.5),(0,int((d-1.5)*SR)+5))[:int(d*SR)]
W_=smp('wind');w_=np.concatenate([W_[:-SR*2]]*9)[:N];put(fx,w_*np.interp(np.arange(N)/SR,[0,20,22,26,80,120,140,160,N/SR],[1,1,.2,.9,.7,.7,.9,1,1]),0,.11)
# opening
p(sand(2.6),0,.35);p(crash(1.4,300,5000,5),.75,.5);p(growl(1.5,26),1.2,.4);p(sand(1.2),4.0,.15)
for i in range(18):p(step(.7),6.95+i*.47,.4,(-.3,.3)[i%2])
p(smp('village',3.6,1,1,18,fo=.6),22.1,.55);p(bell(62,3,.5),22.4,.4);p(boom(3,32),25.8,.7);p(whoosh(.5,80,900),25.5,.7);p(sand(3.5),26,.2)
p(sand(2.6),34.0,.7);p(crash(1.6,400,5000,4),34.1,.35)
for i in range(7):p(step(.9),40.2+i*.55,.5);p(metal(.3,1100,.3),40.24+i*.55,.08)
p(growl(1.6,28),58.6,.25);p(smp('fire',3.2,1,1,.4,fo=.8),66.7,.5);p(crash(2,80,2400,3),67.9,.6);p(boom(3,34),67.9,.8)
for i in range(6):p(crash(.9,300,5000,6),73.7+i*.22,.55,(-.5,.5)[i%2]);p(metal(.7,800,.8),73.8+i*.22,.3,(.5,-.5)[i%2])
# every clash between people: metal, weight, lightning
def clash(t,g,base=1500):
    p(whoosh(.24,400,6000),t-.17,.8*g);p(metal(1.1,base,1.9),t,1.05*g);p(metal(.8,base*.46,1.6),t+.004,.7*g);p(boom(2.2,42),t,.95*g);p(taiko(1.1,62),t,.9*g);p(smp('bolt',1.6,rng.uniform(.9,1.2),fo=.7),t,.85*g);p(crackle(.7,int(t*100)),t,.5*g,.2);p(crackle(.5,int(t*77)),t+.1,.35*g,-.3);p(crash(1.1,300,4000,6),t+.05,.35*g)
for t,g,b in((76.72,.8,1700),(77.45,.9,900),(79.02,.85,1500),(79.62,1,1100),(200.92,.85,1800),(201.38,1,760),(202.28,.85,2000),(202.72,.95,1600),(204.0,.45,700),(204.86,1.3,640),(80.42,.8,520),(80.95,1.15,460),(86.22,1.15,1300),(88.02,.9,1700),(90.62,1.2,1000),(95.02,1.35,560)):clash(t,g,b)
for t,d in((78.2,.5),(200.55,.45),(201.3,.5),(202.0,.7),(202.86,.5),(204.05,.8),(82.75,.6),(84.1,.5),(85.35,.85),(88.3,.5),(90.0,.55)):p(whoosh(d,200,3200),t,.8)
for t in(78.85,200.95,201.8,203.35,204.86,83.35,84.6,86.25,88.85,90.5):p(step(1.6),t,.9);p(taiko(.7,60),t,.5)
for a_,b_ in((82.7,85.3),(87.6,89.5)):p(smp('run',b_-a_,1.05,1,.6),a_,.5)
p(smp('house',5,.9,fo=1.4),80.95,1.3);p(smp('tower',4,.95,fo=1.2),81.05,.8);p(boom(3,30),81.1,1)
p(sizz(4.4),91.3,.40);p(smp('fire',3.4,1.3,1,.5,fo=.8),91.4,.25);p(boom(3.4,30),95.02,1);p(smp('stab',1.4,.85),95.02,.9)
for t in(97,98,99,100,101,102.1,103.1):p(heart(),t,.55)
# the bell, and the church opening
p(toll(1),104.25,1.1);p(toll(.9),105.5,1.0);p(toll(.95),106.75,1.0);p(crash(2,60,900,2),104.4,.35)
p(boom(5,28),108.35,1.5);p(smp('tower',7,.8,fo=1.8),108.35,1.5);p(smp('house',5,.8,fo=1.4),108.7,1.1);p(roar(3.2,38,1.15),108.9,1);p(smp('wings',3.2,.75,1,2.3),109.2,1)
p(smp('house',4,.9,fo=1.4),112.6,1.2);p(boom(3,32),112.6,1.2);p(smp('tower',4,.9,fo=1.4),113.25,1.1);p(roar(3.4,34,1.2),114.1,1);p(toll(.7),114.3,.7)
p(breath(2.2,1,200),118.0,.8);d=8.6;t=T(d);p((bp(no(d),120,1500,1)+lp(no(d),180)*1.4)*(1+.35*np.sin(2*np.pi*9*t+2*np.sin(t*5)))*np.interp(t,[0,.4,4,7.6,8.6],[0,1,.9,.7,0]),119.9,.62);p(smp('wind',8,1.3,1,2),119.9,.5);p(sand(8),120.2,.35)
p(smp('house',3.5,1,fo=1.3),122.0,.9);p(boom(2.4,38),124.45,1.1);p(metal(1,360,2),124.45,.7);p(smp('house',3.5,.9,fo=1.3),125.1,.9);p(crash(3,200,4000,1.4),128.7,.6);p(sand(3),129,.5)
# no shield
def big(t,g):p(whoosh(.5,60,900),t-.45,1.2*g);p(boom(4,28),t,1.5*g);p(crash(2.6,40,2600,2),t,1.1*g);p(smp('bolt',1.8,.85,fo=.8),t,.8*g);p(smp('house',3,.85,fo=1.2),t+.05,.8*g)
big(210.55,1.1);p(roar(1.4,52,.9),210.0,.8);p(smp('tower',3.5,.9,fo=1.3),210.66,.9)
for i in range(9):p(step(1.1),211.9+i*.12,.6)
big(213.02,.9);p(smp('slash',.9,.9),212.95,1);p(metal(1,1500,1.6),213.02,.9);p(smp('shriek',2,.75,fo=1),213.1,.9)
p(growl(1,30),213.75,.8);big(214.38,.9);p(metal(.9,500,1.2),214.38,.6);p(growl(1.0,26),214.5,.8);p(crash(.8,300,2500,4),214.75,.4)
# something else gets up: a heart, then one that is not his, then the wings
for t_,g_ in((215.36,.9),(215.72,1.1)):p(heart(),t_,g_*1.3)
p(whoosh(.5,80,900),215.6,.9);p(boom(3,30),215.95,1.0);p(crackle(.9,77),215.95,.6);p(crash(.9,500,5000,5),216.0,.4);p(growl(1.2,40),216.0,.5);p(boom(3,27),216.45,1.2);p(smp('bolt',1.4,.8,fo=.6),216.45,.8);p(smp('stab',1.0,.7),216.47,.6)
big(217.0,1.5);p(roar(2.0,58,1.2),217.03,1.2);p(smp('shriek',2.2,.62,fo=1),217.05,1.0);p(smp('wings',2.2,.85,1,2.3),217.0,1.3);p(toll(.7,50,5),217.0,.7);p(smp('bolt',2.4,.7,fo=1),217.02,1.1)
p(smp('wings',.8,1.2,1,2.3),218.0,1.1);p(whoosh(.5,120,3200),218.1,1.5);big(218.52,1.25);p(metal(.9,620,1.5),218.52,.7);p(roar(1.0,70,.7),218.6,.8);p(whoosh(.4,300,6000),218.95,1.1);p(smp('slash',.9,.7),219.16,1.3);p(smp('slash',.9,1.0),219.20,.9);big(219.22,1.4);p(smp('shriek',2,.7,fo=1),219.3,1);p(smp('house',3,.8,fo=1.3),219.6,.7);p(step(2),219.98,1);p(boom(1.5,44),219.98,.6)
p(smp('wings',2.4,.7,1,2.3),220.4,1.2);p(whoosh(1.3,50,700),220.65,1.5);p(boom(3,30),220.88,1.2);d=1.9;p(smp('wind',d,1.5,1,3),220.9,1.0);p(sand(1.6),220.9,.6);p(sand(1.3),221.9,.5);p(breath(1.4,1,420),222.1,.5)
# the other one: he lands, the dragon puts its head down, three blows, two in the air, and a house
p(whoosh(.65,60,1500),222.95,1.3);p(smp('wings',1.2,.7,1,2.3),222.92,1.2);big(223.55,1.1);p(growl(1.8,24),224.1,.7);p(metal(.5,700,.8),224.7,.3)
p(heart(),225.6,.9);p(heart(),226.3,.9);p(toll(.5,45,4),225.6,.35);p(whoosh(.35,200,5000),227.02,1.2)
for t,g,b in((227.72,.95,1500),(228.32,1.05,900),(229.02,1.5,520),(230.42,1.1,1250),(231.28,1.4,640)):clash(t,g,b)
big(229.02,.9);p(growl(.8,46),228.5,.6);p(roar(.9,72,.6),229.05,.6)
p(smp('wings',1.0,1.1,1,2.3),229.72,1.1);p(smp('wings',1.0,.95,1,2.3),230.75,1.0);p(whoosh(.5,150,3000),230.9,1.1);p(roar(1.0,62,.8),231.3,.7)
p(whoosh(.95,70,3400),232.1,1.6);big(233.02,1.5);p(smp('house',5,.75,fo=1.6),233.02,1.6);p(smp('tower',3.5,.95,fo=1.3),233.1,1.0);p(boom(2.4,36),233.75,1.1);p(step(2),233.76,1)
p(sand(1.4),234.5,.5);p(breath(1.2,1,420),234.9,.6);p(heart(),235.1,.8);p(smp('wings',1.4,.75,1,2.3),235.62,1.4);p(whoosh(.7,60,1600),235.62,1.2);p(boom(2.4,34),235.66,.9)
# rope, throw, bell
p(whoosh(.3,700,7000),134.6,.9);p(smp('slash',.7,1.1),134.72,.9);p(crash(1.2,300,3000,5),134.75,.6);p(whoosh(1.1,120,2600),136.5,1.2);p(boom(2,46),136.55,.8)
p(bp(no(3.4),300,2600,1)*env(3.4,.4,.6),137.6,.16);p(whoosh(1.7,90,2600),141.1,1.0);p(growl(1.4,30),141.3,.5)
IP=142.92;p(toll(1.9),IP,1.5);p(boom(5,26),IP,1.7);p(crash(3,40,3000,1.6),IP,1.2);p(smp('bolt',2,.8,fo=1),IP,1.1);p(smp('stab',1.6,.7),IP+.02,1.1);p(roar(2.6,48,1.1),IP+.3,1);p(smp('tower',8,.8,fo=2.4),143.55,1.4);p(smp('house',5,.85,fo=1.6),144.15,1.1);p(boom(4,28),145.0,1.1);p(toll(.6,38,6),145.3,.7)
p(sand(3.2),147.0,.28);p(sand(2.2),150.6,.25);p(sand(7.5),153.6,.62);p(crash(4,500,4200,.8),154.2,.22)
for t in(156.2,157.4,158.6,159.8,161,162.1,163.1,164.0,164.9):p(heart(),t,.5)
# the road, the tree, the people on it, and the ones who do not get away
p(crash(1.6,60,1400,2.2),6.97,.55);p(growl(.9,44),7.0,.25);p(crash(.5,300,2600,7),8.75,.3);p(step(1.5),9.6,.7);p(sand(.9),9.6,.25)
for i in range(12):p(step(.5),10.7+i*.26,.16,(-.6,.6)[i%2])
p(smp('run',2.4,1,1,.6),54.6,.22);p(whoosh(.34,300,5200),64.62,1.0);p(smp('slash',.8,.9),64.74,1.1);p(smp('stab',1.1,.8),64.76,.7);p(taiko(1.0,48),64.76,.7);p(step(2),65.35,.9);p(sand(.8),65.35,.4)
p(smp('run',2.6,1.05,1,.6),66.6,.45);p(smp('run',2.2,1.1,1,.6),73.8,.45);p(smp('run',3.1,1.05,1,.6),108.1,.55);p(smp('run',3.2,1.1,1,.6),119.5,.5)
for i in range(7):p(sand(.5),120.5+i*.24,.3,(-.6,.6)[i%2])
p(sand(2.4),166.05,.6);p(boom(4,26),166.9,1.0);p(toll(.8),167.6,.8)
# ---- score, one feeling at a time
score=np.zeros((N,2),np.float32);tk=src[src.index('def trk('):src.index("score=np.zeros((N,2),np.float32)\ntrk(")];exec(tk)
def tr(n,t0,lv,pts,off=0.):trk(n,F(t0),lv,[(F(a),b) for a,b in pts],off)
tr('lament',0,.085,[(0,0),(.5,1),(20,1),(21.9,0)],.45)
tr('after',22.0,.085,[(22,0),(22.3,1),(25.3,1),(25.75,0)])
tr('dread',25.9,.075,[(25.9,0),(28,1),(44,1),(57,.8),(58.4,0)])
tr('elegy',48.5,.10,[(48.5,0),(51,.9),(66.5,1),(69.3,0)])
tr('dread',69.2,.08,[(69.2,0),(70.5,1),(75.8,1),(76.5,0)],14.)
trk('battle',76.3,.175,[(76.2,0),(76.5,1),(F(90.3),1),(F(90.6),.3),(F(90.7),1),(F(91.4),.45),(F(91.9),0)])
tr('dread',91.3,.085,[(91.3,0),(92.3,1),(94.5,1),(94.85,0),(95.1,0),(97,1),(106,1),(108.0,0)],8.)
tr('awe',108.3,.13,[(108.3,0),(108.6,1),(122,1),(128,1),(131.5,.0)])
trk('battle',F(213.7)-.3,.175,[(F(213.7)-.3,0),(F(213.7),1),(F(224.0),1),(F(224.6),.35),(F(227.0),.35),(F(227.3),1),(F(234.3),1),(F(234.7),.3),(F(132.1),.5),(F(133.9),1),(F(141.0),1),(F(141.15),0)],0.)
tr('after',146.2,.095,[(146.2,0),(147.4,1),(153.5,1),(156,0)])
tr('dread',154.5,.085,[(154.5,0),(157,1),(163,1),(165.6,.6),(165.95,0)],20.)
tr('awe',166.0,.12,[(165.9,0),(166.3,1),(169.9,1),(170.4,0)],6.)
def vb(x,d,wet,cut):
    n=int(d*SR);t=np.arange(n)/SR;o=x.copy()
    for c in(0,1):
        ir=lp(rng.standard_normal(n),cut,1)*np.exp(-t*6.5/d)*np.clip(t/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]+=wet*sg.fftconvolve(x[:,c],ir)[:len(x)]
    return o
fx=vb(fx,2.0,.28,3800)
g=lambda q:np.interp(np.arange(N)/SR,*zip(*[(F(a) if f else a,b) for a,b,f in q])).astype(np.float32)[:,None]
# the world goes quiet before the three blows that matter
q=[(0,1)]
for h,w in((94.95,.28),(142.84,.9),(216.96,.24),(228.98,.16),(232.98,.12)):q+=[(F(h)-w-.25,1),(F(h)-w,.06),(F(h)+.03,.06),(F(h)+.05,1)]
q=sorted(q)+[(F(170.1),1),(F(170.42),0)];gq=np.interp(np.arange(N)/SR,*zip(*q)).astype(np.float32)[:,None];fx*=gq;score*=gq
def rms(x,a,b):return np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())
v0=np.fromfile(S+'/vo/vo2e.f32',np.float32);vo=np.zeros(N,np.float32)
for l in json.load(open(S+'/eng2/tl2e.json'))['lines']:
    if inn(l['t']):x=v0[int((l['t']-.005)*SR) if l['t']>.01 else 0:int((l['e']+.01)*SR)];i=int(F(l['t'])*SR);vo[i:i+len(x)]+=x[:N-i]
vo=np.pad(np.fromfile(S+'/vo/slow2.f32',np.float32),(0,N))[:N];TLN=json.load(open(S+'/eng/slow2.json')) # the unhurried Ezra
for l in TLN: # every line at the same loudness, so none of them sinks
    i,j=int(l['t']*SR),int(l['e']*SR);s_=vo[i:j];r=np.sqrt((s_[np.abs(s_)>.02]**2).mean());vo[i:j]*=np.clip(.165/r,.5,3)
fx*=.17/rms(fx,F(108.3),F(113));fx*=.5
mus=score*.42
e=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3.5,'low',fs=SR,output='sos'),vo**2),0));k=np.clip(e/(np.percentile(e[e>1e-3],60)),0,1)[:,None]
bd=mus*(1-.60*k)+fx*(1-.68*k);b=lambda x:bp(x,300,4000)
# any line with less than 8 dB of room gets more of it
V_=b(vo);low=[]
for it in range(3):
    R_=b(bd.mean(1));cut=np.ones(N,np.float32)
    for l in TLN:
        r=20*np.log10(rms(V_,l['t'],l['e'])/(rms(R_,l['t'],l['e'])+1e-9))
        if r<8:cut[int((l['t']-.1)*SR):int((l['e']+.1)*SR)]=10**((r-8.5)/20)
    bd*=np.minimum(1,lp(np.pad(cut,(4800,4800),'edge'),8,1)[4800:-4800])[:,None]
    mus=mus*1;
mix=vo[:,None]+bd
import scipy.ndimage as nd;from scipy.io import wavfile
pk=np.abs(mix).max(1);w=int(.004*SR);lim=.86/np.maximum(nd.maximum_filter1d(pk*1.15,w*2+1),.86);lim=nd.uniform_filter1d(nd.minimum_filter1d(lim,int(.05*SR)),int(.05*SR));mix=np.tanh(mix*1.15*lim[:,None])/np.tanh(1)*.86
wavfile.write(S+'/vo/mix2.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
R_=b(bd.mean(1));m_=b(mus.mean(1)*(1-.60*k[:,0]));res=[(round(20*np.log10(rms(V_,l['t'],l['e'])/(rms(R_,l['t'],l['e'])+1e-9)),1),round(20*np.log10(rms(V_,l['t'],l['e'])/(rms(m_,l['t'],l['e'])+1e-9)),1),l['id']) for l in TLN]
print('lowest voice over everything',sorted(res)[:6]);print('lowest voice over music',sorted(res,key=lambda r:r[1])[:4])
for i in range(0,int(DUR_),8):print(i,'vo %.3f mus %.3f fx %.3f mix %.3f'%tuple(rms(x,i,min(i+8,N/SR)) for x in(vo,mus,fx,mix)))
