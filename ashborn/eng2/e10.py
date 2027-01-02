from e1 import ed
import re
# no buzzing: fear is breath and posture, not a fast tremble. legs never cycle faster than the film can show
ed('motion.js',[("trem=fear*(1-.5*g)","trem=0"),("if(dt>0)d.dist+=sp*dt/cyc;","if(dt>0)d.dist+=Math.min(sp/cyc,2.7)*dt;"),
("gz=hs(Math.floor(t*3),P.ph)>.5?1:-1","gz=hs(Math.floor(t*1.3),P.ph)>.5?1:-1"),
("Math.sin(t*13+P.ph+i*PI)","Math.sin(t*9+P.ph+i*PI)")])
s=open('ep2_shots.js').read()
for a,b in [("Math.sin(t*33)","nz(t*2.1,51)"),("Math.sin(t*37)","nz(t*2.3,52)"),("Math.sin(t*31)","nz(t*1.9,53)"),("Math.sin(t*23+i)","nz(t*2+i,54)"),("Math.sin(t*23)","nz(t*2,55)"),(".25*Math.sin(t*20)",".25*Math.sin(t*9)")]: s=s.replace(a,b)
open('ep2_shots.js','w').write(s)
ed('gfx.js',[("c+=c*exp(-r*r/.05)*k*vec3(.30,.10,.12);}","c+=c*exp(-r*r/.05)*k*vec3(.30,.10,.12);}\n    if(hk.y>.01){vec2 e=(u-lc)*vec2(px.y/px.x,1.);float r=length(e),a=atan(e.y,e.x)*19.,i=floor(a),f=abs(fract(a)-.5)*2.,sd=floor(uT*12.)*7.3,q=h1(vec2(i,sd)),st=step(.52,q)*smoothstep(.55+.4*q,.0,f)*smoothstep(.20+.34*h1(vec2(i,sd+3.)),.95,r*1.5);float K=min(hk.y,1.),l=dot(c,vec3(.3,.59,.11));c=mix(c,mix(vec3(l),c,.45)*vec3(1.10,.86,.88)*(.45+1.25*smoothstep(.12,.62,l)),K*.62);c*=1.-K*.86*st;c+=vec3(.42,.015,.05)*K*st*(1.-st)*2.2*exp(-r*1.6);}")])
ed('ep2_head.js',[("NB=16,","NB=34,"),
("let HW=null;const hit=(t,th,k=1,x=.5,y=.45)=>{const a=t-th;if(a<-.001||a>1.2)return 0;const K=G.P;",
 "const CLA=new Set([76.2,78.1,80.0,85.3,87.6,89.6,93.9,200,201.8,203.4,213.7]),shel=FX.ring('#ff8f9a',.9),lift=FX.burst(110,'#201c19',{rock:1,w:.20,g:-3.5,sp:7,life:1.3,up:.5,seed:121});let HW=null;const hit=(t,th,k=1,x=.5,y=.45)=>{const a=t-th;if(a<-.001||a>1.2)return 0;const K=G.P,CL=cur&&CLA.has(cur.a)&&x.isVector3;if(CL){const e=Math.max(0,a);K.hr=Math.max(K.hr,Math.min(1,.55+.45*k)*cl(a/.03+.4)*(1-cl((a-.13)/.16)));K.lines=Math.max(K.lines,.34*k*Math.exp(-a*7));BQ.push([x.clone(),e,k*1.2,(Math.round(th*100)+311)%977]);if(a>.10)BQ.push([x.clone().add(V(hs(th,1)*2-1,hs(th,2)*1.4-.4,hs(th,3)*2-1)),a-.10,k*.8,(Math.round(th*100)+577)%977]);if(a>.22)BQ.push([x.clone().add(V(hs(th,4)*3-1.5,hs(th,5)*2-.8,hs(th,6)*3-1.5)),a-.22,k*.55,(Math.round(th*100)+733)%977]);shel(e,x,17*k,.34,cam);const g_=V(x.x,H(x.x,x.z)+.2,x.z);lift(e,g_,V(0,1,0),1.1*k)}"),
("FX.floor=-2;for(const f of[","FX.floor=-2;shel(-1,V(0,0,0),1);lift(-1,V(0,0,0));for(const f of[")])
ed('ep2_world.js',[("const people=(C,o={},Q_=[])=>{","const people=(C,o={},Q_=[],TR=[])=>{"),("if(d<2.6)continue;if(C.some(","if(d<2.6)continue;if(TR.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]))continue;if(C.some(")])
ed('ep2_shots.js',[
("const pose=(s,t,dt)=>{const ts=story(t);",r"""// nobody stands inside anybody. each body is an oval, wide across the shoulders; two that overlap are eased apart
const ALLP=()=>[...Object.values(P),man,...XP],OV=(p,dx,dz)=>{const r=p.root.rotation.y,c=Math.cos(r),s=Math.sin(r),x=dx*c-dz*s,z=dx*s+dz*c;return p.root.scale.y*1/Math.hypot(x/1.42,z/.92)};
const gapOf=(a,b)=>{const A=a.root.position,B=b.root.position;let dx=B.x-A.x,dz=B.z-A.z,l=Math.hypot(dx,dz);if(l<.01){dx=.01;dz=0;l=.01}dx/=l;dz/=l;const hy=4.4*Math.min(a.root.scale.y,b.root.scale.y),w=cl((hy-Math.abs(A.y-B.y))/1.2);return[(OV(a,dx,dz)+OV(b,dx,dz)-l)*w,dx,dz]};
const apart=()=>{const L_=ALLP().filter(p=>p.root.visible&&!p.noPush);for(let n=0;n<6;n++){let any=0;for(let i=0;i<L_.length;i++)for(let j=i+1;j<L_.length;j++){const a=L_[i],b=L_[j],[g,dx,dz]=gapOf(a,b);if(g<.01)continue;any=1;const m=a==al?.0:b==al?1:.5;for(const[p,k]of[[a,-g*m],[b,g*(1-m)]]){p.root.position.x+=dx*k;p.root.position.z+=dz*k}}if(!any)break}};
const TRK=s=>{const o=[];for(let t=s.a;t<s.b;t+=1/8){pose(s,t,0);for(const p of ALLP())if(p.root.visible&&p.root.position.y-H(p.root.position.x,p.root.position.z)<4)o.push([p.root.position.x,p.root.position.z,1.15+1.15*p.root.scale.y])}for(const c of XC)if(c.on)o.push([c.on[0],c.on[2],2.4]);return o};
window.audit=i=>{const s=SH[i];open_(i);const R={},O={};const n=p=>{for(const k in P)if(P[k]==p)return k;return p==man?'man':p==al?'aldous':p==AK?'AK':OR.includes(p)?'OR'+OR.indexOf(p):KD.includes(p)?'KD'+KD.indexOf(p):'VL'+VL.indexOf(p)},q=V(0,0,0);for(let f=Math.ceil(s.a*24-1e-6);f<Math.ceil(s.b*24-1e-6);f++){pose(s,f/24,1/24);const A=ALLP().filter(p=>p.root.visible);for(let a=0;a<A.length;a++){const p=A[a],k=n(p);p.root.updateMatrixWorld(true);const pts=[p.neck,p.handL,p.handR].map(o=>{o.getWorldPosition(q);return[q.x,q.y,q.z]});(R[k]=R[k]||[]).push(pts);for(let b=a+1;b<A.length;b++){const g=gapOf(p,A[b])[0];if(g>.12){const z=k+'/'+n(A[b]);O[z]=Math.max(O[z]||0,+g.toFixed(2))}}}}
 const J={};for(const k in R)for(let j=0;j<3;j++){const r=R[k];let c=0,m=0;for(let i=3;i<r.length;i++){const v=[0,1,2].map(h=>[0,1,2].map(a=>r[i-h][j][a]-r[i-h-1][j][a])),d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],l=v.map(a=>Math.hypot(...a));const lo=Math.min(...l);if(lo>.03&&d(v[0],v[1])<-.3*l[0]*l[1]&&d(v[1],v[2])<-.3*l[1]*l[2]){c++;m=Math.max(m,lo)}}if(c)J[k+['.head','.handL','.handR'][j]]=[c,+m.toFixed(2)]}return[s.a,O,J]};
const pose=(s,t,dt)=>{const ts=story(t);"""),
("bldDraw(s,t);{const q=BL[2]","apart();bldDraw(s,t);{const q=BL[2]"),
("C.map(c=>c[1]));","C.map(c=>c[1]),TRK(s));"),
# a parry on the run in, without breaking stride
("ald(t,0,AZ[1],0,{});kn2(OR[1],3.6,L(40,40,0),PI,2);OR[1].root.visible=true;","ald(t,0,AZ[1],0,{});{const th=88.02,b=t-th,q=b>0?Eo(b,0,.7):0,zc=L(58,17,Math.pow(cl(.42/1.95),1.15))-2.2;if(vf<=0)ez.armL.rotation.set(b<0?-2.7:L(-2.7,-.4,Eo(b,0,.12)),0,b<0?-.5:.6);kn(0,2.0+6.5*q,zc+1.5*q,0,{y:2.4*Math.sin(q*PI),T:[b>0?-.7:.3,.5*q,0],L:[b>0?-2.5:L(-2.9,-1.6,Ei(t,87.7,th)),0,0],R:[-1.4*q,0,.6],fast:3});const c=V(.6,4.3,zc+1.2);hit(t,th,.85,c);spin(b,c,V(.5,.5,-.3),1.1);arc(0,b+.08,V(0,4,zc+2),4.6,.6,-.7)}"),
])
s=open('rep.mjs').read()
if 'audit' not in s:
    s=s.replace("else if(mode=='prev')","else if(mode=='audit'){const[k,n]=arg.split('/').map(Number);for(const[i]of SH)if(i%n==k){const r=await p.evaluate(i=>audit(i),i);if(Object.keys(r[1]).length||Object.keys(r[2]).length)console.log('A',i,r[0],'clip',JSON.stringify(r[1]),'shake',JSON.stringify(r[2]))}console.log('AUDITDONE')}\nelse if(mode=='prev')");open('rep.mjs','w').write(s)
