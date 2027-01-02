# the finished cut of episode 2: which stretches of the story and insert clocks are in the film, in order
import math
KEEP=[(0,80.0),(200.0,205.6),(80.0,132.1),(213.7,236.3),(132.1,170.43)]
CUT=[(15.3, 20.1), (46.45, 48.3), (62.6, 63.85), (75.35, 76.2), (96.6, 99.7), (117.8, 118.0), (140.7, 141.0), (145.5, 146.6), (150.45, 152.5), (152.5, 155.9), (162.1, 164.1)]
DROP=[6,16,35,54,55,58,64,65]
SEG=[]
for a,b in KEEP:
    for c,d in CUT:
        if a<=c and d<=b:
            if c>a:SEG.append((a,c))
            a=d
    if b>a:SEG.append((a,b))
fr=lambda x:math.ceil(x*24-1e-6)
ORD=[n for a,b in SEG for n in range(fr(a),fr(b))]
DUR=len(ORD)/24
def inn(t):return any(a-1e-6<=t<b for a,b in SEG)
def F(t):
    # story or insert time to film time. a moment that was cut lands on the edit that replaced it
    o=0;best=None
    for a,b in SEG:
        n=(fr(b)-fr(a))/24
        if a-1e-6<=t<b:return o+t-a
        if t>=b and (b>=200)==(t>=200):best=o+n
        o+=n
    if t>=170.43 and t<200:return DUR
    return best if best is not None else 0
if __name__=='__main__':print('frames',len(ORD),'seconds',round(DUR,2),SEG)
