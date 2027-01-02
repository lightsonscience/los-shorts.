# the finished cut of episode 2, third version, in two acts. h: the hill where episode 1 ended. c: the town and the road. n: the snow, years ago, and the dream. d: the desert
import math
ACT1=[
 ('h',300,330.2),                                   # the dead dragon talks, and Malachi is standing there
 ('c',6.95,10.45),('c',500,507.6),                  # the road down, and the river
 ('c',510,516.3),                                   # "why did he call you little brother?"
 ('c',516.3,519.0),('n',300,313.9),                 # the night he was cured
 ('c',519.0,528.3),('c',528.3,532.7),('c',535.6,544.5),
 ('c',10.45,13.2),                                  # people coming the other way
 ('c',550,586.3),                                   # the town
 ('n',320,334.3),                                   # the fort
 ('c',600,629.2)]                                   # the bell. "kneel"
ACT2=[
 ('c',629.2,672.9),('c',675.0,746.3),('c',747.2,797.4), # the fight, Tariq, what came out of Ezra, and the quiet
 ('d',800,822.2),                                   # they bury him
 ('d',830,838.4),('d',840.2,849.4),('d',854.6,862.4), # the fire, and one place empty
 ('n',340,365.6)]                                   # what he dreams
DIR={'h':'film3h','c':'film3c','n':'film3n','d':'film3d'}
fr=lambda x:math.ceil(x*24-1e-6)
TITLE=84 # frames of end title after each act
def build(P):return [(e,n) for e,a,b in P for n in range(fr(a),fr(b))]
O1,O2=build(ACT1),build(ACT2);D1,D2=len(O1)/24,len(O2)/24
T2=D1+TITLE/24 # act two starts here on the sound line
DUR=T2+D2+TITLE/24
def F(t,e='c'):
    for P,o in((ACT1,0),(ACT2,T2)):
        for q,a,b in P:
            if q==e and a-1e-6<=t<b:return o+t-a
            o+=(fr(b)-fr(a))/24
    return None
def inn(t,e='c'):return F(t,e) is not None
if __name__=='__main__':
    import json,os
    print('act one',round(D1,2),'act two',round(D2,2),'frames',len(O1)+len(O2))
    S=os.path.dirname(os.path.abspath(__file__))
    for e,d in DIR.items():
        os.makedirs(f'{S}/{d}',exist_ok=True);n=sorted({n for q,n in O1+O2 if q==e});json.dump(n,open(f'{S}/{d}/need.json','w'));print(e,len(n))
