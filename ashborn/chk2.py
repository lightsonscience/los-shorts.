# episode 2 in film order: odd single frames, black frames, and contact sheets
import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
from edl import ORD
cv2.setNumThreads(1)
rd=lambda n:cv2.resize(cv2.imread(f'film2/{n:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4),(180,320),interpolation=cv2.INTER_AREA)
with P(3) as p:C=list(p.map(rd,ORD))
G=[cv2.resize(cv2.cvtColor(c,cv2.COLOR_BGR2GRAY),(68,120),interpolation=cv2.INTER_AREA).astype(float) for c in C]
o=[]
for i in range(1,len(G)-1):
    if ORD[i]-ORD[i-1]!=1 or ORD[i+1]-ORD[i]!=1:continue
    x,y,z=G[i-1:i+2];m=min(abs(y-x).mean(),abs(z-y).mean());k=abs(z-x).mean()
    if m>1.5 and m>1.8*k:o.append((i,ORD[i],round(m,1),round(k,1)))
print(len(ORD),'odd',o)
M=[g.mean() for g in G];print('darkest',sorted((round(m,1),i) for i,m in enumerate(M))[:8],'brightest',sorted((round(m,1),i) for i,m in enumerate(M))[-6:],'mean',round(np.mean(M),1))
I=list(range(12,len(C),36))
for s in range(3):
    J=I[s*40:(s+1)*40];T=[]
    for i in J:
        c=C[i].copy();cv2.putText(c,f'{i/24:.1f}',(4,16),0,.5,(0,255,255),1);T.append(c)
    while len(T)%10:T.append(np.zeros_like(T[0]))
    cv2.imwrite(f'st/c2_{s}.jpg',np.vstack([np.hstack(T[k:k+10]) for k in range(0,len(T),10)]))
