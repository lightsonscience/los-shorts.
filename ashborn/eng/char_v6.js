import {dress,hairMat,prep,FAB} from './garb.js'; import {rig} from './motion.js';
// blocky people, anime heads. clothes are drawn, hair is sculpted lock by lock, faces swap
import * as T from 'three'; import {drawFace} from './face3.js'; import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'; import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';

export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
export const tex=c=>{const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const sh=(c,k)=>{const q=new T.Color(c);const h={};q.getHSL(h);return '#'+new T.Color().setHSL(h.h+(k<0?-.02:.012),Math.min(1,h.s*(k<0?1.08:1)),Math.max(0,Math.min(1,h.l*(1+k)))).getHexString()};
// ------------------------------------------------ faces
const FC={};
export function face(o,ex){ const k=JSON.stringify([o.iris,o.skin,o.brow,o.lash,o.fem,o.cool,o.v,o.scar,o.beard,o.age,o.vein,ex]);const gz=+(ex.split('>')[1]||0);ex=ex.split('>')[0]; if(FC[k])return FC[k];
 const Z=o.plain?768:1536; const c=cv(Z,Z,g=>{g.scale(Z/1024,Z/1024);drawFace(g,o,ex,sh,gz)}); return FC[k]=tex(c) }
// ------------------------------------------------ clothes, drawn like a shirt template
const cloth=(g,w,h,c)=>{g.fillStyle=c;g.fillRect(0,0,w,h);let q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(255,255,255,.10)');q.addColorStop(.6,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(10,0,40,.26)');g.fillStyle=q;g.fillRect(0,0,w,h);g.globalAlpha=.045;for(let i=0;i<h;i+=4){g.fillStyle=i%8?'#000':'#fff';g.fillRect(0,i,w,2)}for(let i=0;i<w;i+=4){g.fillStyle=i%8?'#000':'#fff';g.fillRect(i,0,2,h)}g.globalAlpha=1};
const st=(g,c,w,p,close,fill)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));close&&g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(c){g.strokeStyle=c;g.lineWidth=w;g.lineJoin='round';g.stroke()}};
function front(o){return cv(512,512,(g,W,H)=>{const c=o.top,d=sh(c,-.42),l=sh(c,.22),a=o.trim; cloth(g,W,H,c);
 if(o.fit=='coat'||o.fit=='suit'){ st(g,0,0,[[150,0],[362,0],[262,o.fit=='suit'?300:250]],1,o.shirt||'#f6f1e6'); if(o.fit=='suit'){st(g,'#14060a',4,[[238,40],[274,40],[290,240],[256,284],[224,240]],1,o.tie);st(g,'#14060a',4,[[230,6],[282,6],[272,44],[240,44]],1,o.tie)} else {g.fillStyle=o.under;st(g,0,0,[[190,0],[322,0],[258,150]],1,o.under)}
  for(const s of[-1,1]){const x=u=>256+s*u; st(g,d,6,[[x(118),0],[x(70),0],[x(0),o.fit=='suit'?306:258],[x(86),200],[x(150),150],[x(112),110],[x(152),74]],1,l); st(g,a,5,[[x(70),0],[x(0),o.fit=='suit'?306:258]]); st(g,d,5,[[x(92),372],[x(208),362],[x(208),398],[x(92),408]],1,l)}
  st(g,d,6,[[256,306],[256,H]]); for(const y of[318,372,430]){g.fillStyle='#4a3206';g.beginPath();g.arc(278,y+3,12,0,7);g.fill();g.fillStyle=a;g.beginPath();g.arc(278,y,11,0,7);g.fill();g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.arc(274,y-4,4,0,7);g.fill()} }
 if(o.fit=='tunic'){ st(g,0,0,[[196,0],[316,0],[256,84]],1,o.under); st(g,a,14,[[196,0],[256,86],[316,0]]); st(g,a,14,[[256,86],[256,H]]); for(const s of[-1,1]){st(g,sh(c,-.22),5,[[256+s*150,60],[256+s*132,H]])} for(let y=130;y<400;y+=54){st(g,sh(a,-.4),9,[[226,y+3],[286,y+3]]);st(g,a,8,[[226,y],[286,y]]);g.fillStyle='#fff6d8';g.beginPath();g.arc(256,y,8,0,7);g.fill()} }
 if(o.fit=='hood'){ st(g,0,0,[[170,0],[342,0],[256,60]],1,o.under); st(g,d,7,[[256,40],[256,H]]); for(let y=60;y<H;y+=13){g.fillStyle=y%26?'#d9d3c0':'#8e8878';g.fillRect(250,y,12,7)} st(g,d,6,[[96,330],[60,470],[230,470],[230,330]],1,sh(c,-.10)); st(g,d,6,[[416,330],[452,470],[282,470],[282,330]],1,sh(c,-.10)); for(const s of[-1,1]){st(g,'#fff6e0',10,[[256+s*58,14],[256+s*52,170]]);g.fillStyle=a;g.fillRect(256+s*52-7,168,14,24)} g.fillStyle=a;g.globalAlpha=.9;g.fillRect(0,214,W,20);g.fillRect(0,244,W,8);g.globalAlpha=1;st(g,d,7,[[256,205],[256,262]]) }
 if(o.fit!='suit'){g.fillStyle='#38220f';g.fillRect(0,H-60,W,40);g.fillStyle='rgba(255,255,255,.14)';g.fillRect(0,H-60,W,7);g.fillStyle='#4a3206';g.fillRect(222,H-68,68,56);g.fillStyle=a;g.fillRect(226,H-66,60,50);g.fillStyle='#38220f';g.fillRect(240,H-54,32,26)}
 // everyone wears the number they were called in
 if(o.num){const X=376,Y=212;g.save();g.translate(X,Y);st(g,'#3a2404',6,[[-46,-52],[46,-52],[46,14],[0,58],[-46,14]],1,'#fff4d2');st(g,o.trim=='#ffffff'?'#e0a92c':'#e0a92c',5,[[-36,-42],[36,-42],[36,8],[0,44],[-36,8]],1);g.fillStyle='#2a1420';g.font='900 '+(o.num>9?48:60)+'px "Arial Black",Arial';g.textAlign='center';g.textBaseline='middle';g.fillText(o.num,0,-8);g.restore()} })}
