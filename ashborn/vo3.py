# episode 3 voice: fetch the takes, cut them into lines, lay them on the film clock at an unhurried speed
import json,glob,subprocess,os,re,sys
import numpy as np
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000;sys.path.insert(0,S)
N=dict(hNaTKpScTwgfKyltXPXo='ezA',dILVX82lU7tV37vXddgD='ezB',CUSauczkAPfwJqgjzAU0='osric',i31OmKh3iGfhieXF71V9='mother',aXV7bBlz4tfiIOcN2lDI='sister',vmMSWRCwQ5TuHLUbGPwG='toa',ALND248mx1oI5Bm0cG5X='malachi',VZoeEEBU4VVKvNPyx38M='amara')
if not os.path.exists(S+'vo3/amara.mp3'):
    t=open(glob.glob('/root/.claude/projects/*/*/tool-results/toolu_015fCe2cD3p1FYtDYxKgexCF.txt')[0]).read()
    for g in json.loads(t[:t.rindex('}')+1])['generation_links']:
        k=next(n for s,n in N.items() if s in g['download_url']);subprocess.run(['curl','-sfS','-o',S+f'vo3/{k}.mp3',g['download_url']],check=True)
from vo1e_cuts import cuts
# id, file, film time it wants, words
LN=[x.split('|') for x in '''a1|ezA|1.0|In this world, if somebody you've lost calls you from the snow, you don't answer.
a2|ezA|8.2|Jin answered.
a3|ezA|12.0|We walked for five days.
a4|ezA|15.5|Four hundred dead people bowed to me in Harrow, and nobody's brought it up.
a5|ezA|24.0|This is the last home the knights have got.
a6|ezA|27.5|Forty people. Most of them are kids.
toa|toa|31.0|Did you kill it? Was it big? Does your eye hurt?
a7|ezA|35.5|Big.
os1|osric|37.5|You're thin. Sit. Eat something.
a8|ezA|40.8|That's Osric. He raised me.
a9|ezA|46.3|Nobody said anything. So I didn't either.
a10|ezA|50.5|My brother came to the gate on his own. No coat.
a11|ezA|54.3|He doesn't feel the cold either.
a12|ezA|57.5|He'd brought my old toy horse.
ma1|malachi|60.3|Give me Ezra, and everyone in there sees the spring.
a13|ezA|66.0|So they voted.
os2|osric|68.3|I'm sorry, lad. There's children here.
a14|ezA|72.2|His hand went up first.
am1|amara|75.0|No. He's ours. You can tell him I said so.
ma2|malachi|79.5|I did ask.
b1|ezB|84.0|I've fought the Order my whole life. I've never seen them scared.
b2|ezB|95.0|Then they dropped their swords, and covered their ears.
b3|ezB|100.5|It'd been under the ice the whole time. Listening.
mo1|mother|110.0|Come on, love. You'll catch your death out there.
b4|ezB|114.0|It didn't chase anybody. It called them.
b5|ezB|118.0|And they went.
si1|sister|121.5|Jin? I'm cold, Jin.
b6|ezB|124.5|Jin buried his sister nine years ago.
b7|ezB|128.0|He took his boots off so he could run.
b8|ezB|133.0|So I let the other thing out.
mo2|mother|148.0|Ezra. Come inside.
b9|ezB|150.8|It tried my mother.
b10|ezB|153.4|But it had to open its mouth to do it.
b11|ezB|161.3|Nine of the forty were left.
b12|ezB|164.2|The old man went out last. To say sorry to me.
b13|ezB|168.3|He raised me. I know that.
b14|ezB|171.3|I can't remember his name.
ma3|malachi|174.2|You didn't tell him?'''.split('\n')]
syl=lambda w:len(re.sub(r"[^aeiouy]+"," ",re.sub(r"(?<=[^aeiouy])e(s|d)?\b","",w.lower())).split())
C={}
for f in dict.fromkeys(l[1] for l in LN):
    q=[l for l in LN if l[1]==f];wt=[.45*max(1,len(re.findall(r'[.?,]',l[3])))+syl(l[3])*.2 for l in q]
    for l,c in zip(q,cuts('../vo3/'+f+'.mp3',wt)):C[l[0]]=c
y=np.zeros(178*SR,np.float32);out=[];p=-1
for i,f,t,w in LN:
    a,b=C[i];r=float(np.clip(4.3*(b-a-.1)/syl(w),.84,1)) if f[:2]=='ez' else 1.0
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',S+f'vo3/{f}.mp3','-af',f'atempo={r}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    q=np.frombuffer(o,np.float32).copy();n=576;q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);q*=.165/np.sqrt((q[np.abs(q)>.02]**2).mean())
    s=max(float(t),p+.32);d=len(q)/SR;print(i,round(a,2),round(b,2),'at',round(s,2),'late',round(s-float(t),2),'len',round(d,2),'syl/s',round(syl(w)/(d-.1),1),w[:34]);p=s+d
    k=int(s*SR);y[k:k+len(q)]+=q[:len(y)-k];out.append(dict(id=i,t=round(s,3),e=round(p,3),w=w))
y.tofile(S+'vo3/vo3.f32');json.dump(dict(lines=out),open(S+'vo3/tl3.json','w'));print('end',p)
