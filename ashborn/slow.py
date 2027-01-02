# Ezra's lines at an unhurried speed with real pauses, on the finished film's timeline, for both episodes.
# Lines the picture already shows are left out to make the room. No line ever plays faster than it was spoken.
import json,sys,subprocess,re
import numpy as np
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000;sys.path.insert(0,S);GAP=.28;EP=int(sys.argv[1])
def dec(f,a,b,r=1):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',S+'vo/'+f,'-af',f'atempo={r}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    q=np.frombuffer(o,np.float32).copy();n=min(len(q)//3,576);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);return q/np.sqrt((q[np.abs(q)>.02]**2).mean())
if EP==1:
    import contextlib,io
    with contextlib.redirect_stdout(io.StringIO()):
        g={};exec(open(S+'vo1e.py').read(),g)
    C=dict(g['C']);X=json.load(open(S+'eng/tlx.json'));I=695/24
    for k,c in enumerate(g['c']):C['x%d'%k]=('e1x2.mp3',)+tuple(c)
    old=json.load(open(S+'eng/tl.json'))['lines'];L=[dict(l,o=l['t'],t=l['t']+(16.5 if l['t']>I else 0)) for l in old]+[dict(id='x%d'%k,t=x['t']+I,e=0,w=x['w']) for k,x in enumerate(X)]
    DROP='b7 b9 c8 a4 a5 a10 b1 b5 b12 b18 x6 c6 c10 d4 d14 d18'.split();DUR=178.41;base=g['y'];free={'sera3','mal1'}
else:
    from edl import *
    C={c[0]:tuple(c[1:4]) for c in json.load(open(S+'vo/cuts2e.json'))};L=[dict(l,o=l['t'],t=F(l['t']),) for l in json.load(open(S+'eng2/tl2.json'))['lines'] if inn(l['t'])]
    DROP='a5 a7 b2 b10 b11 b18 c13'.split();base=np.fromfile(S+'vo/vo2.f32',np.float32);old=json.load(open(S+'eng2/tl2.json'))['lines'];free=set()
from vo1e_cuts import cuts
B={1:[('e1p.mp3','a1 a2 a3 a6 a7 a8 a9 a11 a13 b2 b3 x0 x1 x2 x3 x4 x5 b4 b6 b7 b8 b10 b11 b13 b14 b15 b16 b17 b19'),('e1q.mp3','c1 c2 c3 c4 c5 c7 c9 c11 c12 c13 d1 d2 d3 d5 d6 d7 d8 d9 d10 d11 d12 d13 d15 d16 d17 d19 d20 d21')],
   2:[('e2p.mp3','a1 a2 a3 a4 a6 a9 a10 a11 a12 a13 a14 b1 b3 b5 b6 b7 b8 b12 b13 b14'),('e2q.mp3','b15 b16 b17 b19 b20 b23 c1 c2 c3 c4 c5 c6 c7 c8 c9 c10 c11 c12 c17 c18 c20 c21')]}[EP]
CO=C;C={}
for f,ids in B:
    ids=ids.split()
    for i,c in zip(ids,cuts(f,[CO[i][2]-CO[i][1] for i in ids])):C[i]=(f,)+tuple(c)
assert not [l['id'] for l in L if l['id'] in CO and l['id'] not in C and l['id'] not in DROP],[l['id'] for l in L if l['id'] in CO and l['id'] not in C and l['id'] not in DROP]
print('cuts',{i:(round(c[1],2),round(c[2],2)) for i,c in C.items()})
old={l['id']:l for l in old};L=sorted([l for l in L if l['id'] not in DROP],key=lambda l:l['t']);A=[l for l in L if l['id'] not in free];bad=[]
def plan(rate):
    for l in A:
        l['d']=(C[l['id']][2]-C[l['id']][1])/rate[l['id']] if l['id'] in C else old[l['id']]['e']-old[l['id']]['t']
    nx=DUR
    for l in A[::-1]:
        l['s']=min(l['t']+(.1 if l['id']=='c12' else 0),nx-GAP-l['d']) if l['id'] in C else l['t'];nx=l['s']
    p=-GAP;miss=[]
    for l in A:
        if l['s']<p+GAP-.001:
            if l['id'] in C:l['s']=p+GAP
            else:miss.append((l['id'],round(p+GAP-l['s'],2)))
        p=l['s']+l['d']
    return miss
W={l['id']:len(re.sub(r"[^aeiouy]+"," ",re.sub(r"(?<=[^aeiouy])e(s|d)?\b","",l['w'].lower())).split()) for l in A if l['id'] in C} # roughly the syllables
rate={i:float(np.clip(4.35*(C[i][2]-C[i][1]-.1)/W[i],.76,.94)) if i in W else .94 for i in C};r0=dict(rate);m=plan(rate)
for _ in range(30): # only where there is no room: back toward the speed it was spoken at, never past it
    if not m:break
    for id,_x in m:
        k=[l['id'] for l in A].index(id)-1
        while k>=0 and A[k]['id'] in C:rate[A[k]['id']]=min(.97,rate[A[k]['id']]+.01);k-=1
    m=plan(rate)
y=np.zeros(int(DUR*SR)+SR,np.float32);out=[]
for l in L:
    if l['id'] in C:q=dec(*C[l['id']],rate[l['id']])*.165*(1.45 if (EP,l['id'])==(1,'d9') else 1);s=l['s']
    else:
        o=old[l['id']];s=l['t']
        if EP==1: # from the actor's own file: the old mix has Ezra's earlier take under the laugh and under Sera's scream
            n=next(x for x in g['LN'] if x[0]==l['id']);q=g['rd'](n[1],n[2],n[3],1.08 if n[1]=='ep1_jin.mp3' else 1)*1.;q*=(.11 if l['id']=='mal1' else .15)/np.sqrt((q[np.abs(q)>.02]**2).mean())
        else:q=base[int((o['t']-.005)*SR) if o['t']>.01 else 0:int((o['e']+.01)*SR)].copy()
        if l['id'] not in free:q*=.165/np.sqrt((q[np.abs(q)>.02]**2).mean())
    if l['id']=='mal1': # the laugh starts alone, then drops back when Ezra speaks over it
        u=next(x for x in L if x['id']=='d17')['s']-s;q*=np.interp(np.arange(len(q))/SR,[u-.15,u+.1],[1,.4]).astype(np.float32)
    i=int(s*SR);y[i:i+len(q)]+=q[:len(y)-i];out.append(dict(id=l['id'],t=round(s,3),e=round(s+len(q)/SR,3),w=l['w']))
y.tofile(S+f'vo/slow{EP}.f32');json.dump(out,open(S+f'eng/slow{EP}.json','w'))
print('no room',m);print('moved',[(l['id'],round(l['s']-l['t'],2)) for l in A if abs(l['s']-l['t'])>.3]);print('sped back',{i:(round(r0[i],2),round(rate[i],2)) for i in rate if i in W and rate[i]>r0[i]+.03});print('syll/s',sorted([(round(W[l['id']]/(l['d']-.1),1),l['id']) for l in A if l['id'] in W],reverse=True)[:8]);print('over .94',{i:round(r,2) for i,r in rate.items() if r>.945 and i not in DROP})
