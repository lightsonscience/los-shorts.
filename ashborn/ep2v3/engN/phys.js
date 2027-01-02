// real motion for the things nobody is acting: trees, grass and water.
// trees and grass are masses on springs pushed by wind and blasts. grass is also pushed by feet.
// the river is a wave equation. legs push it, it carries the wake downstream, and it comes back off the banks.
import * as T from 'three';
const hf=T.DataUtils.toHalfFloat,PI=Math.PI,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const tex=(n,w)=>{const t=new T.DataTexture(new Uint16Array(n*n*4),n,n,T.RGBAFormat,T.HalfFloatType);t.wrapS=t.wrapT=w?T.RepeatWrapping:T.ClampToEdgeWrapping;t.minFilter=t.magFilter=T.LinearFilter;t.generateMipmaps=false;t.needsUpdate=true;return t};
// ---- wind over the land. the grid repeats every PW units
const N=48,PW=240,S=new Float32Array(N*N*8),WT=tex(N,1);const BL=[];
// ---- where the grass is trodden
const M=160,MW=64,MC=MW/M,G=new Float32Array(M*M*4),GT=tex(M);let gx=0,gz=0;
// ---- the river
const Q=192,QW=48,QC=QW/Q;let h0=new Float32Array(Q*Q),h1=new Float32Array(Q*Q),fo=new Float32Array(Q*Q),fo2=new Float32Array(Q*Q);const wet=new Uint8Array(Q*Q),QT=tex(Q);let qx=0,qz=0,RIV=null,H=null,wOn=false;
export const U={uWg:{value:WT},uGt:{value:GT},uGo:{value:new T.Vector3(0,0,MW)},uQt:{value:QT},uQo:{value:new T.Vector3(0,0,QW)}};
// what every swaying material runs. o_ is the root, k_ how far up the stem
export const SWAY=(amp,tree)=>`
 #ifdef USE_INSTANCING
 {vec3 o_=instanceMatrix[3].xyz;vec4 s_=texture2D(uWg,o_.xz/${PW}.);float st_=.8+.4*fract(sin(dot(o_.xz,vec2(12.99,78.23)))*437.5);
 ${tree?`float k_=pow(max(position.y,0.)/14.,1.6);vec2 b_=s_.xy*st_;float f_=sin(uT*(2.6+st_)+o_.x*1.7+o_.z*2.3+position.x*1.1+position.y*.6);float g_=.25+length(b_);vec3 w_=vec3(b_.x,0.,b_.y)*k_*${amp.toFixed(3)}*uW;w_.xz+=vec2(.22,.16)*f_*g_*min(1.,length(position.xz)*.25)*k_*${amp.toFixed(3)}*uW;w_.y-=.10*dot(b_,b_)*k_*${amp.toFixed(3)}*uW;`
 :`float k_=pow(max(position.y,0.)/.5,1.5);vec2 b_=s_.zw*st_;float f_=sin(uT*6.3+o_.x*1.7+o_.z*2.3+position.x*4.);vec3 w_=vec3(b_.x,0.,b_.y)*k_*${amp.toFixed(3)}*uW;w_.xz+=vec2(.24,.10)*f_*(.3+length(b_))*k_*${amp.toFixed(3)}*uW;
  vec2 c_=(o_.xz-uGo.xy)/uGo.z+.5;if(c_.x>.01&&c_.x<.99&&c_.y>.01&&c_.y<.99){vec3 t_=texture2D(uGt,c_).xyz;float hy_=max(position.y,0.)*length(instanceMatrix[1].xyz),e_=smoothstep(0.,.9,hy_)*min(1.,2.2/max(.6,hy_));w_.xz+=t_.xy*e_*1.1;w_.y-=min(hy_*.82,length(t_.xy)*.62*e_+t_.z*hy_*.75);}`}
 transformed+=w_*mat3(instanceMatrix)/dot(instanceMatrix[0].xyz,instanceMatrix[0].xyz);}
 #endif`;
