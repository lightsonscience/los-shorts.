"""endcard.py cfg.json : 1 s of black, then a tape that nobody was meant to find. no two alike
cfg: lines, code, counter, seed, face (picture for the one frame), voice (wav, a, b), out"""
import sys,json,re,cv2,subprocess,numpy as np,wave
from PIL import Image,ImageDraw,ImageFont
C=json.load(open(sys.argv[1])); R=np.random.RandomState(C['seed']); W,H,K=270,480,4; FPS=24; NB=24; NT=int(C.get('hold',2.9)*FPS); NS=4; GF=C.get('glitch',int(NT*(.45+.3*R.rand())))
F1=ImageFont.truetype(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'vt323.ttf'),16); F2=ImageFont.truetype(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'vt323.ttf'),32)
CREAM=(214,206,190); RED=(196,84,92); DARK=(150,34,40); L=C['lines']
for _k in range(9999):
    code=list(C['code'].lower()); mark={}
    for j,l in enumerate(L):
        for i,ch in enumerate(l):
            if code and ch.lower()==code[0] and R.rand()<C.get('pick',.3): mark[(j,i)]=1; code.pop(0)
    if not code and len({j for j,_ in mark})>=(min(4,len(C['code'])) if _k<4000 else 2 if _k<8000 else 1): break
assert not code
def screen(n,scr=False):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im); d.fontmode='1'; y0=H//2-(len(L)*16+40)//2; x=(W-7*13)//2
    for i,ch in enumerate('WARNING'): k=(.72+.28*(((i*37+C['seed'])%7)/6))*(.93+.07*np.sin(n*.9+i)); d.text((x+13*i,y0),ch if not scr or R.rand()>.6 else R.choice(list('W#4%N/')),font=F2,fill=tuple(int(c*k) for c in RED))
    gl=R.rand()<.10; gj,gi=R.randint(len(L)),R.randint(26)
    for j,l in enumerate(L):
        x=(W-7*len(l))//2; dx=R.randint(-14,15) if scr else 0
        for i,ch in enumerate(l):
            if ch==' ': continue
            c=DARK if (j,i) in mark else CREAM; q=ch
            if gl and (j,i)==(gj,gi): d.rectangle((x+7*i,y0+42+16*j,x+7*i+5,y0+52+16*j),fill=CREAM); continue
            if scr and R.rand()<.55: q=R.choice(list('#%&/\\=+X0817?'))
            d.text((x+7*i+dx,y0+38+16*j),q,font=F1,fill=c)
    h,m,s,f=(int(v) for v in C['counter'].split(':')); f+=n; s+=f//24; f%=24; d.text((14,H-46),'PLAY',font=F1,fill=(170,164,152)); d.polygon([(46,H-41),(46,H-33),(52,H-37)],fill=(170,164,152)); d.text((60,H-46),f'{h}:{m:02d}:{s:02d}:{f:02d}',font=F1,fill=(170,164,152)); return np.asarray(im).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); V=1-.62*np.clip(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.60))**2,0,1.2); drop=[(R.randint(NT),R.randint(H),R.randint(W-60),R.randint(18,60)) for _ in range(5)]
