# episode 1: the more emotional Ezra takes, fitted into the clock the finished film runs on
import numpy as np,subprocess,json
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000
src=open(S+'vo.py').read();ns={};exec(src[:src.index('t=.0;out=[]')],ns);LN=ns['LN'];rd=ns['rd']
tl=json.load(open(S+'eng/tl.json'));L=tl['lines'];assert [l['id'] for l in L]==[l[0] for l in LN]
def dec(f,a=0,b=999,tempo=1):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',S+'vo/'+f,'-af',f'atempo={tempo}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout;return np.frombuffer(o,np.float32).copy()
def cuts(f2,d):
    # which pauses are the ends of lines: group the pieces so each line keeps its share of the time
    x=dec(f2);h=480;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));on=e>np.percentile(e,90)*.055;seg=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+6].any():j+=1
            seg.append((i*.01,j*.01));i=j
        else:i+=1
    seg=[s for s in seg if s[1]-s[0]>.07];n,m=len(d),len(seg);d=np.array(d);d=d*sum(b-a for a,b in seg)/d.sum();INF=1e9
    D=np.full((n+1,m+1),INF);P=np.zeros((n+1,m+1),int);D[0,0]=0
    for a in range(1,n+1):
        for b in range(a,m+1):
            for c in range(a-1,b):
                if D[a-1,c]<INF:
                    w=seg[b-1][1]-seg[c][0];gap=seg[c][0]-seg[c-1][1] if c else .5
                    v=D[a-1,c]+(np.log(w/d[a-1]))**2*4-min(gap,.7)*1.6
                    if v<D[a,b]:D[a,b]=v;P[a,b]=c
    b=m;r=[]
    for a in range(n,0,-1):c=P[a,b];r.append((max(0,seg[c][0]-.04),seg[b-1][1]+.06));b=c
    return r[::-1]
def fit(f,a,b,slot):
    r=max(1.0,(b-a)/slot);q=dec(f,a,b,r);n=min(len(q)//3,int(.012*SR));q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);return q/np.sqrt((q[np.abs(q)>.02]**2).mean()),r
NEW={'ep1_opening_timed.mp3':'e1o2.mp3','ez2.mp3':'e1b2.mp3','ez3.mp3':'e1c2.mp3','ez4.mp3':'e1d2.mp3'};C={}
for f,f2 in NEW.items():
    G=[l for l in LN if l[1]==f and l[0]!='ash']
    for g,c in zip(G,cuts(f2,[g[3]-g[2] for g in G])):C[g[0]]=(f2,)+c
y=np.zeros(int(tl['dur']*SR),np.float32);log=[]
for k,(l,g) in enumerate(zip(L,LN)):
    id,f,a,b,_,w=g;i=int(l['t']*SR)
    if id in C:
        nx=min([m['t'] for m in L if m['t']>l['t']+.02] or [tl['dur']]);q,r=fit(*C[id],nx-l['t']-.06);q*=.15;l['e']=round(l['t']+len(q)/SR,3);log.append((id,round(C[id][1],2),round(C[id][2],2),round(r,2)))
    else:
        q=rd(f,a,b,1.08 if f=='ep1_jin.mp3' else 1);q*=(.11 if id=='mal1' else .15)/np.sqrt((q[np.abs(q)>.02]**2).mean())
    y[i:i+len(q)]+=q[:len(y)-i]
y.tofile(S+'vo/vo1e.f32');json.dump(tl,open(S+'eng/tl1e.json','w'))
# the backstory that was cut in, on its own sixteen and a half second clock
X=json.load(open(S+'eng/tlx.json'));s=np.zeros(int(16.5*SR),np.float32);c=cuts('e1x2.mp3',[x['e']-x['t'] for x in X])
for k,x in enumerate(X):
    q,r=fit('e1x2.mp3',*c[k],(X[k+1]['t'] if k<6 else 16.45)-x['t']-.06);i=int(x['t']*SR);s[i:i+len(q)]+=q[:len(s)-i]*.17;x['e']=round(x['t']+len(q)/SR,3);log.append(('x%d'%k,round(c[k][0],2),round(c[k][1],2),round(r,2)))
s.tofile(S+'vo/vo1x.f32');json.dump(X,open(S+'eng/tlx1e.json','w'))
print(*[' '.join(map(str,o)) for o in log],sep=' | ');print('fastest',sorted(log,key=lambda o:-o[3])[:5])
