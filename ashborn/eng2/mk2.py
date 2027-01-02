# turns the Episode 1 land into Harrow: same country, with the origin moved down into the town square
import re
def ed(p,R):
    s=open(p).read()
    for a,b in R:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('moor.js',[
("const TOWN=[-330,-1120];","const TOWN=[0,0];"),
("export const base=(x,z)=>{const d=Math.hypot(x,z);","export const sq=(x,z)=>Math.hypot(Math.max(0,Math.abs(x)-64)*1.1,Math.max(0,z<0?-z-170:z-150));\nconst raw=(X,Z)=>{const x=X-330,z=Z-1120,d=Math.hypot(x,z);"),
(" return h};\nexport const H="," return h};const H00=raw(0,0);export const base=(x,z)=>{const k=ss(150,0,sq(x,z)),h=raw(x,z)-H00;return h*(1-k)+k*(.10*(vn(x*.22,z*.22,5)-.5))};\nexport const H="),
("const path=(x,z)=>Math.abs(x-(9*Math.sin(z*.021)+5*Math.sin(z*.053+1)-4));","export const PXz=z=>(9*Math.sin(z*.021)+5*Math.sin(z*.053+1)-4)*ss(60,240,z);const path=(x,z)=>Math.min(z>0?Math.abs(x-PXz(z)):99,Math.max(Math.abs(x)-31,z-175,-z-58,0)*1.6);"),
("PXz=z=>9*Math.sin(z*.021)+5*Math.sin(z*.053+1)-4,",""),
("pa[k]=z>-62?1.25-path(x,z)*.17:0","pa[k]=z<900?1.25-path(x,z)*.17:0"),
("let GR=[];W.land=()=>{","let GR=[],LC=[0,0];W.land=(cx=LC[0],cz=LC[1])=>{LC=[cx,cz];const patch=(a,b,c,d,st,ho)=>patch_(a+cx,b+cx,c+cz,d+cz,st,ho&&[ho[0]+cx,ho[1]+cx,ho[2]+cz,ho[3]+cz]);"),
(" const patch=(x0,x1,z0,z1,st,hole)"," const patch_=(x0,x1,z0,z1,st,hole)"),
("if(d<26||path(x,z)<15&&z>-70)return 0;","if(sq(x,z)<34||path(x,z)<15)return 0;"),
("if(t<330)return .02;return ss(.37,.50,wood(x,z))*.92","if(t<330)return .05;return ss(.37,.50,wood(x,z))*.92"),
("Math.hypot(x-TOWN[0],z-TOWN[1])<340)continue;add(A_","sq(x,z)<90)continue;add(A_"),
("const CV=await(await fetch('cams.json')).json(),","const CV=[],"),
("for(const r of[22,18,14]){","for(const r of[]){"),
("const u=hs(i,4,77);" if 0 else "if(Math.hypot(x,z)<11||inF(x,z,-14))continue;","if(z<185)continue;"),
("for(let i=0;i<150;i++){const z=150-i*2.1","for(let i=0;i<220;i++){const z=620-i*2.1"),
("{const SP=[[TOWN[0]-60,TOWN[1]+70,1],[TOWN[0]+150,TOWN[1]-90,1.3],[TOWN[0]-210,TOWN[1]-60,.9],[260,-760,1.1]","{const SP=[[-240,-330,1],[290,-420,1.3],[-360,-160,.9],[260,-760,1.1]"),
(" {const N=90,q=new T.InstancedMesh(new T.PlaneGeometry"," if(0){const N=90,q=new T.InstancedMesh(new T.PlaneGeometry"),
("if(Math.hypot(x-TOWN[0],z-TOWN[1])<34||","if(sq(x,z)<16||Math.abs(x)<24&&z>0||"),
("for(let i=0;i<420;i++){const a=hs(i,1)*6.283,r=300*Math.pow(hs(i,2),.62)","for(let i=0;i<900;i++){const a=hs(i,1)*6.283,r=420*Math.pow(hs(i,2),.62)"),
("W.breaker=RU.breaker;","W.breaker=RU.breaker;W.RU=RU;"),
])
s=open('moor.js').read()
i=s.index(" add(RU.BIG,PXz(70)-72");j=s.index("\n",i);s=s[:i]+" add(RU.BIG,PXz(520)-62,520,1,.35,16,.5);add(RU.FELL,PXz(430)+60,425,1.15,-.7,14,.3);add(RU.tower[0],-190,40,1.25,0,6,.5);add(RU.arch[0],PXz(330)+2,330,1.5,0,5,.3);"+s[j:]
s=s.replace("z<-62","false").replace("z>-62","true").replace("z>-90","true").replace("z>-70","true");open('moor.js','w').write(s)
# the church: a nave that breaks open, a bell tower in two parts
ed('ruins.js',[(" const BG_={};const breaker=",""" const fullW=(len,hg,M,sd_,f,bh=.5,th=.6)=>{const G=[];for(let r=0;r<hg/bh;r++){let x=-len/2-(r%2?.35:0),k=0;while(x<len/2){const q=L(.7,1.25,hs(r,k,sd_)),cx=x+q/2,cy=(r+.5)*bh;k++;x+=q;if(cx<-len/2-.1||cx>len/2+.1||f&&!f(cx,cy))continue;G.push(box(q-.02,bh-.02,th,M.clone().multiply(Mx(cx,cy,0)),r*97+k*13+sd_*1009))}}return G};
 const church=s=>{const w=9.5,d=17,h=8.6,an=Math.atan(1.25),sl=w/2/Math.cos(an)+.6,pt=(x,c,r,y0,y1)=>Math.abs(x-c)<r&&y0<1e9&&0,lan=(x,y,c,r,a,b)=>Math.abs(x-c)<r*Math.sqrt(cl((b-y)/1.4))&&y>a&&y<b;
  const fr=(x,y)=>y<h+(w/2-Math.abs(x))*1.25&&!lan(x,y,0,1.35,-1,3.9)&&Math.hypot(x,y-8.0)>1.75,bk=(x,y)=>y<h+(w/2-Math.abs(x))*1.25&&!lan(x,y,0,1.2,2.4,8),si=(x,y)=>!lan(((x+40)%3.4)-1.7,y,0,.62,2.0,6.6);
  const G=[...fullW(w,h*1.72,Mx(0,0,d/2),s,fr),...fullW(w,h*1.72,Mx(0,0,-d/2),s+1,bk),...fullW(d,h,Mx(-w/2,0,0,0,PI/2),s+2,si),...fullW(d,h,Mx(w/2,0,0,0,PI/2),s+3,si)];
  for(const e of[-1,1])for(let i=0;i<6;i++){const z=-8.5+i*3.4;for(let r=0;r<12;r++)G.push(box(L(1.5,.7,r/12),.56,.9,Mx(e*(w/2+.65-.3*r/12),(r+.5)*.58,z),r*7+i*31+e));G.push(box(.5,1.5,.5,Mx(e*(w/2+.55),7.6,z,0,PI/4),i+e*9))}
  for(let i=0;i<14;i++){const a=i/14*6.283;G.push(box(.82,.34,.8,Mx(Math.cos(a)*1.85,8.0+Math.sin(a)*1.85,d/2+.1,0,0,a+PI/2),i+400))}for(let i=0;i<6;i++){const a=i/6*PI;G.push(box(.10,1.7,.16,Mx(Math.cos(a)*.85,8+Math.sin(a)*.85,d/2,0,0,a+PI/2),i+430))}for(let i=0;i<11;i++){const a=i/10*PI;G.push(box(.7,.42,1.1,Mx(Math.cos(a)*1.65,2.6+Math.sin(a)*1.65,d/2+.15,0,0,a+PI/2),i+460))}
  const W_=[];for(const e of[-1,1])for(let i=0;i<9;i++)for(let j=0;j<18;j++){const a=(i+.5)/9*sl,z=(j-8.5)*.98;W_.push(box(sl/9+.10,.16,.96,Mx(e*a*Math.cos(an),h+w/2*1.25+.3-a*Math.sin(an),z,0,0,-e*an),i*17+j*5+e+s,1))}for(let j=0;j<9;j++)W_.push(beam(V(-w/2,h,(j-4)*1.9),V(w/2,h,(j-4)*1.9),.3,j));return[G,W_]};
 const SHF=15;const shaft=s=>{const w=5.6,G=[];for(const[x,z,a,k]of[[0,w/2,0,0],[0,-w/2,0,1],[-w/2,0,PI/2,2],[w/2,0,PI/2,3]])G.push(...fullW(w,SHF,Mx(x,0,z,0,a),s+k,(q,y)=>!(Math.abs(q)<.32&&(y%5)>2.6&&(y%5)<4.3),.55,.8));for(const e of[-1,1])for(const f of[-1,1])for(let r=0;r<SHF/.8;r++)G.push(box(1.15,.78,1.15,Mx(e*w/2,(r+.5)*.8,f*w/2),r+e*40+f*90));const W_=[];for(let k=1;k<4;k++)for(let i=0;i<4;i++)W_.push(beam(V(-2.5,k*3.6,-1.6+i),V(2.5,k*3.6,-1.6+i),.26,i+k*9));return[G,W_]};
 const belfry=s=>{const w=5.6,hh=5.4,G=[],ar=(q,y)=>!(Math.abs(q)<1.75*Math.sqrt(cl((4.4-y)/1.6))&&y>.55&&y<4.4);for(const[x,z,a,k]of[[0,w/2,0,0],[0,-w/2,0,1],[-w/2,0,PI/2,2],[w/2,0,PI/2,3]])G.push(...fullW(w,hh,Mx(x,0,z,0,a),s+k,ar,.45,.75),box(w+.9,.34,.9,Mx(x,0,z,0,a),k+70),box(w+1,.42,1.0,Mx(x,hh,z,0,a),k+80));for(const e of[-1,1])for(const f of[-1,1]){for(let r=0;r<7;r++)G.push(box(1.1,.78,1.1,Mx(e*w/2,(r+.5)*.8,f*w/2),r+e*40+f*90));G.push(box(.55,2.2,.55,Mx(e*w/2,hh+1.3,f*w/2,0,PI/4),e*3+f+60))}const W_=[];for(let r=0;r<15;r++){const y=hh+.3+r*.62,q=L(w*.52,.12,r/15);for(const[a,b,c]of[[0,q,0],[0,-q,0],[-q,0,PI/2],[q,0,PI/2]])for(let i=0;i<4;i++)W_.push(box(q*2/4+.03,.68,.18,Mx(a+(c?0:(i-1.5)*q/2),y,b+(c?(i-1.5)*q/2:0),0,c,0),r*11+i+a*3+b,1))}return[G,W_]};
 const KN={house:whole,tower:tall,church,shaft,belfry};const BG_={};const breaker="""),
("(kind=='house'?whole:tall)(sd_)","KN[kind](sd_)"),
("return{breaker,","const solid=[1,2,3,4].map(s=>{const[a,b]=whole(s);return{p:[[mergeGeometries(a),stone],[mergeGeometries(b),wood]]}});return{breaker,stone,wood,iron,clothM,solid,SHF,box,beam,Mx,merge:mergeGeometries,"),
])
# the dragon in the church: same black body, a black skull, white wings, and bells on its halo
ed('hill.js',[("sk=mix(sk,sb,mk);skB=mk;","sb=mix(vec3(.006),vec3(.016),n2)*(.5+.5*cr)+vec3(.62,.62,.60)*(1.-smoothstep(.0,.020,abs(f3(hp*vec3(5.,5.,3.)+6.)-.47)))*mk*.9;sk=mix(sk,sb,mk);skB=mk;"),
("float wf=step(.50,k3(vec3(id,3.1,7.7)))","float wf=step(.16,k3(vec3(id,3.1,7.7)))"),("vec3(.40,.40,.395),wf),vec3(.005,.005,.006),smoothstep(.12,.62,y","vec3(.50,.50,.49),wf),vec3(.005,.005,.006),.94*smoothstep(.45,1.05,y"),
("[['n4',.235,.035,-.03,.026,.32,[1.42,0,.15]],['n4',.285,.035,-.06,.020,-.23,[1.95,0,-.25]],['body',.40,.66,-.06,.040,.12,[1.45,0,0]],['body',.48,.70,-.10,.024,-.17,[1.85,0,.35]]]","[['n4',.20,.03,-.04,.020,.30,[1.57,0,0]],['n4',.33,.03,-.05,.016,-.10,[1.57,0,0]],['n4',.17,.03,.02,.010,.55,[.5,0,.35]]]"),
("m.castShadow=true;m.frustumCulled=false;sp_.add(m);","m.castShadow=true;m.frustumCulled=false;sp_.add(m);if(rad>.3){const bp=[[.001,.0],[.30,-.02],[.42,-.14],[.50,-.55],[.62,-.85],[.86,-1.02],[.80,-1.06],[.55,-.86]].map(([a,b])=>new T.Vector2(a*.030,b*.046)),bq=new T.InstancedMesh(new T.LatheGeometry(bp,24),ringM,16);bq.castShadow=true;bq.frustumCulled=false;q.userData.bells=(tt)=>{for(let i=0;i<16;i++){const a=i/16*PI*2+sp_.rotation.y,o=new T.Object3D();o.position.set(Math.cos(a)*rad,0,Math.sin(a)*rad);o.rotation.set(-PI/2,0,0);o.rotateZ(.35*Math.sin(tt*2.6+i*1.7));o.translateY(-.012);o.updateMatrix();bq.setMatrixAt(i,o.matrix)}bq.instanceMatrix.needsUpdate=true};q.add(bq)}"),
("w.sp_.rotation.y=(o.wspin??t)*w.sp*(o.wrate??1)","w.sp_.rotation.y=(o.wspin??t)*w.sp*(o.wrate??1);w.q.userData.bells&&w.q.userData.bells(t)"),
])
ed('char.js',[("Object.assign(CAST,{\n","Object.assign(CAST,{\n aldous:{look:'aldous',style:'part',hair:'#a8a29a',skin:'#dcbba4',iris:'#8a7a4a',brow:'#77706a',cool:1,age:1.0,s:1.18,seed:19},\n")])
