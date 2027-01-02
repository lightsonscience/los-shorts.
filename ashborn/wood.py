# old weathered plank: grain, splits, knots. colour (to multiply) and slope
import numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
r=np.random.default_rng(4);N=1024;w=lambda sx,sy:(lambda a:(a-a.mean())/a.std())(gf(r.standard_normal((N,N)),(sy,sx),mode='wrap'))
y,x=np.mgrid[0:N,0:N].astype(float);d=w(60,14)*10+w(160,40)*16
for kx,ky,R in((200,180,26),(690,420,34),(430,800,22),(880,880,18)):
    dx=(x-kx+N/2)%N-N/2;dy=(y-ky+N/2)%N-N/2;g=np.exp(-((dx/(R*2.6))**2+(dy/R)**2));d+=g*R*1.3*np.sign(dy+1e-6)*(1-np.exp(-(dy/R*2)**2))
yy=y+d;ring=.5+.5*np.sin(yy*2*np.pi*20/N+2.2*w(300,26)+1.1*w(120,9));ring=ring*np.clip(.55+.35*w(260,40),.1,1);fine=w(40,.8);mid=w(70,2.2)
split=np.clip((w(90,1.3)+.35*w(200,5)-1.75)*1.3,0,1);h=.32*ring**.7+.16*fine+.12*mid-1.5*split
for kx,ky,R in((200,180,26),(690,420,34),(430,800,22),(880,880,18)):
    dx=(x-kx+N/2)%N-N/2;dy=(y-ky+N/2)%N-N/2;h-=.9*np.exp(-((dx/R/.8)**2+(dy/R/.55)**2))
c=np.clip(.66+.13*(ring-.4)+.10*fine+.09*mid-.62*split+.05*w(120,90),.05,1);c=np.minimum(c,1);c-=.0
col=np.dstack([c*.90,c*.95,c])*255;cv2.imwrite('eng/tx/plank_diff_2k.jpg',np.clip(col,0,255).astype(np.uint8),[1,94])
h=gf(h,.7,mode='wrap');gx=(np.roll(h,-1,1)-np.roll(h,1,1))*1.6;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*1.6;n=np.dstack([-gx,gy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2)[:,:,None];cv2.imwrite('eng/tx/plank_nor_gl_2k.jpg',((n[:,:,::-1]*.5+.5)*255).astype(np.uint8),[1,95])
