import cv2,numpy as np,sys,glob
S='/tmp/claude-0/s/337099311801/scratchpad/st/';r=[]
for a in sys.argv[2:]:
    m=cv2.imread(S+a+'.jpg')
    if m is None: m=np.zeros((640,360,3),np.uint8)
    m=cv2.resize(m,(360,640),interpolation=cv2.INTER_AREA);cv2.putText(m,a,(6,20),0,.6,(0,255,255),2);r.append(m)
n=int(sys.argv[1])
while len(r)%n:r.append(np.zeros((640,360,3),np.uint8))
cv2.imwrite(S+'../b.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