// a blast: a front that runs outward and shoves whatever it passes
export const blast=(age,p,R,life=1,k=1)=>{if(age>=0&&age<life*.75&&R>6&&p)BL.push([p.x,p.y,p.z,R*Math.min(1,age/life*1.25),R,k*Math.min(2.2,R/45)*(1-age/life)])};
const wrap=d=>d-PW*Math.round(d/PW);
const k1=2*PI/PW,gust=(x,z,t)=>.55+.34*Math.sin(t*1.05-k1*(8*x+5*z))+.22*Math.sin(t*1.9-k1*(13*x-7*z)+1.3)+.16*Math.sin(t*3.1-k1*(21*x+11*z)+4.)*(.5+.5*Math.sin(t*.37+k1*3*z));
const windStep=(t,dt)=>{const wt=2.35,zt=.22,wg=9.5,zg=.20;for(let j=0,i=0;j<N;j++)for(let a=0;a<N;a++,i+=8){const x=a/N*PW,z=j/N*PW,g=gust(x,z,t),sd=.35+.25*Math.sin(t*.6+k1*(4*z-3*x));let fx=g,fz=g*sd,bx=0,bz=0;for(const b of BL){const dx=wrap(x-b[0]),dz=wrap(z-b[2]),d=Math.hypot(dx,dz)+.01,q=(d-b[3])/9;if(Math.abs(q)<2){const s=b[5]*Math.exp(-q*q)*cl(1-(b[1]-b[6])/Math.max(20,b[4]))*5;bx+=dx/d*s;bz+=dz/d*s}}
  S[i+4]+=dt*(wt*wt*(fx+bx*1.2-S[i])-2*zt*wt*S[i+4]);S[i+5]+=dt*(wt*wt*(fz+bz*1.2-S[i+1])-2*zt*wt*S[i+5]);S[i+6]+=dt*(wg*wg*(fx+bx-S[i+2])-2*zg*wg*S[i+6]);S[i+7]+=dt*(wg*wg*(fz+bz-S[i+3])-2*zg*wg*S[i+7]);for(let c=0;c<4;c++)S[i+c]=cl(S[i+c]+dt*S[i+4+c],-3.5,3.5)}};
const grassStep=(F,dt)=>{const w=8.5,z=.22;for(let i=0;i<G.length;i+=4){const ax=-w*w*G[i]-2*z*w*G[i+2],az=-w*w*G[i+1]-2*z*w*G[i+3];G[i+2]+=dt*ax;G[i+3]+=dt*az;G[i]+=dt*G[i+2];G[i+1]+=dt*G[i+3]}
 for(const f of F){const R=f.r,a0=Math.floor((f.x-R-gx)/MC+M/2),a1=Math.ceil((f.x+R-gx)/MC+M/2),b0=Math.floor((f.z-R-gz)/MC+M/2),b1=Math.ceil((f.z+R-gz)/MC+M/2);for(let b=Math.max(0,b0);b<=Math.min(M-1,b1);b++)for(let a=Math.max(0,a0);a<=Math.min(M-1,a1);a++){const dx=(a+.5-M/2)*MC+gx-f.x,dz=(b+.5-M/2)*MC+gz-f.z,d=Math.hypot(dx,dz);if(d>=R)continue;const q=1-d/R,s=1.25*q,i=(b*M+a)*4,nx=dx/(d+.05)*.8+f.vx*.05,nz=dz/(d+.05)*.8+f.vz*.05;if(Math.hypot(G[i],G[i+1])<s){G[i]=nx*s;G[i+1]=nz*s;G[i+2]=G[i+3]=0}}}};
const shiftG=(nx,nz)=>{const sx=Math.round((nx-gx)/MC),sz=Math.round((nz-gz)/MC),o=G.slice();G.fill(0);for(let b=0;b<M;b++)for(let a=0;a<M;a++){const p=a+sx,q=b+sz;if(p>=0&&q>=0&&p<M&&q<M)for(let c=0;c<4;c++)G[(b*M+a)*4+c]=o[(q*M+p)*4+c]}gx+=sx*MC;gz+=sz*MC};
// ---- water
const FLOW=2.3;let legs=new Map();
const wetMask=()=>{for(let b=0;b<Q;b++)for(let a=0;a<Q;a++){const x=(a+.5-Q/2)*QC+qx,z=(b+.5-Q/2)*QC+qz;wet[b*Q+a]=RIV.WL(x)-H(x,z)>.02?1:0}};
const dent=(x,z,r,v,f=0)=>{const a0=(x-qx)/QC+Q/2-.5,b0=(z-qz)/QC+Q/2-.5,R=r/QC*2.2;for(let b=Math.max(1,Math.floor(b0-R));b<=Math.min(Q-2,Math.ceil(b0+R));b++)for(let a=Math.max(1,Math.floor(a0-R));a<=Math.min(Q-2,Math.ceil(a0+R));a++){const i=b*Q+a;if(!wet[i])continue;const d=((a-a0)**2+(b-b0)**2)*QC*QC/(r*r),g=Math.exp(-d*1.6);h1[i]+=v*g;if(f)fo[i]=Math.min(1,fo[i]+f*g)}};
const waveStep=dt=>{const c=5.2*dt/QC,c2=c*c,dm=Math.exp(-.75*dt),n=h0;for(let b=1;b<Q-1;b++)for(let a=1;a<Q-1;a++){const i=b*Q+a;if(!wet[i]){n[i]=0;continue}const h=h1[i],l=wet[i-1]?h1[i-1]:h,r=wet[i+1]?h1[i+1]:h,u=wet[i-Q]?h1[i-Q]:h,d=wet[i+Q]?h1[i+Q]:h;n[i]=h+(h-n[i])*dm+c2*(l+r+u+d-4*h)}
 // the edges of the patch let waves out
 for(let k=0;k<Q;k++){n[k]=n[k+Q]*.9;n[(Q-1)*Q+k]=n[(Q-2)*Q+k]*.9;n[k*Q]=n[k*Q+1]*.9;n[k*Q+Q-1]=n[k*Q+Q-2]*.9}h0=h1;h1=n};
