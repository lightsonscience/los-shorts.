// how everybody moves. feet stay where they are put, joints bend, everything heavy arrives late
import * as T from 'three'; import {sway} from './garb.js';
const PI=Math.PI,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),L=(a,b,t)=>a+(b-a)*t,sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},hs=(a,b=0)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)},V=(x,y,z)=>new T.Vector3(x,y,z);
const nz=(t,s)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return L(hs(i,s),hs(i+1,s),u)*2-1}; // smooth noise -1..1
export const EL=-.60,KN=-1.0,AN=-1.62; const A_=1.0,B_=.62;
const MOOD={fear:1,shock:.85,scream:.8,worry:.45,sad:.25,shut:.5,angry:.35};
const spring=(s,k,tg,w,z,dt)=>{let q=s[k];if(!q){s[k]=[tg,0];return tg}const n=Math.max(1,Math.ceil(dt*w/.35)),h=dt/n;for(let i=0;i<n;i++){q[1]+=(w*w*(tg-q[0])-2*z*w*q[1])*h;q[0]+=q[1]*h}return q[0]};
const _q=new T.Quaternion(),_m=new T.Matrix4(),_a=V(0,0,0),_b=V(0,0,0);
// two bones, one target. the knee always goes forward
function two(g,lo,d,A,B,s){let D=cl(d.length(),Math.abs(A-B)+.06,(A+B)*.998);const be=PI-Math.acos(cl((A*A+B*B-D*D)/(2*A*B),-1,1)),y=A+B*Math.cos(be),z=-s*B*Math.sin(be),k=D/Math.max(.001,d.length()),ph=Math.asin(cl(d.x*k/y,-1,1)),y2=-Math.cos(ph)*y;const th=Math.atan2(d.z*k,d.y*k)-Math.atan2(z,y2);g.rotation.set(th,0,ph);lo.rotation.set(s*be,0,0);return[th+s*be,ph]}
function leg(P,k,fx,fy,fz,pitch){const g=P['leg'+k],h=P.hip;_m.compose(h.position,_q.setFromEuler(h.rotation),_b.set(1,1,1));_a.set(g.position.x,g.position.y,g.position.z).applyMatrix4(_m);const hl=pitch<0?.42*Math.sin(-pitch)+.02:.75*Math.sin(pitch)*.62,sz_=pitch>0?.20*Math.sin(pitch):0;_b.set(fx,.38+fy+hl*(fy>.12?.55:1),fz+sz_).sub(_a).applyQuaternion(_q.clone().invert());const[a,ph]=two(g,P['shin'+k],_b,A_,B_,1);P['foot'+k].rotation.set(-a-h.rotation.x+pitch,0,-ph*.8)}
// a hand that has to be somewhere exact: on a chain, on a face, on a strap. measured from the feet
const arm=(P,k,to,w)=>{const g=P['arm'+k],f=P['fore'+k],r0=g.rotation.clone(),e0=f.rotation.x;P.torso.updateWorldMatrix(true,false);_a.set(to[0],to[1],to[2]);P.root.localToWorld(_a);P.torso.worldToLocal(_a);_a.sub(g.position);two(g,f,_a,.60,.84,-1);if(w<1){for(const a of['x','y','z'])g.rotation[a]=L(r0[a],g.rotation[a],w);f.rotation.x=L(e0,f.rotation.x,w)}};
// where a foot is, p of the way through its stride. six tenths on the ground, four in the air
const step=(p,A,lift)=>{if(p<.6){const u=p/.6;return[A*(1-2*u),p>.42?.20*sm(.42,.6,p):0,p<.10?-.34*(1-p/.10):p>.40?.62*sm(.40,.6,p):0,1]}const q=(p-.6)/.4,e=q*q*(3-2*q);return[-A+2*A*e,.20*(1-q)*(1-q)+lift*Math.sin(PI*Math.min(1,q*1.05)),L(.62,-.34,sm(0,.85,q)),0]};
export function rig(P,o){ const mon=!!o.v; P.dyn=null;P.elb={};P.grip={};P.still=mon?.08:1;
 P.idle=t=>{P.legL.rotation.set(0,0,0);P.legR.rotation.set(0,0,0);P.hip.rotation.set(0,0,0);P.hip.position.set(0,2,0);P.torso.rotation.set(0,0,0);P.torso.position.y=0;P.neck.rotation.set(0,0,0);P.armL.rotation.set(0,0,0);P.armR.rotation.set(0,0,0);P.elb={};P.grip=P.sword&&P.sword.visible?{L:1}:{};P.stance=null;P.air=0;P.human=0;P.gaze=null;P.fast=0;P.reach=null;P.exact=0;P.steps=0;P.shuf=0;P.slide=0;P.knee=null;P.tired=0};
 P.walk=(d,a=1)=>{P.wd=d}; 
 P.finish=(t,dt)=>{ const r=P.root,s=r.scale.y,pos=r.position; let d=P.dyn; const ry=r.rotation.y; const fresh=!d||d.off; if(fresh){d=P.dyn={s:{},p:pos.clone(),v:V(0,0,0),dist:hs(P.ph)*3,ry,n:0,drag:V(0,0,0)}} else if(dt>0){const v=pos.clone().sub(d.p).multiplyScalar(1/dt);if(d.n==0)d.v.copy(v);const f=1-Math.exp(-dt*16);d.v.lerp(v,f);d.p.copy(pos);d.n++;const w=V(d.v.x,d.v.y,d.v.z);d.drag.lerp(w,d.n==1?1:1-Math.exp(-dt*5.5))}
  const S=d.s,T_=t+P.ph,mono=mon&&!P.human,live=mono?0:1,fear=live*(MOOD[P.ex]||0),c=Math.cos(ry),q=Math.sin(ry),vx=(d.v.x*c-d.v.z*q)/s,vz=(d.v.x*q+d.v.z*c)/s,sp=Math.hypot(vx,vz),airborne=P.air||Math.abs(d.v.y)>1.2*s||Math.abs(r.rotation.x)>.5; d.lv=[vx,d.v.y/s,vz];
  const lg=[P.legL.rotation,P.legR.rotation].some(e=>e.x||e.z),free=k=>{const e=P['arm'+k].rotation;return!(e.x||e.y||e.z)},fL=free('L'),fR=free('R');
  // ---- walking is worked out from how far the body really went, so a foot on the ground never slides
  let g=airborne||lg||P.slide||(mono&&!P.steps)?0:sm(.25,1.1,sp); g=spring(S,'g',g,14,1,dt); g=cl(g); const run=sm(5.2,8.5,sp),cyc=L(L(2.3,3.5,sm(.8,5,sp)),5.4,run); if(dt>0)d.dist+=Math.min(sp/cyc,2.7)*dt; const ph=((d.dist%1)+1)%1,ux=sp>.01?vx/sp:0,uz=sp>.01?vz/sp:1,A=.30*cyc;
  const br=mono?0:Math.sin(T_*(2.1+1.6*(P.tired||0)+fear*3.4))*(.6+.4*Math.sin(T_*.31)),bA=(.030+.022*fear)*live; // breath
  const w=live*(1-g), sh=w*.21*nz(t*.78+P.ph,1)*(P.stance?.75:1), trem=0,tk=cl(spring(S,'tk',/talk|scream/.test(P.ex||'')?1:0,7,1,dt))*live;
  const H=P.hip,base=H.position.y,N=P.neck.rotation,To=P.torso.rotation;
  const bob=-.055-.04*run+(.055+.05*run)*Math.cos(ph*4*PI+.35)-.03*run;
  H.position.x+=sh+g*.07*Math.sin(ph*2*PI+.9)*Math.abs(uz); H.position.y=base-(airborne?0:.045)*(1-g)-Math.abs(sh)*.25+g*bob+(.026+.050*(P.tired||0))*br-w*.07*(.5+.5*nz(t*.6+P.ph,17)); H.rotation.z+=-sh*.30+g*.045*Math.sin(ph*2*PI+.9); H.rotation.y+=g*(-.13-.08*run)*Math.cos(ph*2*PI)*uz; H.rotation.x+=g*(.035+.20*run)*uz;
  To.z+=sh*.42-g*.05*Math.sin(ph*2*PI+.9);To.y+=w*.17*nz(t*.68+P.ph,2)+g*(.24+.14*run)*Math.cos(ph*2*PI)*uz;To.x+=w*.06*nz(t*.75+P.ph,3)+(.026+.055*(P.tired||0))*br+.05*(P.tired||0)*w+.05*tk*Math.sin(t*5.2+P.ph)+g*.02*Math.cos(ph*4*PI)+.05*fear*w+.008*trem*Math.sin(t*41+P.ph);
  N.y+=w*P.still*(.30*nz(t*.80+P.ph,4)+.10*fear*nz(t*1.1+P.ph,5))-To.y*.62*(g>.01?g:.3)-H.rotation.y*.7;N.x+=w*.10*nz(t*.85+P.ph,6)+tk*.055*Math.sin(t*7.3+P.ph)-g*.02*Math.cos(ph*4*PI)-H.rotation.x*.6-.03*fear;N.z+=w*.07*nz(t*.5+P.ph,7)-To.z*.6+.007*trem*Math.sin(t*37+P.ph*2);
  if(mono)N.z+=.075*nz(t*.16+P.ph,8);
  // arms hang, and swing against the legs
  const sw=Math.cos(ph*2*PI); for(const[k,si,fr]of[['L',-1,fL],['R',1,fR]]){const e=P['arm'+k].rotation;if(fr){const m=si*sw*uz;const gs=tk*(si>0?1:.45)*(.5+.5*Math.sin(t*3.1+P.ph+si));e.x=-.04+w*.15*nz(t*.95+P.ph,9+si)-.05*(P.tired||0)*br-.06*fear-.55*gs+g*m*(.48+.45*run);e.z=si*(.10+.05*fear*w+.012*br)+g*si*.03;if(P.elb[k]==null)P.elb[k]=.20+.20*w*nz(t*.6+P.ph,12+si)+.85*gs+.42*fear*w+g*(.22+.9*run+Math.max(0,-m)*.35)}else if(P.elb[k]==null){const fw=sm(.5,1.3,-e.x);P.elb[k]=L(.26,.16,fw)}e.x+=trem*.016*Math.sin(t*(39+si)+si);e.z+=trem*.014*Math.sin(t*(43-si)+2);}
  // ---- everything arrives late, and a little past
  const J=(key,e,wn,z)=>{for(const a of['x','y','z'])e[a]=spring(S,key+a,e[a],wn,z,dt)}; const fast=P.fast||1; J('aL',P.armL.rotation,17*fast,.62);J('aR',P.armR.rotation,17*fast,.62);J('to',To,13*fast,.68);J('hi',H.rotation,13*fast,.75);J('nk',N,mono?24:9.5*fast,mono?1:.80);if(!P.exact){H.position.y=spring(S,'hy',H.position.y,20*fast,.62,dt);H.position.x=spring(S,'hx',H.position.x,14,.9,dt);H.position.z=spring(S,'hz',H.position.z,14,.8,dt)}
  {const y=spring(S,'yw',ry,mono?26:8.5,.85,dt);N.y+=cl(y-ry,-.7,.7)*.8} // the head turns after the body
  for(const[k,si]of[['L',-1],['R',1]]){const el=spring(S,'el'+k,P.elb[k],16*fast,.65,dt);P['fore'+k].rotation.x=-cl(el,0,2.4);const e=P['arm'+k].rotation,fw=sm(.4,1.2,-e.x),hd=P['hand'+k];hd.rotation.set(.10*Math.sin(T_*.9+si)*live*.5+.06*trem*Math.sin(t*47+si),si*1.15*(1-fw)*(P.grip[k]!=null?0:1),0);let gr=P.grip[k];if(gr==null)gr=.34+.22*live*Math.max(0,nz(t*.55+P.ph,20+si))+.16*fear-.10*run+.9*run;gr=spring(S,'gr'+k,gr,12,.9,dt);P['fg'+k].rotation.x=cl(gr)*1.45;P['ft'+k].rotation.x=cl(gr)*1.55;P['arm'+k].position.y=1.62+(.022*br+.03*fear)*live;if(P['pau'+k])P['pau'+k].rotation.x=-e.x*.42}
  if(P.reach)for(const k of['L','R'])if(P.reach[k]){const R=P.reach[k];arm(P,k,R,R[3]??1);P['hand'+k].rotation.y*=.3}
  P.torso.scale.set(1+bA*.35*br,1,1+bA*br); P.neck.position.y=2+.012*br;
  // ---- feet
  if(!airborne&&!lg){const sf=P.shuf||0,st=P.stance||[[-.5-.03,.05],[.5+.05,-.06]],yl=0;for(const[k,i,off]of[['L',0,0],['R',1,.5]]){const[u,y,pi]=step((ph+off)%1,A,.16+.22*run),sx=st[i][0],sz=st[i][1];leg(P,k,L(sx,(i?.44:-.44)+u*ux,g),y*g+sf*.16*Math.max(0,Math.sin(t*9+P.ph+i*PI)),L(sz,u*uz,g),pi*g*Math.sign(uz||1))}}
  else if(lg){for(const[k,si]of[['L',-1],['R',1]]){P['shin'+k].rotation.x=spring(S,'kn'+k,P.knee??(.28+.16*Math.sin(t*2.1+si)+.3*cl(-P['leg'+k].rotation.x)),12,.7,dt);P['foot'+k].rotation.x=.30}}
  else{for(const[k,si]of[['L',-1],['R',1]]){P['leg'+k].rotation.set(-.10+.08*Math.sin(t*1.9+si*1.4),0,si*.04);P['shin'+k].rotation.x=.34+.14*Math.sin(t*2.2+si);P['foot'+k].rotation.x=.35}}
  P.step={ph,g,A,cyc,sp,run};
  // ---- hair, pouches: behind the body
  const ax=spring(S,'sx',cl(vx,-9,9),7,.35,dt)-vx,az=spring(S,'sz',cl(vz,-9,9),7,.35,dt)-vz,ay=spring(S,'sy',H.position.y,9,.25,dt)-H.position.y; P.hair.rotation.set(cl(-az*.010+ay*.25,-.09,.09),cl((spring(S,'hq',N.y,10,.35,dt)-N.y)*.25,-.10,.10),cl(ax*.010,-.08,.08)); if(P.sw)P.sw.forEach((w_,i)=>{w_.rotation.set(cl(az*.05+ay*1.6+.03*Math.sin(t*2+i)*live,-.55,.55),0,cl(-ax*.05+.05*Math.sin(t*1.7+i*2)*live*.5,-.5,.5))});
  // ---- the face: eyes move, blinks come when they come
  if(P.face&&P.face.visible){let e=P.want||P.ex||'calm',gz=P.gaze; if(gz==null&&live){const k=Math.floor(t/1.35+P.ph*3),h=hs(k,P.ph);gz=h<.22?-1:h>.80?1:0;if(fear>.7&&hs(k,3)>.5)gz=hs(Math.floor(t*1.3),P.ph)>.5?1:-1}if(live&&!/blink|shut/.test(e)){const per=2.9+1.8*hs(P.ph,4),k=Math.floor((t+P.ph*2)/per),u=(t+P.ph*2)-k*per-.4*hs(k,P.ph);if(u>0&&u<.115)e='blink'}P.show(e,gz||0,dt)}
 };
 P.sim=(t,wind=1)=>{const d=P.dyn;sway(P,t+P.ph,Math.min(P.wmax||9,P.wind??wind*.55),d?d.drag:null,Math.cos(P.root.rotation.y),Math.sin(P.root.rotation.y),P.root.scale.y)};
}
