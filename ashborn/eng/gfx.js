// the picture: HDR scene, ambient occlusion, light through fog, depth of field, bloom, film grade
import * as T from 'three';
const VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const DEP=`uniform sampler2D tD;uniform mat4 iP,iV;uniform vec2 nf;
float lin(float d){return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}
vec3 vpos(vec2 u){float d=texture2D(tD,u).r;vec4 p=iP*vec4(vec3(u,d)*2.-1.,1.);return p.xyz/p.w;}`;
const HS=`float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
export function gfx(W,H,samples=4){
 const rd=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});rd.setSize(W,H);rd.shadowMap.enabled=true;rd.shadowMap.type=T.PCFShadowMap;rd.toneMapping=T.NoToneMapping;rd.outputColorSpace=T.SRGBColorSpace;document.body.append(rd.domElement);rd.info.autoReset=false;
 const RT=(w,h,o={})=>new T.WebGLRenderTarget(Math.max(1,w|0),Math.max(1,h|0),{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false,...o});
 const main=RT(W,H,{depthBuffer:true,samples});main.depthTexture=new T.DepthTexture(W,H,T.UnsignedIntType);
 const ao=RT(W/2,H/2),ao2=RT(W/2,H/2),vol=RT(W/4,H/4),vol2=RT(W/4,H/4),A=RT(W,H),B=RT(W,H),mips=[];for(let i=1;i<=6;i++)mips.push([RT(W>>i,H>>i),RT(W>>i,H>>i)]);
 const fsc=new T.Scene(),fcam=new T.OrthographicCamera(-1,1,1,-1,0,1),fq=new T.Mesh(new T.PlaneGeometry(2,2));fq.frustumCulled=false;fsc.add(fq);
 const C={tD:{value:main.depthTexture},iP:{value:new T.Matrix4()},iV:{value:new T.Matrix4()},nf:{value:new T.Vector2()},uT:{value:0},px:{value:new T.Vector2(1/W,1/H)}};
 const mk=(f,u={})=>new T.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{...C,...u},vertexShader:VS,fragmentShader:'varying vec2 u;uniform float uT;uniform vec2 px;\n'+HS+DEP+f});
 const run=(m,t)=>{fq.material=m;rd.setRenderTarget(t);rd.render(fsc,fcam)};
 const tx=()=>({value:null});
 const P={ // every number a shot may want to move
  fog:{col:new T.Color('#5d7080'),sun:new T.Color('#ffca9a'),den:.00026,h0:0,hf:.022,hden:.0016,vol:1,far:900},
  ao:1.15,aoR:3.2,bloom:.16,exp:1,focus:20,ap:0,mb:.5,grade:{sat:1.04,lift:new T.Color('#05070a'),gain:new T.Color('#f8fbff'),con:1.24},vig:.26,grain:.022,flash:0,flashC:new T.Color('#fff'),lines:0,lc:new T.Vector2(.5,.5),invert:0,black:0,heat:0,shock:[0,0,0,0]};
 const mAO=mk(`uniform float R;void main(){vec3 p=vpos(u);if(-p.z>nf.y*.35){gl_FragColor=vec4(1.);return;}vec3 n=normalize(cross(dFdx(p),dFdy(p)));
  vec3 l=vpos(u-vec2(px.x,0.)),r=vpos(u+vec2(px.x,0.)),d=vpos(u-vec2(0.,px.y)),t=vpos(u+vec2(0.,px.y));vec3 dx=abs(l.z-p.z)<abs(r.z-p.z)?p-l:r-p,dy=abs(d.z-p.z)<abs(t.z-p.z)?p-d:t-p;n=normalize(cross(dx,dy));
  float a=h1(gl_FragCoord.xy)*6.283,s=0.;float rr=R*(1.+max(0.,-p.z-30.)*.02);float k=min(.22,rr/-p.z*.8);for(int i=0;i<14;i++){float f=(float(i)+.5)/14.,g=a+float(i)*2.3999;vec2 o=vec2(cos(g),sin(g)*px.y/px.x)*k*f;vec3 q=vpos(u+o)-p;float L=length(q);s+=max(0.,dot(q/L,n)-.06-.0015*-p.z)*smoothstep(rr*1.6,0.,L);}gl_FragColor=vec4(pow(clamp(1.-s/14.*2.1,0.,1.),1.25));}`,{R:{value:3}});
 const mAB=mk(`uniform sampler2D t0;uniform vec2 dir;void main(){float z=lin(texture2D(tD,u).r),s=0.,w=0.;for(int i=-4;i<=4;i++){vec2 q=u+dir*float(i);float d=lin(texture2D(tD,q).r),k=exp(-float(i*i)*.10)*exp(-abs(d-z)*6./(.02*z+.3));s+=texture2D(t0,q).r*k;w+=k;}gl_FragColor=vec4(s/max(w,1e-4));}`,{t0:tx(),dir:{value:new T.Vector2()}});
 // light through mist: march the view ray, ask the shadow map at every step
 const U3={tS:tx(),sM:{value:new T.Matrix4()},sd:{value:new T.Vector3()},fc:{value:P.fog.col},fs:{value:P.fog.sun},fp:{value:new T.Vector4()},vf:{value:new T.Vector2()},pl:{value:[0,1,2].map(()=>new T.Vector4())},pc:{value:[0,1,2].map(()=>new T.Color(0))}};
 const mV=mk(`uniform highp sampler2DShadow tS;uniform mat4 sM;uniform vec3 sd,fc,fs;uniform vec4 fp;uniform vec2 vf;uniform vec4 pl[3];uniform vec3 pc[3];
  float sh(vec3 w){vec4 q=sM*vec4(w,1.);vec3 s=q.xyz/q.w;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.||s.z>1.)return 1.;return texture(tS,vec3(s.xy,s.z-.002));}
  void main(){vec3 vp=vpos(u);vec3 w=(iV*vec4(vp,1.)).xyz,o=(iV*vec4(0.,0.,0.,1.)).xyz,d=w-o;float L=length(d);d/=L;if(texture2D(tD,u).r>.99999)L=mix(3000.,260.,smoothstep(-.01,.22,d.y));float M=min(L,vf.y);float mu=dot(d,sd),ph=.05+1.5*pow(max(mu,0.),9.)+.28*pow(max(mu,0.),3.);float tr=1.;vec3 a=vec3(0.);float j=h1(gl_FragCoord.xy);
   const int N=30;float p0=0.;for(int i=0;i<N;i++){float f=(float(i)+j)/float(N);float t=M*f*f,dt=M*(pow((float(i)+1.)/float(N),2.)-pow(float(i)/float(N),2.));vec3 q=o+d*t;float hh=exp(-max(q.y-fp.z,0.)*fp.w);float n=n3(q*vec3(.018,.035,.018)+vec3(uT*.11,0.,uT*.05))*.65+n3(q*vec3(.06,.09,.06)+vec3(uT*.26,0.,0.))*.35;float de=fp.x+fp.y*hh*smoothstep(.22,.80,n)*1.9;vec3 li=fc*(.62+.25*hh)+fs*ph*sh(q)*vf.x;for(int k=0;k<3;k++)if(pl[k].w>0.){vec3 e=pl[k].xyz-q;li+=pc[k]/(1.+dot(e,e)/(pl[k].w*pl[k].w)*9.);}float e=exp(-de*dt);a+=tr*(1.-e)*li;tr*=e;}
   if(L>M){float e=exp(-(fp.x*.55)*(min(L,nf.y*.8)-M));a+=tr*(1.-e)*(fc*.9+fs*ph*.35*vf.x);tr*=e;}gl_FragColor=vec4(a,tr);}`,U3);
 const mVB=mk(`uniform sampler2D t0;uniform vec2 dir;void main(){float z=lin(texture2D(tD,u).r),w=0.;vec4 s=vec4(0.);for(int i=-4;i<=4;i++){vec2 q=u+dir*float(i);float d=lin(texture2D(tD,q).r),k=exp(-float(i*i)*.09)*exp(-abs(d-z)*2./(.05*z+.5));s+=texture2D(t0,q)*k;w+=k;}gl_FragColor=s/max(w,1e-4);}`,{t0:tx(),dir:{value:new T.Vector2()}});
 const mC=mk(`uniform sampler2D t0,tA,tV;uniform float k;void main(){vec4 c=texture2D(t0,u);float z=lin(texture2D(tD,u).r);
   vec2 v=px*4.;vec4 V=vec4(0.);float w=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 q=u+vec2(x,y)*v*.75;float d=lin(texture2D(tD,q).r),e=exp(-abs(d-z)*3./(.05*z+.4))+1e-4;V+=texture2D(tV,q)*e;w+=e;}V/=w;
   float a=0.;w=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 q=u+vec2(x,y)*px*1.5;float d=lin(texture2D(tD,q).r),e=exp(-abs(d-z)*8./(.02*z+.2))+1e-4;a+=texture2D(tA,q).r*e;w+=e;}a=mix(1.,a/w,k);
   float lu=dot(c.rgb,vec3(.3,.6,.1));a=mix(a,1.,smoothstep(1.2,4.,lu));vec3 col=min(c.rgb,vec3(60.))*mix(vec3(a),vec3(1.),vec3(.10,.05,.03)*(1.-a));gl_FragColor=vec4(col*V.a+V.rgb,1.);}`,{t0:tx(),tA:tx(),tV:tx(),k:{value:1}});
 const mF=mk(`uniform sampler2D t0;uniform float fo,ap,mb;uniform mat4 pVP;uniform vec2 asp;
   float coc(float z){return clamp(ap*abs(z-fo)/max(z,.1),0.,.020);}
   void main(){float z=lin(texture2D(tD,u).r);vec3 c=texture2D(t0,u).rgb;
    if(ap>0.){float r=coc(z);vec3 s=c;float w=1.;float a=h1(gl_FragCoord.xy)*6.283;float R=max(r,.35*ap*.0+.0);for(int i=0;i<36;i++){float f=sqrt((float(i)+.5)/36.);float g=a+float(i)*2.39996;vec2 o=vec2(cos(g),sin(g)*asp.x)*f*.020;float d=lin(texture2D(tD,u+o).r),q=coc(d);if(d>z+.3)q=min(q,r);float e=smoothstep(f*.020-.0016,f*.020+.0004,q);vec3 t=texture2D(t0,u+o).rgb;s+=min(t,vec3(9.))*e;w+=e;}c=s/w;}
    if(mb>0.){vec4 wp=iV*vec4(vpos(u),1.);vec4 q=pVP*wp;vec2 v=(u-(q.xy/q.w*.5+.5))*mb;float l=length(v);if(l>.0007){v*=min(1.,.05/l);vec3 s=c;float j=h1(gl_FragCoord.xy+7.)-.5;for(int i=1;i<17;i++)s+=texture2D(t0,u-v*((float(i)+j)/17.-.5)).rgb;c=s/17.;}}
    gl_FragColor=vec4(c,1.);}`,{t0:tx(),fo:{value:20},ap:{value:0},mb:{value:0},pVP:{value:new T.Matrix4()},asp:{value:new T.Vector2(W/H,1)}});
 const mD=mk(`uniform sampler2D t0;uniform vec2 s;uniform float f;void main(){vec3 c=vec3(0.);float w=0.;for(int x=-1;x<=2;x++)for(int y=-1;y<=2;y++){vec3 q=min(texture2D(t0,u+(vec2(x,y)-.5)*s).rgb,vec3(40.));float k=f>.5?1./(1.+max(q.r,max(q.g,q.b))):1.;c+=q*k;w+=k;}gl_FragColor=vec4(c/w,1.);}`,{t0:tx(),s:{value:new T.Vector2()},f:{value:0}});
 const mU=mk(`uniform sampler2D t0,t1;uniform vec2 s;uniform float k;void main(){vec3 c=texture2D(t0,u).rgb*4.;for(int i=0;i<4;i++){vec2 o=i==0?vec2(1,0):i==1?vec2(-1,0):i==2?vec2(0,1):vec2(0,-1);c+=texture2D(t0,u+o*s).rgb*2.+texture2D(t0,u+vec2(o.x+o.y,o.y-o.x)*s).rgb;}gl_FragColor=vec4(texture2D(t1,u).rgb+c/16.*k,1.);}`,{t0:tx(),t1:tx(),s:{value:new T.Vector2()},k:{value:1}});
 const mO=mk(`uniform sampler2D t0,t1;uniform float bl,ex,sat,con,vig,gr,fl,li,inv,bk,ht;uniform vec2 hk;uniform vec3 lift,gain,flc;uniform vec2 lc;uniform vec4 sk;
   vec3 agx(vec3 c){const mat3 a=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);const mat3 b=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);const mat3 S=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956),Q=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);c=S*c;c=a*c;c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.);vec3 x=c,x2=x*x,x4=x2*x2;c=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;c=pow(max(c,0.),vec3(1.06));c=b*c;c=pow(max(vec3(0.),c),vec3(2.2));c=Q*c;return clamp(c,0.,1.);}
   // one bolt of black lightning out from the clash: x how deep inside the black, y how near its burning edge
   float jag(float r,float s){float x=r*9.;float a=0.,w=1.;for(int i=0;i<3;i++){float f=floor(x);a+=w*(mix(h1(vec2(f,s)),h1(vec2(f+1.,s)),fract(x))-.5);x*=2.3;w*=.52;s+=7.3;}return a;}
   vec2 bolt(vec2 e,float an,float s,float len,float wd){float ca=cos(an),sa=sin(an);vec2 p=vec2(ca*e.x+sa*e.y,-sa*e.x+ca*e.y);if(p.x<.015)return vec2(0.);float r=p.x,t=r/len,o=jag(r,s)*.17*smoothstep(0.,.25,r);float w=wd*(1.-t)*(.55+.9*h1(vec2(floor(r*17.),s)));float d=abs(p.y-o),in_=step(t,1.);vec2 k=vec2(smoothstep(w,w*.55,d),exp(-max(0.,d-w*.7)/(.006+wd*.9)))*in_*smoothstep(1.,.8,t);
    for(int i=0;i<2;i++){float fi=float(i),r0=len*(.22+.30*fi+.16*h1(vec2(s,fi+3.))),q=r-r0;if(q>0.){float sg=h1(vec2(s,fi+9.))>.5?1.:-1.,o0=jag(r0,s)*.17*smoothstep(0.,.25,r0),L_=len*.34,u_=q/L_;float d2=abs(p.y-o0-sg*q*(.5+.5*h1(vec2(s,fi)))-jag(q+2.,s+fi*13.)*.10*smoothstep(0.,.1,q)),w2=wd*.55*(1.-u_);k=max(k,vec2(smoothstep(w2,w2*.5,d2),.8*exp(-max(0.,d2-w2*.7)/(.005+wd*.6)))*step(u_,1.)*smoothstep(1.,.7,u_));}}return k;}
   void main(){vec2 q=u;if(ht>0.){q+=ht*.004*vec2(n3(vec3(u*vec2(26.,40.)-vec2(0.,uT*3.),uT))-.5,n3(vec3(u*vec2(30.,36.)-vec2(3.,uT*3.),uT+9.))-.5);}
    if(sk.w>0.){vec2 e=(u-sk.xy)*vec2(px.y/px.x,1.);float d=length(e),k=exp(-pow((d-sk.z)*16.,2.))*sk.w;q-=normalize(e+1e-5)*k*.035*vec2(px.x/px.y,1.);}
    vec3 c=texture2D(t0,q).rgb;vec3 b4=(texture2D(t0,q+vec2(px.x,0.)).rgb+texture2D(t0,q-vec2(px.x,0.)).rgb+texture2D(t0,q+vec2(0.,px.y)).rgb+texture2D(t0,q-vec2(0.,px.y)).rgb)*.25;c=max(vec3(0.),c+(c-b4)*.32*smoothstep(8.,0.,dot(c,vec3(.33))));
    c=mix(c,texture2D(t1,q).rgb,bl);c*=ex;c=agx(c);c=pow(c,vec3(1./2.2));c=(c-.5)*con+.5;c=mix(lift,gain,max(c,0.));float l=dot(c,vec3(.25,.63,.12));c=mix(vec3(l),c,sat);
    vec2 v=(u-.5)*vec2(.95,1.05);c*=1.-vig*smoothstep(.12,.75,dot(v,v)*1.9);
    if(li>0.){vec2 e=(u-lc)*vec2(px.y/px.x,1.);float a=atan(e.y,e.x)*26.,r=length(e);float id=floor(a),s=h1(vec2(id,floor(uT*24.)));float m=step(.62,s)*smoothstep(.5,.15,abs(fract(a)-.5))*smoothstep(.22+.25*s,.75,r);c=mix(c,vec3(.92),m*li);}
    if(hk.x>0.){vec2 e=(u-lc)*vec2(px.y/px.x,1.);float r=length(e),k=hk.x,sd=floor(uT*12.)+1.,gw=.16+.24*min(k,1.);
     float near=exp(-r*r/(gw*gw));vec3 dk=c*mix(vec3(.30,.20,.25),vec3(1.),near);c=mix(c,dk,min(1.,k*1.05)); // the air goes dark round the blow
     c+=c*near*k*vec3(.70,.34,.38)+vec3(.95,.10,.17)*exp(-r/(gw*1.25))*.26*k; // and the blow lights whatever is near it
     vec2 b=vec2(0.);for(int i=0;i<11;i++){float fi=float(i),s=sd*3.7+fi*17.3;if(fi>3.+9.*min(1.,k))break;float an=(fi+.75*h1(vec2(s,1.)))*.5712;b=max(b,bolt(e,an,s,(.40+.75*h1(vec2(s,2.)))*(.45+.75*hk.y),.007+.014*k*h1(vec2(s,4.))));}
     c+=(vec3(1.35,.07,.17)*b.y*.85+vec3(1.,.72,.78)*pow(b.y,5.)*.75)*min(1.,k*1.4);c=mix(c,vec3(.012,.0,.006),b.x*min(1.,k*1.6));
     float co=exp(-pow(r/(.035+.060*k),2.));c=mix(c,vec3(1.,.97,.95),co*min(1.,k*1.3));}
    c=mix(c,flc,fl);c*=1.-bk;c+=(h1(gl_FragCoord.xy+fract(uT)*517.)-.5)*gr;gl_FragColor=vec4(c,1.);}`,{t0:tx(),t1:tx(),bl:{value:0},ex:{value:1},sat:{value:1},con:{value:1},vig:{value:0},gr:{value:0},fl:{value:0},li:{value:0},inv:{value:0},hk:{value:new T.Vector2()},bk:{value:0},ht:{value:0},lift:{value:P.grade.lift},gain:{value:P.grade.gain},flc:{value:P.flashC},lc:{value:P.lc},sk:{value:new T.Vector4()}});
 const ld=new T.WebGLRenderTarget(W,H,{depthBuffer:false,minFilter:T.LinearFilter,magFilter:T.LinearFilter});
 const mX=mk(`uniform sampler2D t0;float lu(vec2 q){return dot(texture2D(t0,q).rgb,vec3(.3,.6,.1));}void main(){vec3 c=texture2D(t0,u).rgb;float m=dot(c,vec3(.3,.6,.1)),a=lu(u+px*vec2(-1.,-1.)),b=lu(u+px*vec2(1.,-1.)),d=lu(u+px*vec2(-1.,1.)),e=lu(u+px);float lo=min(m,min(min(a,b),min(d,e))),hi=max(m,max(max(a,b),max(d,e)));if(hi-lo>max(.045,hi*.10)){vec2 v=vec2(-((a+b)-(d+e)),(a+d)-(b+e));float r=max((a+b+d+e)*.03125,.0078);v=clamp(v/(min(abs(v.x),abs(v.y))+r),-8.,8.)*px;vec3 A=.5*(texture2D(t0,u+v*(-1./6.)).rgb+texture2D(t0,u+v/6.).rgb),B=A*.5+.25*(texture2D(t0,u-v*.5).rgb+texture2D(t0,u+v*.5).rgb);float q=dot(B,vec3(.3,.6,.1));c=(q<lo||q>hi)?A:B;}gl_FragColor=vec4(c,1.);}`,{t0:tx()});
 const pv=new T.Matrix4(),vp=new T.Matrix4();let had=false;
 return{rd,P,main,vol:U3,cut(){had=false},
  render(sc,cam,sun,t){ cam.updateMatrixWorld();C.iP.value.copy(cam.projectionMatrixInverse);C.iV.value.copy(cam.matrixWorld);C.nf.value.set(cam.near,cam.far);C.uT.value=t;rd.info.reset();
   rd.setRenderTarget(main);rd.clear();rd.render(sc,cam);const tri=rd.info.render.triangles;
   mAO.uniforms.R.value=P.aoR;run(mAO,ao);mAB.uniforms.t0.value=ao.texture;mAB.uniforms.dir.value.set(2/W,0);run(mAB,ao2);mAB.uniforms.t0.value=ao2.texture;mAB.uniforms.dir.value.set(0,2/H);run(mAB,ao);
   const f=P.fog,sm=sun.shadow.map;U3.tS.value=sm.depthTexture;U3.sM.value.copy(sun.shadow.matrix);U3.sd.value.copy(sun.position).sub(sun.target.position).normalize();U3.fp.value.set(f.den,f.hden,f.h0,f.hf);U3.vf.value.set(f.vol,f.far);run(mV,vol);
   mVB.uniforms.t0.value=vol.texture;mVB.uniforms.dir.value.set(4/W,0);run(mVB,vol2);mVB.uniforms.t0.value=vol2.texture;mVB.uniforms.dir.value.set(0,4/H);run(mVB,vol);
   mC.uniforms.t0.value=main.texture;mC.uniforms.tA.value=ao.texture;mC.uniforms.tV.value=vol.texture;mC.uniforms.k.value=P.ao;run(mC,A);
   vp.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);if(!had)pv.copy(vp);mF.uniforms.t0.value=A.texture;mF.uniforms.fo.value=P.focus;mF.uniforms.ap.value=P.ap;mF.uniforms.mb.value=had?P.mb:0;mF.uniforms.pVP.value.copy(pv);run(mF,B);pv.copy(vp);had=true;
   let s=B,w=W,h=H;mips.forEach(([a],i)=>{mD.uniforms.t0.value=s.texture;mD.uniforms.s.value.set(1/w,1/h);mD.uniforms.f.value=i?0:1;run(mD,a);s=a;w=a.width;h=a.height});
   let up=mips[5][0];for(let i=4;i>=0;i--){mU.uniforms.t0.value=up.texture;mU.uniforms.t1.value=mips[i][0].texture;mU.uniforms.s.value.set(1/up.width,1/up.height);mU.uniforms.k.value=1;run(mU,mips[i][1]);up=mips[i][1]}
   const o=mO.uniforms,g=P.grade;o.t0.value=B.texture;o.t1.value=up.texture;up&&(o.bl.value=P.bloom/5);o.ex.value=P.exp;o.sat.value=g.sat;o.con.value=g.con;o.vig.value=P.vig;o.gr.value=P.grain;o.fl.value=P.flash;o.li.value=P.lines;o.hk.value.set(P.hk||0,P.hr||0);o.bk.value=P.black;o.ht.value=P.heat;o.sk.value.set(...P.shock);run(mO,ld);mX.uniforms.t0.value=ld.texture;run(mX,null);return tri}}}