const adv=(s,o,k,dm)=>{const ks=Math.floor(k),f=k-ks;for(let b=0;b<Q;b++)for(let a=0;a<Q;a++){const p=Math.max(0,a-ks),q=Math.max(0,p-1);o[b*Q+a]=(s[b*Q+p]*(1-f)+s[b*Q+q]*f)*dm}};
const DR=[];let dm_=null,seed=1;const rn=()=>{seed=(seed*16807)%2147483647;return seed/2147483647},O=new T.Object3D(),V3=new T.Vector3();
const drop=(x,y,z,vx,vy,vz,s)=>{if(DR.length<700)DR.push({p:[x,y,z],v:[vx,vy,vz],s})};
let tmp=null,tmp2=null;
const waterStep=(F,dt)=>{const n=5,d=dt/n;for(const f of F){const w=RIV.WL(f.x),dp=w-f.y;if(dp<.05||Math.abs(f.x-qx)>QW/2-2||Math.abs(f.z-qz)>QW/2-2)continue;const rx=f.vx-FLOW,rz=f.vz,sp=Math.hypot(rx,rz),ux=rx/(sp+.01),uz=rz/(sp+.01),k=Math.min(1,dp/.7);f.w=[ux,uz,sp,k,w]}
 for(let i=0;i<n;i++){for(const f of F)if(f.w){const[ux,uz,sp,k]=f.w,x=f.x+f.vx*d*i,z=f.z+f.vz*d*i,a=.045*k*Math.min(sp,9)*d*1.0;dent(x+ux*.45,z+uz*.45,.55,a*1.5,.9*d*Math.min(sp,8)*.35);dent(x-ux*.45,z-uz*.45,.55,-a*1.5,.9*d*Math.min(sp,8)*.25)}waveStep(d)}
 tmp=tmp||new Float32Array(Q*Q);const k=FLOW*dt/QC;adv(h1,tmp,k,1);h1.set(tmp);adv(h0,tmp,k,1);h0.set(tmp);adv(fo,fo2,k,Math.exp(-1.3*dt));[fo,fo2]=[fo2,fo];
 // thrown water: real drops, and each one rings the surface where it lands
 for(const f of F)if(f.w){const v=Math.hypot(f.vx,f.vz),m=f.w[3]*(v*1.6+Math.max(0,f.vy)*2.2)*dt*6;let c=Math.floor(m+rn());while(c-->0){const a=rn()*6.283,o=.8+rn()*1.6;drop(f.x+Math.cos(a)*.5,f.w[4]+.05,f.z+Math.sin(a)*.5,f.vx*.55+Math.cos(a)*o,2.2+rn()*(1.6+v*.55),f.vz*.55+Math.sin(a)*o,.05+.08*rn())}}
 for(let i=DR.length-1;i>=0;i--){const q=DR[i];q.v[1]-=16*dt;for(let c=0;c<3;c++)q.p[c]+=q.v[c]*dt;const w=RIV.WL(q.p[0]),g=H(q.p[0],q.p[2]);if(q.p[1]<Math.max(w,g)){if(w>g)dent(q.p[0],q.p[2],.35,-.05*Math.min(8,-q.v[1])*q.s*4,.15);DR.splice(i,1)}}};
