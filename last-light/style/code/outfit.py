"""real clothes on block bodies: every piece sits on the surface, nothing passes through the body"""
import math,kit
from kit import *
from cast import *
import props32
R9=math.pi/2
def plain(nm,skin,top,pants,hair_,face,s=1.0,cuff=None):
    r=body(nm,skin,top,pants,'#2b2a2e',face,cuff=cuff or top); hr(r['neck'],mat(hair_,.6),[((1.36,1.32,.44),(0,.04,1.17),(0,0,0),.18),((1.32,.42,.70),(0,.48,.84)),((.22,.70,.40),(-.67,.08,.90)),((.22,.70,.40),(.67,.08,.90)),((.98,.24,.30),(.1,-.56,1.14),(0,-.15,0),.08)]); setface(r,face); r['s']=s; r['root'].scale=(s,)*3; return r
def bar(n,a,b,w,d,m,P,bev=.015): 
    a,b=Vector(a),Vector(b); o=box(n,(w,d,(b-a).length),m,P,tuple((a+b)/2),bev=bev,seg=3); q=(b-a).to_track_quat('Z','Y'); o.rotation_euler=q.to_euler(); return o
def laces(r,m,sole='#e9e4d8'):
    for k in 'LR':
        Q=r['kne'+k]; [bar('lace',(-.20,-.40-.13*i,-.735-.022*i),(.20,-.40-.13*i,-.735-.022*i),.055,.05,m,Q) for i in range(3)]; box('toe',(.70,.22,.16),mat(sole,.5),Q,(0,-.64,-.95),bev=.07,seg=5)
def hoodie(r):
    T=r['torso']; c=mat('#c79a1e',.9,kind='cloth'); d=mat('#a37c14',.9,kind='cloth'); met=mat('#b9bcc2',.25,metal=1); w=mat('#efe9dc',.8,kind='cloth')
    kit.lathe('hood',[(.44,1.93),(.62,1.90),(.80,2.0),(.84,2.14),(.74,2.26),(.56,2.22),(.46,2.08)],c,T,k=44).scale=(1,.80,1)
    bar('zip',(0,-.525,.16),(0,-.525,1.93),.09,.05,d,T); [box('zt',(.055,.03,.028),met,T,(0,-.555,.22+i*.075),bev=.006,seg=2) for i in range(23)]; box('zp',(.05,.03,.15),met,T,(0,-.575,1.80),bev=.012,seg=2)
    for q in(-1,1): bar('pkt',(q*.20,-.53,.88),(q*.62,-.53,.30),.07,.05,d,T); box('pkf',(.52,.05,.50),c,T,(q*.38,-.515,.42),bev=.03,seg=3); bar('str',(q*.24,-.60,1.98),(q*.27,-.56,1.44),.042,.042,w,T); box('tip',(.055,.055,.10),met,T,(q*.27,-.56,1.40),bev=.015,seg=2); bar('strap',(q*.66,-.535,.55),(q*.60,-.54,1.96),.20,.06,mat('#26384f',.8,kind='cloth'),T,.025); box('bkl',(.24,.05,.10),met,T,(q*.645,-.575,1.02),bev=.02)
    box('pack',(1.35,.55,1.45),mat('#2f4a6b',.85,kind='cloth'),T,(0,.82,1.12),bev=.16,seg=6); box('pack2',(1.0,.22,.62),mat('#26384f',.85,kind='cloth'),T,(0,1.16,.86),bev=.09,seg=5); laces(r,w)
    for k in 'LR':
        G=r['leg'+k]; bar('seam',((-.44 if k=='L' else .44),-.02,-.15),((-.42 if k=='L' else .42),-.02,-.85),.03,.05,mat('#c08a3a',.8),G); box('knee',(.42,.05,.34),mat('#3f567a',.9,kind='cloth'),r['kne'+k],(0,-.405,-.12),bev=.02,seg=2)
def suit(r):
    T=r['torso']; c=mat('#1b1c22',.8,kind='cloth'); l=mat('#0f1013',.35); sh=mat('#cfc8b8',.8,kind='cloth'); rd=mat('#4a1013',.45); br=mat('#8d7440',.3,metal=1)
    box('shirt',(.62,.05,1.0),sh,T,(0,-.505,1.52),bev=.02); bar('tie',(0,-.545,1.86),(0,-.55,.98),.17,.05,rd,T); box('knot',(.17,.10,.15),rd,T,(0,-.56,1.88),bev=.045,seg=4)
    for q in(-1,1): bar('lap',(q*.40,-.545,1.96),(q*.12,-.555,.92),.30,.06,l,T,.025); box('ncl',(.30,.10,.20),sh,T,(q*.20,-.50,2.0),(0,q*.35,0),bev=.03); box('flap',(.46,.05,.12),l,T,(q*.55,-.535,.62),bev=.02)
    for z in(.82,.46): lathe('btn',[(0,0),(.055,0),(.055,.03),(0,.035)],br,T,(.03,-.535,z),(R9,0,0),k=20)
    [bar('chain',(.10+.06*i,-.57,.82-.10*math.sin(i*math.pi/6)),(.16+.06*i,-.57,.82-.10*math.sin((i+1)*math.pi/6)),.022,.022,br,T,.004) for i in range(6)]; box('sq',(.24,.04,.12),rd,T,(.60,-.535,1.40),bev=.02)
