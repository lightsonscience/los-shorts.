# captions, name card, end title, sound. finish.py <frames dir> <out.mp4> [step]
import sys,json,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
S=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];step=int(sys.argv[3]) if len(sys.argv)>3 else 1
W,H,FPS,NF,END=1080,1920,24,3840,46
CUT,XN,XF=695,396,4800 # the story insert: after frame 695, 396 frames, rendered as 4800 on
NF+=XN;SH=XN/FPS
tl=[dict(o,t=o['t']+(SH if o['t']>CUT/FPS else 0),e=o['e']+(SH if o['t']>CUT/FPS else 0)) for o in json.load(open(S+'/eng/tl.json'))['lines']];tl+=[dict(o,t=o['t']+CUT/FPS,e=o['e']+CUT/FPS) for o in json.load(open(S+'/eng/tlx.json'))];tl.sort(key=lambda o:o['t']);cap=[]
CF=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',74)
for l in tl:
    if not l.get('w'):continue
    w=l['w'].split();ch=[];cur=[]
    for x in w:
        cur.append(x);end=x[-1] in '.,?!'
        if len(cur)>=4 or end and len(cur)>=2 or len(' '.join(cur))>17:ch.append(cur);cur=[]
    if cur:
        if ch and len(cur)==1 and len(ch[-1])<4 and len(' '.join(ch[-1]+cur))<20:ch[-1]+=cur
        else:ch.append(cur)
    n=[sum(len(x)+1.5 for x in c)+(2 if c[-1][-1] in '.,?!' else 0) for c in ch];t=l['t'];d=l['e']-l['t']
    for c,k in zip(ch,n):
        e=t+d*k/sum(n);cap.append([t,e,' '.join(c)]);t=e
for a,b in zip(cap,cap[1:]):
    if b[0]-a[1]<.22:a[1]=b[0]
    else:a[1]+=.18
def soft(im,r,op):
    a=np.asarray(im)[:,:,3].astype(np.float32)/255;return np.clip(cv2.GaussianBlur(a,(0,0),r)*op,0,1)
def mk(txt):
    im=Image.new('RGBA',(W,260));d=ImageDraw.Draw(im);f=CF
    while d.textlength(txt,font=f)>930:f=f.font_variant(size=f.size-3)
    d.text((W/2,130),txt,font=f,fill='white',anchor='mm',stroke_width=7,stroke_fill=(0,0,0,255));return im
def track(d,x,y,t,f,sp,fill):
    w=sum(d.textlength(c,font=f)+sp for c in t)-sp;x-=w/2
    for c in t:d.text((x,y),c,font=f,fill=fill,anchor='lm');x+=d.textlength(c,font=f)+sp
    return w
def card(a,b,fa,fb,sa,sb):
    im=Image.new('RGBA',(W,420));d=ImageDraw.Draw(im);A=ImageFont.truetype(S+'/font/c.ttf',fa);B=ImageFont.truetype(S+'/font/c.ttf',fb)
    w=track(d,W/2,160,a,A,sa,(240,240,242,255));track(d,W/2,275,b,B,sb,(206,208,212,255))
    for x in range(int(w*1.06)):
        k=1-abs(x/(w*1.06)*2-1)**3;im.putpixel((int(W/2-w*.53+x),222),(235,235,238,int(255*k)));im.putpixel((int(W/2-w*.53+x),223),(235,235,238,int(150*k)))
    return im
CC={};boss=card('THE HARROW SERAPH','The hill that breathed',66,38,5,4);title=card('ASHBORN','Episode One  ·  The Hunt',122,40,16,4)
def lay(fr,im,y,al,sh=0,s=1):
    a=np.asarray(im).astype(np.float32);h=a.shape[0];y0=int(y-h/2);r=fr[y0:y0+h]
    if sh:r*=(1-soft(im,16,1.5*sh)*al)[:,:,None]
    if s!=1:
        M=cv2.getRotationMatrix2D((W/2,h/2),0,s);a=cv2.warpAffine(a,M,(W,h),flags=cv2.INTER_LINEAR)
    k=(a[:,:,3:]/255)*al;r[:]=r*(1-k)+a[:,:,2::-1]*k
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS/step),'-i','-','-i',S+'/vo/mix.wav','-filter_complex',f'[1:a]apad=whole_dur={(NF+END)/FPS}[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-crf','20','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000','-t',str((NF+END)/FPS),'-movflags','+faststart',out],stdin=subprocess.PIPE)
last=np.zeros((H,W,3),np.uint8);miss=0
for f in range(0,NF+END,step):
    t=f/FPS
    if f<NF:
        n=f if f<CUT else f-CUT+XF if f<CUT+XN else f-XN;m=cv2.imread(f'{src}/{n:05d}.jpg')
        if m is None:miss+=1;m=last
        elif m.shape[1]!=W:m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LANCZOS4)
        last=m;fr=m.astype(np.float32)
        for a,b,x in (cap if os.environ.get('CAPS') else []): # the owner wants no captions; CAPS=1 brings them back
            if a-.03<=t<b-.03 and not 76.3<t-SH<78.4:
                im=CC.setdefault(x,mk(x));u=(t-a+.03)/.10;lay(fr,im,1330,1,.55,1+.10*max(0,1-u))
        if 76.35<t-SH<78.33:lay(fr,boss,1400,min(1,(t-SH-76.35)/.35,(78.33-t+SH)/.25),.9)
    else:
        fr=np.zeros((H,W,3),np.float32);u=(f-NF)/FPS;lay(fr,title,930,min(1,u/.25,max(0,(END/FPS-u)/.35)),0,1+.02*u)
    ff.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
ff.stdin.close();ff.wait();print('missing',miss,'caps',len(cap))
