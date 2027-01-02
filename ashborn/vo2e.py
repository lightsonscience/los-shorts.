# episode 2: the more emotional Ezra takes, fitted into the clock the film was already rendered on
import numpy as np,subprocess,json,re,importlib.util,sys
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000
src=open(S+'vo2.py').read();ns={};exec(src[:src.index('t=.0;out=[]')],ns);LN=ns['LN']
tl=json.load(open(S+'eng2/tl2.json'));L={l['id']:l for l in tl['lines']};v0=np.fromfile(S+'vo/vo2.f32',np.float32);y=v0.copy()
sys.path.insert(0,S)
sn=open(S+'snd2.py').read()
def dec(f,a=0,b=999,tempo=1):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',S+'vo/'+f,'-af',f'atempo={tempo}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout;return np.frombuffer(o,np.float32).copy()
ids=[l[0] for l in LN];new=[]
for f,f2 in (('e2a.mp3','e2a2.mp3'),('e2b.mp3','e2b2.mp3'),('e2c.mp3','e2c2.mp3')):
    G=[l for l in LN if l[1]==f];x=dec(f2);h=480;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));thr=np.percentile(e,90)*.055
    on=e>thr;seg=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+9].any():j+=1
            seg.append((i*.01,j*.01));i=j
        else:i+=1
    seg=[s for s in seg if s[1]-s[0]>.07]
    # which pauses are the ends of lines: group the pieces so each line keeps its share of the time
    n,m=len(G),len(seg);d=np.array([g[3]-g[2] for g in G]);tot=sum(b-a for a,b in seg);d=d*tot/d.sum();INF=1e9
    D=np.full((n+1,m+1),INF);P=np.zeros((n+1,m+1),int);D[0,0]=0
    for a in range(1,n+1):
        for b in range(a,m+1):
            for c in range(a-1,b):
                if D[a-1,c]<INF:
                    w=seg[b-1][1]-seg[c][0];gap=seg[c][0]-seg[c-1][1] if c else .5
                    v=D[a-1,c]+(np.log(w/d[a-1]))**2*4-min(gap,.7)*1.6
                    if v<D[a,b]:D[a,b]=v;P[a,b]=c
    b=m;cut=[]
    for a in range(n,0,-1):c=P[a,b];cut.append((seg[c][0],seg[b-1][1]));b=c
    for g,(a,b) in zip(G,cut[::-1]):new.append((g[0],f2,max(0,a-.04),b+.06,g[5]))
from edl import *
import edl
json.dump(new,open(S+'vo/cuts2e.json','w'))
out=[]
for id,f,a,b,w in new:
    l=L[id];k=ids.index(id);nx=L[ids[k+1]]['t'] if k+1<len(ids) else tl['dur'];slot=nx-l['t']-.07;r=max(1.0,(b-a)/slot);q=dec(f,a,b,r);n=min(len(q)//3,int(.012*SR));q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n)
    q*=.15/np.sqrt((q[np.abs(q)>.02]**2).mean()) if (np.abs(q)>.02).any() else 1
    i=int(l['t']*SR);j=int(nx*SR);y[i:j]=0;y[i:i+len(q)]=q[:len(y)-i];l['e']=round(l['t']+len(q)/SR,3);out.append((id,round(b-a,2),round(slot,2),round(r,2),round(len(q)/SR/len(w.split()),2)))
y.tofile(S+'vo/vo2e.f32');json.dump(tl,open(S+'eng2/tl2e.json','w'))
for o in out:print(*o,end=' | ')