def tape(n):
    scr=n==GF; t=screen(n,scr); bg=np.dstack([np.full((H,W),c,np.float32) for c in(34,25,38)]); bg*=(1+.05*np.sin(yy*.05+n*.21))[...,None]
    if scr and C.get('face'):
        f=cv2.cvtColor(cv2.imread(C['face']),cv2.COLOR_BGR2RGB); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); f=(f-f.min())/(np.percentile(f,99.5)-f.min()+1)*150; bg=bg*.6+np.clip(f,0,170)*np.array([.85,.62,.80],np.float32)*.62
    t=cv2.GaussianBlur(t,(3,3),.42); g=cv2.GaussianBlur(t,(0,0),4)*.35; sh=2 if scr else 1; t=np.dstack([np.roll(t[...,0],-sh,1),t[...,1],np.roll(t[...,2],sh,1)]); bleed=cv2.blur(t,(7,1)); a=bg+t*1.0+bleed*.22+g; a*=(.94+.06*np.sin(n*1.7)+.03*R.randn())
    s=np.zeros(H); s+=R.randn(H)*.25; roll=0
    if n<6: roll=int([150,-70,34,-14,6,-2][n]); s+=np.sin(np.arange(H)*.12+n)*(6-n)*2
    if R.rand()<.10: s+=R.randint(-3,4)
    b=(H-20-n*1.3)%H; s+=np.exp(-((np.arange(H)-b)/5)**2)*R.uniform(3,9)
    if scr: s+=np.where(np.sin(np.arange(H)*.31+R.rand()*6)>.4,R.randint(-22,22),0)
    a=np.roll(a,roll,0); X=(xx+s[:,None].astype(np.float32)); a=cv2.remap(a.astype(np.float32),X,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a+=R.randn(H,W,1).astype(np.float32)*8+cv2.GaussianBlur(R.randn(H,W,3).astype(np.float32),(0,0),1.2)*9; a[int(b)%H:(int(b)%H)+3]+=R.rand(1,W,1)*46
    for q,y,x,l in drop:
        if q==n: a[y:y+1,x:x+l]+=150*np.linspace(1,.1,min(l,W-x))[None,:,None]
    a*=V[...,None]; a=np.maximum(a,np.array([13,8,16],np.float32)); a=cv2.resize(np.clip(a,0,255).astype(np.uint8),(W*K,H*K),interpolation=cv2.INTER_LINEAR); a[::4]=(a[::4]*.72).astype(np.uint8); a[1::4]=(a[1::4]*.9).astype(np.uint8); return a
def static(n):
    a=(R.rand(H,W)**1.6*118).astype(np.float32); a=cv2.blur(a,(3,1)); a[(yy+n*90)%160<20]*=.4; a=np.dstack([a*.95,a*.88,a]); a=cv2.resize(np.clip(a*V[...,None],0,255).astype(np.uint8),(W*K,H*K),interpolation=cv2.INTER_NEAREST); a[::4]//=2; return a
FR=[np.zeros((H*K,W*K,3),np.uint8)]*NB+[tape(n) for n in range(NT)]+[static(n) for n in range(NS)]
SR=48000; N=int(len(FR)/FPS*SR); u=np.arange(N)/SR; A=np.zeros(N); t0=NB/FPS; t1=(NB+NT)/FPS; tg=(NB+GF)/FPS
def bp(x,a,b): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); f*=1/(1+np.exp(-(q-a)/(a*.12)))*1/(1+np.exp((q-b)/(b*.12))); return np.fft.irfft(f,len(x))
ns=R.randn(N); A+=bp(ns,90,500)*.004; on=((u>=t0)&(u<t1)).astype(float); on=np.minimum(on,np.clip((u-t0)/.04,0,1)); A+=on*(bp(ns,2500,9000)*.036*(1+.3*np.sin(u*13))+.022*np.sin(2*np.pi*60*u)+.018*np.sin(2*np.pi*120*u+.4)+.004*np.sin(2*np.pi*180*u))
def put(x,t,g): i=int(t*SR); x=x[:max(0,N-i)]; A[i:i+len(x)]+=x*g
v=np.arange(int(.35*SR))/SR; cl=np.sin(2*np.pi*(70*v+18*np.exp(-v*30)))*np.exp(-v*17)+.5*bp(R.randn(len(v)),300,2600)*np.exp(-v*60)*2; put(cl,t0-.01,.42); put(cl*np.exp(-v*10),t0+.17,.22)
v=np.arange(int(.07*SR))/SR; wt=bp(R.randn(len(v)),700,4200)*np.exp(-((v-.012)/.007)**2)*3+np.sin(2*np.pi*(900*v+9000*v*v))*np.exp(-((v-.03)/.010)**2)*.6; put(wt,tg-.01,.34)
if C.get('voice'):
    f,a,b=C['voice']; raw=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(raw,np.float32)[::-1]; k=(NT/FPS-.25)*SR/len(x); x=np.interp(np.arange(int(len(x)*k))/k,np.arange(len(x)),x); x=np.tanh(x/(np.abs(x).max()+1e-6)*5)*.5; x=bp(x,180,1500)*(1+.15*np.sin(np.arange(len(x))/SR*31)); x*=np.minimum(1,np.minimum(np.arange(len(x)),len(x)-np.arange(len(x)))/(.1*SR)); put(x,t0+.18,.40)
sb=((u>=t1)&(u<(N/SR-.02))).astype(float); A+=sb*bp(R.randn(N),400,9000)*.10
out=C['out']; w=wave.open('/tmp/ec.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(A,-1,1)*32767).astype('<i2').tobytes()); w.close()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*K}x{H*K}','-r',str(FPS),'-i','-','-i','/tmp/ec.wav','-ac','2','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out],stdin=subprocess.PIPE); [p.stdin.write(f.tobytes()) for f in FR]; p.stdin.close(); p.wait(); print(out,len(FR)/FPS,'glitch',GF); s=[FR[NB+i] for i in(1,20,GF,NT-1)]+[FR[-1]]; cv2.imwrite('/tmp/ec.png',cv2.cvtColor(np.hstack([cv2.resize(x,(396,704),interpolation=cv2.INTER_AREA) for x in s]),cv2.COLOR_RGB2BGR))