const back=o=>cv(256,256,(g,W,H)=>{cloth(g,W,H,o.top);st(g,sh(o.top,-.35),4,[[128,20],[128,256]]);if(o.fit!='suit'){g.fillStyle='#38220f';g.fillRect(0,226,W,20)}});
const side=o=>cv(128,256,(g,W,H)=>{cloth(g,W,H,sh(o.top,-.08));if(o.fit!='suit'){g.fillStyle='#38220f';g.fillRect(0,226,W,20)}});
const arm=(o,f)=>cv(256,512,(g,W,H)=>{cloth(g,W,H,o.top);st(g,sh(o.top,-.3),4,[[f?60:0,H*.42],[W-40,H*.46]]);st(g,o.trim,12,[[0,78],[W,78]]);st(g,sh(o.top,-.35),4,[[0,90],[W,90]]);g.fillStyle=o.cuff||'#fff6e4';g.fillRect(0,H*.70,W,H*.075);g.fillStyle=o.trim;g.fillRect(0,H*.685,W,10);g.fillStyle='rgba(20,0,40,.3)';g.fillRect(0,H*.775,W,8);g.fillStyle=o.glove||o.skin;g.fillRect(0,H*.79,W,H*.3);const q=g.createLinearGradient(0,H*.78,0,H);q.addColorStop(0,'rgba(60,10,30,.28)');q.addColorStop(.35,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,H*.78,W,H*.22)});
const leg=(o,f)=>cv(256,512,(g,W,H)=>{cloth(g,W,H,o.pants);st(g,sh(o.pants,-.35),5,[[W/2,0],[W/2,H*.62]]);const b=o.boot||'#3a2417';g.fillStyle=b;g.fillRect(0,H*.60,W,H*.4);const q=g.createLinearGradient(0,H*.6,0,H);q.addColorStop(0,'rgba(255,255,255,.16)');q.addColorStop(1,'rgba(0,0,0,.25)');g.fillStyle=q;g.fillRect(0,H*.6,W,H*.4);g.fillStyle=sh(b,.35);g.fillRect(0,H*.60,W,18);if(f){for(let i=0;i<4;i++)st(g,'#f4e6c8',7,[[86,H*.68+i*28],[170,H*.68+i*28+8]])}g.fillStyle='#efe6d2';g.fillRect(0,H-30,W,30);g.fillStyle='#17100c';g.fillRect(0,H-10,W,10)});
const M=(m,x={})=>new T.MeshStandardMaterial({map:m,roughness:.72,metalness:0,...x}), MC=(c,r=.7,x={})=>new T.MeshStandardMaterial({color:c,roughness:r,...x});
const RB=(w,h,d,r=.09,s=3)=>new RoundedBoxGeometry(w,h,d,s,r);
// ------------------------------------------------ hair
const V=(x,y,z)=>new T.Vector3(x,y,z);
export function lock(a,b,c,w,th=.55,n=9,root=.75){ const cu=new T.QuadraticBezierCurve3(a,b,c),P=[],I=[],C=[],UV=[],k=8,ctr=V(0,.55,0); for(let i=0;i<=n;i++){const u=i/n,p=cu.getPoint(u),t=cu.getTangent(u),o=p.clone().sub(ctr).normalize(),s=(i&&lock.s?lock.s.clone().addScaledVector(t,-lock.s.dot(t)):V().crossVectors(t,Math.abs(t.dot(o))>.97?V(0,0,1):o)).normalize(),q=V().crossVectors(s,t).normalize(),r=(lock.s=s.clone(),w)*(u<.35?root+(1-root)*Math.sin(u/.35*Math.PI/2):Math.pow(1-(u-.35)/.65,.72)); for(let j=0;j<k;j++){const f=j/k*Math.PI*2,x=Math.cos(f),y=Math.sin(f),e=Math.pow(Math.abs(y),.8)*Math.sign(y);P.push(p.x+s.x*x*r+q.x*e*r*th,p.y+s.y*x*r+q.y*e*r*th,p.z+s.z*x*r+q.z*e*r*th);const l=.72+.42*u+(y>.5?.05:0);C.push(l,l,l);UV.push(j/k*.5+(w*7.3)%1,u*.8)}}
 for(let i=0;i<n;i++)for(let j=0;j<k;j++){const A=i*k+j,B=i*k+(j+1)%k;I.push(A,A+k,B,B,A+k,B+k)} const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.userData.uv=UV;g.setIndex(I);g.computeVertexNormals();return g }
