import sys
def ed(p,R):
    s=open(p).read()
    for a,b in R:
        if s.count(a)!=1: print('MISS',p,s.count(a),a[:90]);continue
        s=s.replace(a,b)
    open(p,'w').write(s)
if __name__=='__main__':
    ed('ep2_world.js',[("const people=(C,o={})=>{","const people=(C,o={},Q_=[])=>{"),("if(d<2.6)continue;const key","if(d<2.6)continue;if(C.some((c,i)=>{if(!Q_[i]||c.position.y>14)return false;const a=c.position,b=Q_[i],dx=b.x-a.x,dz=b.z-a.z,l2=dx*dx+dz*dz+1e-6,l=Math.sqrt(l2);if(l>20)return false;const u=cl(((x-a.x)*dx+(z-a.z)*dz)/l2,0,Math.max(0,1-2.4/l));return Math.hypot(x-a.x-dx*u,z-a.z-dz*u)<1.5}))continue;const key")])
    ed('ep2_shots.js',[("people(C.map(c=>c[0]),s.o.ppl||{zmin:-999});","people(C.map(c=>c[0]),s.o.ppl||{zmin:-999},C.map(c=>c[1]));"),
    ("look([1.6+.6*k,L(1.7,2.5,k),L(39,27,k)],[L(-.6,-1.5,k),L(2.6,3.0,k),L(18,8,k)],L(46,38,k)","look([L(1.4,-.8,k),L(3.4,2.9,k),L(37,30,k)],[L(-4.6,-7.2,k),L(2.2,2.7,k),L(24,20,k)],L(50,38,k)"),
    ("look([L(-120,-70,k),L(92,58,k),L(250,205,k)],[L(0,-6,k),L(24,34,k),-60]","look([L(46,20,k),L(120,84,k),L(262,214,k)],[L(0,-4,k),L(20,34,k),-60]"),
    ("look([x-L(4.6,3.2,k),L(1.3,2.6,k),z-L(7.0,5.4,k)],[x+.4,L(3.8,4.0,k),z+L(1,3,k)],L(50,42,k)","look([x-L(5.6,4.4,k),L(2.0,3.6,k),z-L(9.5,8.0,k)],[x+1.4,L(3.6,3.9,k),z+L(2,4,k)],L(52,46,k)"),
    ("look([x+L(5.6,4.9,k),L(2.0,3.4,k),z-L(2.2,4.0,k)],[x+L(1.3,.5,k),L(2.1,3.9,k),z],L(40,37,k)","look([x+L(7.4,5.4,k),L(2.6,3.9,k),z-L(5.0,6.2,k)],[x+L(1.0,.2,k),L(2.5,3.9,k),z],L(42,38,k)"),
    ("look([L(5.4,0,k),L(3.4,15,k),L(117,92,k)]","look([L(-5.5,0,k),L(3.0,15,k),L(118,92,k)]"),
    ("look([L(-2.6,-3.4,k),L(2.5,2.9,k),L(41,24,k)],[L(-9,-9.5,k),L(2.3,2.6,k),L(33,15,k)],L(36,32,k)","look([L(2.5,-1.5,k),L(2.0,2.9,k),L(9,11,k)],[L(-4.5,-7.4,k),L(2.4,2.6,k),L(22,21,k)],L(44,36,k)"),
    ("fo:9})});\nconst sm_","fo:11})});\nconst sm_"),
    ("look([MX+L(5.4,3.9,k),L(2.0,2.9,k),MZ-L(3.2,1.8,k)],[MX+.3,L(3.0,3.2,k),MZ+1.1],L(42,34,k)","look([MX+L(7.2,5.6,k),L(2.2,2.9,k),MZ-L(3.6,2.6,k)],[MX+.5,L(2.9,3.2,k),MZ+1.2],L(44,38,k)"),
    ("look([MX-L(3.6,2.2,k),L(2.0,2.9,k),MZ-L(4.8,2.6,k)],[MX+L(.3,.9,k),L(2.3,3.6,k),MZ+L(.8,3.6,k)],L(46,34,k)","look([MX+L(1.5,2.6,k),L(2.0,2.9,k),MZ-L(7.4,4.0,k)],[MX+L(.4,1.0,k),L(2.3,3.6,k),MZ+L(.8,3.6,k)],L(46,36,k)")])
