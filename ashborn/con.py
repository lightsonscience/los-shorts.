import cv2,numpy as np,glob,sys
S='/tmp/claude-0/s/337099311801/scratchpad/';d,a,b,st,n=sys.argv[1],*map(int,sys.argv[2:6])
F=[f for f in sorted(glob.glob(S+d+'/0*.jpg')) if a<=int(f[-9:-4])<b][::st]
T=[cv2.putText(cv2.resize(cv2.imread(f),(150,267),interpolation=cv2.INTER_AREA),f[-9:-4],(3,14),0,.42,(0,255,255),1) for f in F]
while len(T)%n:T.append(T[0]*0)
cv2.imwrite(S+'b.jpg',np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]));print(len(F))