function hair(style,seed){ const R=rng(seed),r=(a,b)=>a+(b-a)*R(),L=[],add=(...a)=>L.push(lock(...a));
 // cap
 {let g=new RoundedBoxGeometry(1.36,1.34,1.36,6,.40);const p=g.attributes.position,q=[],long=['long','twin','bob'].includes(style);for(let i=0;i<p.count;i+=3){let y=0,z=0,x=0;for(let j=0;j<3;j++){y+=p.getY(i+j)/3;z+=p.getZ(i+j)/3;x+=p.getX(i+j)/3}const lim=z>.42?.34:z>.05?(long?-.12:.12):(long?-.50:-.34);if(y>lim)for(let j=0;j<3;j++)q.push(p.getX(i+j),p.getY(i+j)+.66,p.getZ(i+j)-.02)}g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(q,3));const nn=[];for(let i=0;i<q.length;i+=3){const v=V(q[i],q[i+1]-.6,q[i+2]).normalize();nn.push(v.x,v.y,v.z)}g.setAttribute('normal',new T.Float32BufferAttribute(nn,3));g.setAttribute('color',new T.Float32BufferAttribute(q.map(()=>.74),3));g.setIndex([...Array(q.length/3).keys()]);L.push(g)}
 const fringe=(n,lo,hi,sw,w)=>{for(let i=0;i<n;i++){const x=-.56+1.12*i/(n-1),d=r(lo,hi)+.20+(Math.abs(x)>.42?-.34:Math.abs(x)<.12?-.10:0);add(V(x*.86,1.20,.50),V(x*1.02+sw*.4,1.16,.90),V(x*1.02+sw+r(-.05,.05),d,.74),w*r(.85,1.15),.42)}};
 const sides=(l,w=.17)=>{for(const s of[-1,1])for(let i=0;i<3;i++)add(V(s*.62,1.0,.34-.26*i),V(s*.82,.72,.42-.28*i),V(s*(.70+.05*i),l+r(-.08,.08),.44-.30*i),w,.5)};
 const backs=(l,w=.2)=>{for(let i=0;i<8;i++){const x=-.6+1.2*i/7;add(V(x*.8,1.05,-.56),V(x*1.05,.6,-.95),V(x*1.02+r(-.06,.06),l+r(-.12,.12),-.78),w,.6)}};
 {const d=new T.SphereGeometry(.70,18,10);d.scale(1,.52,.98);d.translate(0,1.04,-.03);d.setAttribute('color',new T.Float32BufferAttribute(Array(d.attributes.position.count*3).fill(.86),3));d.deleteAttribute('uv');if(style!='twists')L.push(d)}
 const crown=(n,len,w,up,back=.15)=>{for(let i=0;i<n;i++){const a=i*2.399+.4,q=Math.sqrt((i+.3)/n),x=Math.sin(a)*q*.52,z=Math.cos(a)*q*.48-.03,y=1.36-.22*q*q,dx=x*1.25+r(-.16,.16),dz=z*1.0-back+r(-.14,.14),l=len*r(.8,1.15);add(V(x*.8,y-.08,z*.8),V(x+dx*l*.35,y+l*(up*.55+.22),z+dz*l*.35),V(x+dx*l*1.05,y+l*(up-.10-.22*q),z+dz*l*1.05),w*r(.85,1.15),.66)}};
 if(style=='messy'){fringe(8,.42,.66,.05,.17);sides(.16);backs(-.08);crown(24,.62,.25,.55)}
 if(style=='none')L.length=0,L.push(new T.SphereGeometry(.01,4,3).deleteAttribute('uv').setAttribute('color',new T.Float32BufferAttribute(Array(200).fill(1),3)));
 if(style=='vill'){const W=(a,b,d,w,t=.4)=>add(V(...a),V(...b),V(...d),w,t,14,.9);
 W([.02,1.34,.40],[-.22,1.30,.90],[-.30,.60,.74],.085);W([.04,1.34,.40],[.16,1.34,.90],[.16,.78,.76],.07);W([.06,1.34,.38],[.42,1.32,.88],[.50,.44,.78],.10);W([-.02,1.34,.38],[-.46,1.32,.86],[-.56,.34,.78],.11);
 for(const s of[-1,1]){W([s*.05,1.30,.36],[s*.36,1.56,.78],[s*.60,.70,.80],.13);W([s*.10,1.30,.28],[s*.60,1.58,.62],[s*.80,.05,.66],.15);W([s*.16,1.30,.18],[s*.80,1.40,.44],[s*.80,-1.10,.52],.18);W([s*.20,1.28,.05],[s*.86,1.30,.20],[s*.86,-1.55,.24],.20);W([s*.24,1.26,-.10],[s*.88,1.26,-.06],[s*.92,-1.9,-.12],.22);W([s*.24,1.24,-.24],[s*.86,1.20,-.36],[s*.88,-2.2,-.55],.24)}
 for(let q=0;q<3;q++)for(let i=0;i<9;i++){const x=-.70+1.40*i/8;W([x*.7,1.24-.22*q,-.42],[x*1.12,.75-.3*q,-.94-.05*q],[x*1.12,-2.3-.28*q-.22*(i%3),-.86-.10*q],.23,.45)}
 for(let i=0;i<9;i++){const x=-.5+i/8;W([x*.15,1.36,.20],[x*.9,1.50,-.14],[x*1.30,.95,-.74],.22,.35)}}
 if(style=='wind'){ const W=(a,b,c,w,t=.62)=>add(V(...a),V(...b),V(...c),w,t,10,.95);
  // short at the sides and back
  for(const s of[-1,1]){W([s*.56,1.10,.34],[s*.76,.84,.46],[s*.70,.42,.50],.17,.5);W([s*.60,1.12,.12],[s*.84,.88,.16],[s*.86,.50,.06],.19,.5);W([s*.60,1.10,-.12],[s*.88,.90,-.18],[s*.96,.56,-.34],.20,.5);W([s*.56,1.06,-.36],[s*.84,.82,-.52],[s*.86,.44,-.74],.20,.5)}
  for(let i=0;i<6;i++){const x=-.5+i*.2;W([x,1.10,-.48],[x*1.15,.84,-.90],[x*1.25,.34+.10*(i%2),-.86],.21,.6);W([x*.9,1.26,-.36],[x*1.2,1.24,-.86],[x*1.5,.92+.14*(i%2),-1.16],.22,.6)}
  // the fringe: a few heavy blades, parted off centre
  const F=[[.18,-.02,.56,.20],[.30,.26,.66,.19],[.40,.52,.50,.19],[.02,-.26,.62,.22],[-.14,-.50,.52,.21],[-.30,-.70,.62,.18]];for(const[x,e,y,w]of F)W([x,1.32,.26],[x+(e-x)*.35,1.40,.80],[e,y+.10,.84],w,.46);
  // the crown: big flat blades, up and over to one side
  const M=[[.05,.10,-.34,2.18,.18,.31],[.26,.05,.16,2.26,.02,.30],[.44,.02,.62,2.02,.00,.28],[-.20,.12,-.80,1.90,.24,.29],[.52,.10,1.02,1.66,.12,.25],[-.40,.10,-1.06,1.50,.22,.26],[.10,-.22,-.12,2.14,-.44,.30],[.40,-.24,.62,1.92,-.52,.28],[-.26,-.20,-.72,1.84,-.44,.29],[-.48,-.14,-1.06,1.36,-.26,.24],[.56,-.18,1.04,1.44,-.36,.24],[.10,-.40,.10,1.78,-.96,.28],[-.24,-.40,-.50,1.62,-.98,.26],[.40,-.40,.62,1.60,-.98,.26],[.02,.30,-.44,1.80,.62,.22],[.32,.30,.50,1.76,.56,.21]];
  for(const[x,z,X,Y,Z,w]of M)W([x,1.22,z],[x+(X-x)*.30,1.22+(Y-1.22)*.66,z+(Z-z)*.30],[X,Y,Z],w,.60)}
 // swept over one side, tied low, a long tail over the shoulder
 if(style=='tied'){for(let i=0;i<9;i++){const x=.56-1.14*i/8;add(V(.30-.34*i/8,1.28,.34),V(x*1.02,1.44-.03*i,.88),V(x-.10+(i>5?-.06:0),.62-.10*Math.abs(i-3)*(i>5?1.5:.3),.80),.19,.45)}sides(.05,.17);backs(-.10,.22);crown(24,.60,.25,.34,.25);for(let i=0;i<7;i++){const a=i*.9;L.push(lock(V(-.30+.05*Math.cos(a),-.02,-.74+.05*Math.sin(a)),V(-.95+.12*Math.cos(a),-.55,-.70+.12*Math.sin(a)),V(-.82+.16*Math.cos(a),-2.1+.22*(i%3),.62+.14*Math.sin(a)),.17,.7,14,.8))}}
 // heavy, uneven, falls across one eye
 if(style=='shag'){for(let i=0;i<9;i++){const x=-.60+1.2*i/8,d=[.16,.10,.30,.52,.74,.78,.70,.40,.06][i];add(V(x*.7,1.28,.36),V(x*1.02-.06,1.34,.90),V(x*1.04-.10,d,.80),.17,.42)}sides(-.24,.16);backs(-.42,.20);crown(30,.66,.22,.50,.2)}
 if(style=='spiky2'){fringe(9,.66,.90,.06,.13);sides(.16,.14);backs(.10,.17);crown(34,.86,.19,.80,.22)}
 if(style=='spiky'){fringe(6,.62,.86,.12,.18);sides(.34);backs(.08);crown(22,1.05,.27,.95,.28)}
 if(style=='long'){fringe(9,.50,.56,0,.13);sides(-1.15,.16);backs(-1.75,.25);backs(-1.55,.22);crown(18,.50,.30,.02,.1)}
 if(style=='twin'){fringe(8,.44,.60,-.03,.15);sides(-.12,.12);crown(18,.50,.30,.02,.1);backs(.05,.2);for(const s of[-1,1]){const b=new T.SphereGeometry(.17,10,8);b.scale(1,1,1);b.translate(s*.72,1.12,-.18);b.setAttribute('color',new T.Float32BufferAttribute(Array(b.attributes.position.count*3).fill(1),3));b.deleteAttribute('uv');L.push(b);for(let i=0;i<6;i++){const a=i*1.05;add(V(s*.78,1.12,-.18),V(s*(1.36+.12*Math.cos(a)),1.0,-.18+.16*Math.sin(a)),V(s*(1.12+.16*Math.cos(a)),-.75+r(-.25,.2),-.18+.2*Math.sin(a)),.19,.7,11)}}}
 if(style=='under'){fringe(9,.50,.60,.10,.13);sides(-.16,.17);backs(-.30,.22)}
 if(style=='bob'){fringe(9,.50,.60,.10,.15);sides(-.16,.2);backs(-.24,.25);crown(20,.52,.29,.14,.1)}
 if(style=='swoop'){for(let i=0;i<8;i++){const x=.52-1.06*i/7;add(V(.34-.3*i/7,1.26,.36),V(x+.05,1.42-.02*i,.86),V(x-.20,.74+.06*Math.abs(3-i)-(i>5?.25:0),.80),.21,.5)}sides(.14);backs(.0);crown(22,.55,.26,.40,.3)}
 if(style=='fluffy'){fringe(9,.40,.62,-.08,.20);sides(.04,.22);backs(-.10,.25);crown(30,.52,.27,.42)}
 if(style=='twists'){for(let i=0;i<86;i++){const u=(i+.5)/86,a=i*2.399,y=1-u*1.12,q=Math.sqrt(Math.max(0,1-y*y));let p=V(Math.sin(a)*q*.70,.62+y*.72,Math.cos(a)*q*.70);if(p.z>.36&&p.y<.90||p.y<.42)continue;const o=p.clone().sub(V(0,.6,0)).normalize();add(p,p.clone().addScaledVector(o,.26).add(V(r(-.08,.08),.10,r(-.08,.08))),p.clone().addScaledVector(o,.34).add(V(r(-.12,.12),r(-.10,.12),r(-.12,.12))),.105,1,6,1)}}
 if(style=='slick'){for(let i=0;i<11;i++){const x=-.56+1.12*i/10;add(V(x*.9,1.14,.52),V(x*1.02,1.62,.10),V(x*1.0,1.0,-.92),.16,.45)}sides(.40,.10);backs(.42,.15)}
 L.forEach(g=>{if(!g.attributes.uv)g.setAttribute('uv',new T.Float32BufferAttribute(g.userData.uv||new Array(g.attributes.position.count*2).fill(.3),2))}); return prep(mergeGeometries(L.map(g=>g.index?g.toNonIndexed():g))) }