const draw=()=>{const a=WT.image.data;for(let i=0,j=0;i<S.length;i+=8,j+=4)for(let c=0;c<4;c++)a[j+c]=hf(S[i+c]);WT.needsUpdate=true;const g=GT.image.data;for(let i=0;i<G.length;i+=4){g[i]=hf(cl(G[i],-2,2));g[i+1]=hf(cl(G[i+1],-2,2));g[i+2]=hf(Math.min(1,Math.hypot(G[i],G[i+1])*.5))}GT.needsUpdate=true;U.uGo.value.set(gx,gz,MW);
 if(wOn){const q=QT.image.data;for(let i=0;i<Q*Q;i++){q[i*4]=hf(cl(h1[i],-1,1));q[i*4+1]=hf(fo[i])}QT.needsUpdate=true}U.uQo.value.set(qx,qz,wOn?QW:0);
 if(dm_){dm_.count=Math.min(700,DR.length);DR.forEach((q,i)=>{if(i>=700)return;O.position.set(...q.p);V3.set(...q.v);const v=V3.length();O.lookAt(q.p[0]+q.v[0],q.p[1]+q.v[1],q.p[2]+q.v[2]);O.scale.set(q.s,q.s,q.s*(1+v*.16));O.updateMatrix();dm_.setMatrixAt(i,O.matrix)});dm_.instanceMatrix.needsUpdate=true;dm_.visible=wOn&&DR.length>0}};
export const init=(sc,R,H_)=>{RIV=R;H=H_;dm_=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),new T.MeshStandardMaterial({color:'#dfe9ee',roughness:.05,metalness:.1,transparent:true,opacity:.72,envMapIntensity:1.5}),700);dm_.frustumCulled=false;dm_.count=0;dm_.visible=false;sc.add(dm_)};
// every foot on the ground this frame, and how fast it is going
const feet=(ps,dt)=>{const F=[],seen=new Set();let mx=0,mz=0,n=0;for(const p of ps){const o=p.root;let v=o.visible,q=o.parent;while(v&&q){v=q.visible;q=q.parent}if(!v)continue;const k=o.scale.y,y=o.position.y;if(!H||y-H(o.position.x,o.position.z)>2.2)continue;mx+=o.position.x;mz+=o.position.z;n++;const c=Math.cos(o.rotation.y),s=Math.sin(o.rotation.y),L=p.legL||p.LL,R=p.legR||p.LR;for(const sd of[-1,1]){const lg=sd<0?L:R,sw=lg?-Math.sin(lg.rotation.x)*1.7*k:0,x=o.position.x+c*.5*sd*k+s*sw,z=o.position.z-s*.5*sd*k+c*sw,id=o.uuid+sd,z0=legs.get(id);seen.add(id);const f={x,z,y,r:1.15*k,vx:0,vz:0,vy:0};if(z0&&dt>0){const a=(x-z0[0])/dt,b=(z-z0[1])/dt;if(Math.hypot(a,b)<40){f.vx=a;f.vz=b;f.vy=cl((y-z0[2])/dt,-8,8)}}legs.set(id,[x,z,y]);F.push(f)}}for(const k of[...legs.keys()])if(!seen.has(k))legs.delete(k);return[F,n?mx/n:null,n?mz/n:null]};
export const clear=(t,ps,water)=>{S.fill(0);G.fill(0);h0.fill(0);h1.fill(0);fo.fill(0);DR.length=0;legs.clear();seed=1+Math.round(t*97)%9973;wOn=!!water&&!!RIV;const[,x,z]=feet(ps,0);if(x!=null){gx=Math.round(x/MC)*MC;gz=Math.round(z/MC)*MC;qx=gx;qz=gz}if(wOn)wetMask();for(let i=0;i<S.length;i+=8){S[i]=S[i+2]=.55;S[i+1]=S[i+3]=.2}for(let i=0;i<216;i++)windStep(t-9+i/24,1/24)};
export const step=(t,dt,ps)=>{const[F,x,z]=feet(ps,dt);for(const b of BL)b[6]=H?H(b[0],b[2])+4:4;if(x!=null&&Math.hypot(x-gx,z-gz)>10)shiftG(x,z);for(let i=0;i<2;i++)windStep(t-dt+(i+1)*dt/2,dt/2);for(let i=0;i<3;i++)grassStep(F,dt/3);if(wOn)waterStep(F,dt);BL.length=0;draw()};
export const drop0=()=>{BL.length=0};
export const stats=()=>{let a=0,b=0,c=0,d=0;for(let i=0;i<S.length;i+=8){a=Math.max(a,Math.hypot(S[i],S[i+1]));b=Math.max(b,Math.hypot(S[i+2],S[i+3]))}for(let i=0;i<G.length;i+=4)c=Math.max(c,Math.hypot(G[i],G[i+1]));for(const v of h1)d=Math.max(d,Math.abs(v));let n=0;for(const v of wet)n+=v;return`tree ${a.toFixed(2)} grass ${b.toFixed(2)} trod ${c.toFixed(2)} wave ${d.toFixed(3)} drops ${DR.length} wet ${n}`};
