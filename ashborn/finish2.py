# episode 2: frames in film order, the dragon's name card, end title, sound. no captions. finish2.py <frames> <out> [step]
import os,sys,subprocess
S=os.path.dirname(os.path.abspath(__file__));s=open(S+'/finish.py').read()
a=s.index('tl=[dict(o');b=s.index('def soft(')
s=s[:a]+'cap=[]\n'+s[b:]
def r(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x[:60]);s=s.replace(x,y)
r('NF,END=1080,1920,24,3840,46','NF,END=1080,1920,24,4258,54')
r("CUT,XN,XF=695,396,4800 # the story insert: after frame 695, 396 frames, rendered as 4800 on\nNF+=XN;SH=XN/FPS\n","""import sys as _y;_y.path.insert(0,S);from edl import ORD
ORD=[n for n in ORD if os.path.exists(f'{src}/{n:05d}.jpg')] if os.environ.get('PART') else ORD
NF=len(ORD)-52 # the end title takes the last two seconds, so the whole film stays under 2:58
""")
r("n=f if f<CUT else f-CUT+XF if f<CUT+XN else f-XN;m=","n=ORD[f];m=")
r("card('THE HARROW SERAPH','The hill that breathed',66,38,5,4)","card('THE VESPER OF HARROW','It answers prayers',60,38,4,4)")
r("Episode One  ·  The Hunt","Episode Two  ·  Ashfall")
r("        for a,b,x in (cap if os.environ.get('CAPS') else []): # the owner wants no captions; CAPS=1 brings them back\n            if a-.03<=t<b-.03 and not 76.3<t-SH<78.4:\n                im=CC.setdefault(x,mk(x));u=(t-a+.03)/.10;lay(fr,im,1330,1,.55,1+.10*max(0,1-u))\n","")
r("if 76.35<t-SH<78.33:lay(fr,boss,1400,min(1,(t-SH-76.35)/.35,(78.33-t+SH)/.25),.9)","if 114.4<n/FPS<117.7:lay(fr,boss,1400,min(1,(n/FPS-114.4)/.35,(117.7-n/FPS)/.25),.9)")
r("/vo/mix.wav","/vo/mix2.wav")
exec(compile(s,'finish2','exec'))