// ------------------------------------------------ a person
const faceGeo=(()=>{const g=new RoundedBoxGeometry(1.2,1.2,1.2,8,.34),p=g.attributes.position,q=[],u=[],n=[];const N=g.attributes.normal;for(let i=0;i<p.count;i+=3){if((N.getZ(i)+N.getZ(i+1)+N.getZ(i+2))/3<.25)continue;for(let j=0;j<3;j++){const x=p.getX(i+j),y=p.getY(i+j);q.push(x*1.004,y*1.004,p.getZ(i+j)*1.004);u.push(x/1.2+.5,y/1.2+.5);n.push(N.getX(i+j),N.getY(i+j),N.getZ(i+j))}}const f=new T.BufferGeometry();f.setAttribute('position',new T.Float32BufferAttribute(q,3));f.setAttribute('uv',new T.Float32BufferAttribute(u,2));f.setAttribute('normal',new T.Float32BufferAttribute(n,3));return f})();
const HEAD=prep(new RoundedBoxGeometry(1.2,1.2,1.2,8,.34));const G={torso:RB(2,2,1),limb:RB(.98,2,.98),head:new RoundedBoxGeometry(1.2,1.2,1.2,8,.34)}; const HG={};
const ink=w=>{const m=new T.MeshBasicMaterial({color:'#0a0610',side:T.BackSide,fog:false});m.onBeforeCompile=q=>{q.vertexShader=q.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normalize(normal)*'+w.toFixed(4)+';')};m.customProgramCacheKey=()=>'ink'+w;return m},INK=ink(.024),INK2=ink(.020);
const CEL=new Map(),ramp=a=>{const t=new T.DataTexture(new Uint8Array(a.flatMap(v=>[v,v,v,255])),a.length,1);t.minFilter=t.magFilter=T.NearestFilter;t.needsUpdate=true;return t},RAMP=ramp([70,70,95,225,255,255]),RAMPM=ramp([45,45,90,200,255,255]);
export function person(o){ o={skin:'#ffd9b8',iris:'#e08a1e',brow:sh(o.hair,-.35),fit:'coat',trim:'#ffc93c',under:'#2a2f45',pants:'#2b3050',...o}; const P={o,root:new T.Group()},g=(p,x,y,z)=>{const q=new T.Group();q.position.set(x,y,z);p.add(q);return q}, me=(p,ge,m,x=0,y=0,z=0)=>{const q=new T.Mesh(ge,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
 const id=o.v||o.look||o.id;
 P.hip=g(P.root,0,2,0);P.torso=g(P.hip,0,0,0);P.neck=g(P.torso,0,2,0);P.neck.scale.setScalar(1.14);for(const[s,k]of[[-1,'L'],[1,'R']]){P['arm'+k]=g(P.torso,s*1.5,1.62,0);P['leg'+k]=g(P.hip,s*.5,0,0)}P.skirt=g(P.torso,0,.1,0);for(const k of['L','R']){P['fore'+k]=g(P['arm'+k],0,-.60,0);P['hand'+k]=g(P['fore'+k],0,-.66,0);P['fg'+k]=g(P['hand'+k],0,-.34,.02);P['ft'+k]=g(P['fg'+k],0,-.20,0);P['shin'+k]=g(P['leg'+k],0,-1.0,0);P['foot'+k]=g(P['shin'+k],0,-.62,0)}
 dress(id,o,P); const hd=me(P.neck,HEAD,P.skin,0,.60,0);hd.receiveShadow=true;
 P.fm=new T.MeshStandardMaterial({transparent:true,roughness:.62,envMapIntensity:.3,polygonOffset:true,polygonOffsetFactor:-2,});P.face=new T.Mesh(faceGeo,P.fm);P.face.position.y=.60;P.face.receiveShadow=true;P.neck.add(P.face);if(['grim','hollow','order'].includes(id))P.face.visible=false;
 const hk=o.style+(o.seed||1);HG[hk]=HG[hk]||hair(o.style,o.seed||1);P.hair=me(P.neck,HG[hk],hairMat(o.hair));
 P.root.scale.setScalar(o.s||1); const FU={m2:{value:null},mk:{value:0}};P.fm.onBeforeCompile=q=>{q.uniforms.m2=FU.m2;q.uniforms.mk=FU.mk;q.fragmentShader='uniform sampler2D m2;uniform float mk;\n'+q.fragmentShader.replace('#include <map_fragment>','vec4 f1=texture2D(map,vMapUv),f2=texture2D(m2,vMapUv);vec4 ff=vec4(mix(f1.rgb*f1.a,f2.rgb*f2.a,mk),mix(f1.a,f2.a,mk));ff.rgb/=max(ff.a,.001);diffuseColor*=ff;')};P.fm.customProgramCacheKey=()=>'face2';
 P.show=(e,gz=0,dt=0)=>{const k=e+'>'+gz;if(k!=P.fk){const nx=face(o,k);if(!P.fk||!dt){P.fm.map=nx;FU.m2.value=nx;FU.mk.value=0}else{if(FU.mk.value>.5)P.fm.map=FU.m2.value;FU.m2.value=nx;FU.mk.value=0}P.fk=k;P.fd=e=='blink'?.045:/talk/.test(e)?.06:.13}if(dt&&FU.mk.value<1)FU.mk.value=Math.min(1,FU.mk.value+dt/P.fd);};
 P.set=e=>{if(o.void)e='void';else if(o.v){e=e=='evil'?'cold':e=='evil2'?'cold2':e=='angry'?'cold2':e}P.ex=e;P.want=e;if(!P.fk)P.show(e,0,0)};P.set('calm'); P.ph=(o.seed||1)*1.7;
 rig(P,o);P.idle(0);
 return P }
const B={fit:'coat'};
export const CAST={
 me:{name:'YOU',style:'wind',hair:'#d9d5d6',skin:'#8f5a38',iris:'#c8161f',brow:'#2a1820',cool:1,top:'#34343a',pants:'#232224',seed:4},
 eli:{name:'ELI',style:'fluffy',hair:'#4a3a2c',skin:'#dcb597',iris:'#3f7a66',top:'#4d4231',pants:'#2a2724',seed:7},
 marcus:{name:'MARCUS',style:'twists',hair:'#1c1516',brow:'#24121c',skin:'#70422b',iris:'#4a7a86',top:'#3a1210',pants:'#201f22',seed:2},
 mina:{name:'MINA',style:'long',hair:'#4f261c',skin:'#dfb9a0',iris:'#7a5238',fem:1,top:'#332a2c',pants:'#2c2926',seed:3},
 noa:{name:'NOA',style:'long',hair:'#756a58',skin:'#d6bba8',iris:'#5d63a8',fem:1,top:'#6e6960',pants:'#57524a',seed:5},
 theo:{name:'THEO',style:'messy',hair:'#17151a',skin:'#cfa98c',iris:'#7a4a38',top:'#1d1c20',pants:'#1b1a1c',seed:6},
 rhea:{name:'RHEA',style:'under',hair:'#5c2a1e',iris:'#4a5f80',fem:1,skin:'#cda283',top:'#2a2528',pants:'#232021',seed:9},
 juno:{name:'JUNO',style:'swoop',hair:'#7b6645',skin:'#d9b596',iris:'#4f7488',top:'#33261b',pants:'#2a2019',seed:11},
 caller:{v:'caller',name:'THE CALLER',style:'vill',hair:'#17151b',skin:'#cfc2c0',iris:'#d09a20',slit:1,lash:'#0c060c',brow:'#0f0b14',s:1.45,seed:8,eyeglow:.10},
 vesper:{v:'vesper',name:'VESPER',style:'long',fem:1,hair:'#2b0a10',skin:'#d9c6c0',iris:'#c89420',slit:1,s:1.18,seed:31,eyeglow:.12},
 grim:{v:'grim',name:'GRIM',style:'none',hair:'#4a4654',skin:'#7a5544',iris:'#c8301a',s:1.55,seed:32,eyeglow:.18},
 hollow:{v:'hollow',name:'HOLLOW',style:'none',hair:'#17141f',skin:'#17121c',brow:'#17121c',iris:'#c81424',slit:1,void:1,s:1.38,seed:33,eyeglow:1.1},
 sable:{v:'sable',name:'SABLE',style:'swoop',hair:'#8f8b93',skin:'#d9cbc6',iris:'#b81424',slit:1,s:1.12,seed:34,eyeglow:.12},
 pax:{name:'PAX',style:'messy',hair:'#201a18',iris:'#8a6a30',skin:'#a87652',top:'#615848',pants:'#262423',seed:21},
 ivo:{name:'IVO',style:'slick',hair:'#3a2a1c',iris:'#4a6a90',skin:'#dfbfa6',top:'#12162a',pants:'#17171c',seed:23}};
Object.assign(CAST,{
 ezra:{style:'wind',hair:'#d9d5d6',skin:'#7a4a2e',iris:'#c8161f',brow:'#cfc9ca',cool:1,scar:1,top:'#1d1c20',pants:'#19181b',seed:4},
 malachi:{style:'tied',hair:'#1a1b2a',skin:'#6e4229',iris:'#e07a12',brow:'#14121c',slit:1,cool:1,vein:1,age:.4,s:1.24,seed:8},
 naomi:{style:'long',hair:'#d5d0ce',skin:'#70432a',iris:'#5c3418',brow:'#b5aeac',fem:1,age:.3,seed:3},
 amara:{style:'twists',hair:'#2a2322',skin:'#4f2e1e',iris:'#6a4322',brow:'#1a1210',fem:1,age:1,s:1.06,seed:2},
 jin:{style:'shag',hair:'#b39a63',skin:'#dcbb9c',iris:'#3a2a22',brow:'#5d4a30',cool:1,seed:6},
 sera:{style:'spiky2',hair:'#3c2a3e',skin:'#a2714c',iris:'#a8801e',brow:'#2e1a30',fem:1,s:.92,seed:12},
 tariq:{style:'fluffy',hair:'#1b1615',skin:'#b0805a',iris:'#4a3420',brow:'#17110f',beard:1,age:.8,s:1.10,seed:15},
 maeve:{style:'long',hair:'#7d3318',skin:'#e0bfa8',iris:'#4b6a4a',brow:'#6a2f18',fem:1,age:.5,seed:5},
 kid:{look:'me',style:'wind',hair:'#d9d5d6',skin:'#7a4a2e',iris:'#c8161f',brow:'#cfc9ca',cool:1,scar:1,seed:4},
 lucan:{look:'ivo',style:'swoop',hair:'#8a6f45',skin:'#e2c3ac',iris:'#5a7488',brow:'#5d4828',cool:1,seed:23},
 bram:{look:'pax',style:'fluffy',hair:'#1a1514',skin:'#8f5f3e',iris:'#3a281a',brow:'#15100e',s:1.16,seed:22},
 nadia:{look:'juno',style:'long',hair:'#17121a',skin:'#9a6844',iris:'#5a4a1e',brow:'#120d12',fem:1,seed:13},
 wren:{look:'theo',style:'messy',hair:'#6a6058',skin:'#e0c6b2',iris:'#7f8a94',s:.88,seed:17},
 osric:{look:'theo',style:'slick',hair:'#8d8a86',skin:'#d3b39b',iris:'#56636a',beard:1,age:1.3,seed:18},
 tithe:{look:'vesper',style:'long',fem:1,hair:'#0f0c12',skin:'#b98d74',iris:'#c87a14',slit:1,s:1.20,seed:31},
 order:{style:'none',hair:'#111111',skin:'#2a1a14',iris:'#ff5a14',s:1.30,seed:41,mon:1}});
for(const k in CAST)CAST[k].id=k; export const HEROES=['me','eli','marcus','mina','noa','theo','rhea','juno','pax','ivo'],COURT=['caller','vesper','grim','hollow','sable'];
