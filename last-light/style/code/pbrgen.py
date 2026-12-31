"""tileable PBR maps made from noise: base colour, roughness, height. nothing downloaded"""
import numpy as np,cv2
N=1024
def fn(seed,b=2.0,lo=1,ax=(1,1)):
    R=np.random.RandomState(seed); fx=np.fft.fftfreq(N)[None]*N/ax[0]; fy=np.fft.fftfreq(N)[:,None]*N/ax[1]; f=np.hypot(fx,fy); f[f<lo]=1e9; z=np.fft.ifft2(np.fft.fft2(R.randn(N,N))/f**(b/2)).real; z-=z.mean(); z/=z.std(); return np.clip(z*.18+.5,0,1)
def st(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def col(m,*C):
    k=np.linspace(0,1,len(C)); C=np.array([[int(c[i:i+2],16) for i in(1,3,5)] for c in C],float); return np.dstack([np.interp(m,k,C[:,i]) for i in range(3)])
def save(n,c,r,h): cv2.imwrite(f'pbr/{n}_c.png',np.clip(c[...,::-1],0,255).astype(np.uint8)); cv2.imwrite(f'pbr/{n}_r.png',(np.clip(r,0,1)*255).astype(np.uint8)); cv2.imwrite(f'pbr/{n}_h.png',(np.clip(h,0,1)*65535).astype(np.uint16))
# plaster: damp, old, coming off
a=fn(1,2.4); b=fn(2,1.4,8); c=fn(3,2.8,2,(1,4)); pit=st(fn(4,1.2,30),.70,.82); peel=st(a*.7+b*.3,.60,.64)
C=col(np.clip(b*.7+a*.3,0,1),'#5d625a','#7f857a','#9ba092'); C=C*(1-.45*st(c,.52,.80))[...,None]; C=C*(1-peel[...,None])+col(b,'#4b4238','#6e6252')*peel[...,None]; save('plaster',C,.72+.2*b-.22*st(c,.55,.8),.6+.15*b-.28*peel-.2*pit)
# glazed tile: crazing and grime
a=fn(11,2.2); b=fn(12,1.3,10); cr=1-st(np.abs(fn(13,1.9,5)-.5),.0,.010); g=st(fn(14,2.6,1,(1,3)),.50,.80)
C=col(a,'#2f4a44','#3f625a','#547a70'); C*=(1-.5*cr*.8-.50*g)[...,None]; save('tile',C,.13+.12*b+.45*g+.2*cr,.6+.05*a-.1*cr)
# worn stone floor
a=fn(21,2.0); b=fn(22,1.2,12); s=1-st(np.abs(fn(23,1.6,3,(5,1))-.5),0,.012); w=st(fn(24,2.7),.45,.70)
C=col(np.clip(a*.6+b*.4,0,1),'#5a564e','#7c776c','#a09a8c'); save('stone',C*(1-.30*w)[...,None],.20+.20*b+.28*w+.15*s,.6+.12*b-.10*s)
# painted wood door: brush lines, chips showing wood
a=fn(31,2.0,2,(1,12)); b=fn(32,1.3,8); ch=st(fn(33,1.7,4),.665,.69); d=st(fn(34,2.7,1,(1,3)),.5,.8)
C=col(a*.6+b*.4,'#4a1f1b','#6b2d25','#823a2e')*(1-.42*d)[...,None]; C=C*(1-ch[...,None])+col(a,'#5b4028','#8f6a44')*ch[...,None]; save('door',C,.34+.18*b+.3*ch+.12*d,.62+.14*a-.30*ch)
# brass
a=fn(41,2.0); b=fn(42,1.2,14); save('brass',col(a,'#5a4322','#9a7538','#c79c50'),.22+.35*st(a,.45,.7)+.1*b,.5+.08*b)
