import * as PH from './phys.js';
// an explosion you could stand in front of: a ball of burning gas marched through step by step, white at the heart, orange, red, then black smoke rolling over the top of it
import * as T from 'three';
const N=`float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}float f4(vec3 p){return n3(p)*.52+n3(p*2.13+3.1)*.27+n3(p*4.4+7.7)*.14+n3(p*9.1+1.3)*.07;}`;
const V=(x,y,z)=>new T.Vector3(x,y,z);
export const makeFire=(par,n=4)=>{const P=[];for(let k=0;k<n;k++){
 const u={a:{value:0},R:{value:1},c:{value:V(0,0,0)},sd:{value:k*7.3},dr:{value:V(0,1,0)},md:{value:0},tc:{value:V(1,1,1)},tm:{value:0}};
 const m=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({transparent:true,depthWrite:false,premultipliedAlpha:true,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:u,
 vertexShader:`varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
 fragmentShader:N+`varying vec3 w;uniform float a,R,sd,md;uniform vec3 c,dr,tc;uniform float tm;
 void main(){vec3 ro=(cameraPosition-c)/R,rd=normalize(w-cameraPosition);float b=dot(ro,rd),q=dot(ro,ro)-1.45*1.45,d=b*b-q;if(d<0.)discard;d=sqrt(d);float t0=max(0.,-b-d),t1=-b+d;if(t1<0.)discard;
 float st=(t1-t0)/26.,j=h3(vec3(gl_FragCoord.xy,sd));vec3 C=vec3(0.);float A=0.;float age=a,cool=exp(-age*(md>.5?.25:1.55)),rise=age*.42;
 for(int i=0;i<26;i++){vec3 p=ro+rd*(t0+st*(float(i)+j));float r=length(p);vec3 s=p*2.1;s.y-=rise*2.4;s+=sd;
  // rolling: push the lookup round by a slower noise
  s+=.85*(vec3(n3(s*.8+age*.9),n3(s*.8+9.+age*.7),n3(s*.8+21.-age*.8))-.5);
  float n=f4(s);float e=1.02-r+(n-.5)*1.55;if(md>.5){e=.92-length(p*vec3(1.25,.72,1.25)+vec3(0.,.25,0.))+(n-.52)*1.7*(.6+.5*p.y);}
  float dn=smoothstep(.0,.30,e);if(dn<.01)continue;
  float ht=clamp(e*1.15*cool+(n-.46)*1.25*cool+.10*cool-.16*(1.-cool)*max(0.,p.y+.3),0.,1.);if(md>.5)ht=clamp(e*.85+(n-.45)*.7-.35*max(0.,p.y),0.,1.);
  vec3 f=mix(vec3(.018,.014,.013),vec3(.75,.05,.008),smoothstep(.06,.22,ht));f=mix(f,vec3(4.2,.95,.10),smoothstep(.20,.42,ht));f=mix(f,vec3(8.5,4.0,1.1),smoothstep(.42,.68,ht));f=mix(f,vec3(13.,10.5,6.5),smoothstep(.68,.95,ht));
  {float l=dot(f,vec3(.45,.40,.15));f=mix(f,l*tc*1.25+max(0.,l-4.)*.55,tm);}
  f+=vec3(.10,.085,.08)*(1.-smoothstep(.05,.25,ht))*(.35+.65*smoothstep(-.6,.9,p.y+.4*p.x));
  float al=dn*(md>.5?.20*smoothstep(.04,.28,ht)+.02:.34)*st*13.;al=clamp(al,0.,1.);C+=(1.-A)*al*f;A+=(1.-A)*al;if(A>.985)break;}
 float fd=md>.5?1.:1.-smoothstep(1.9,3.4,age);gl_FragColor=vec4(C*fd,A*fd);}`}));
 m.frustumCulled=false;m.visible=false;m.renderOrder=6+k;par.add(m);const L=new T.PointLight('#ff8a3c',0,260,1.3);par.add(L);P.push({m,u,L})}
 const use=(k,age,p,R,cam,md,col)=>{const q=P[k%P.length];q.u.tm.value=col?1:0;if(col){q.u.tc.value.set(...col);q.L.color.setRGB(...col)}else q.L.color.set('#ff8a3c');q.u.c.value.copy(p);q.u.R.value=R;q.u.a.value=age;q.u.md.value=md;q.m.visible=true;q.m.position.copy(p).lerp(cam.position,Math.min(.6,R*.4/Math.max(1,p.distanceTo(cam.position))));const d=cam.position.distanceTo(q.m.position);q.m.lookAt(cam.position);q.m.scale.setScalar(R*1.75*Math.max(1,d/Math.max(1,d-.2*R)));return q};
 return{off(){P.forEach(q=>{q.m.visible=false;q.L.intensity=0})},
 // k: which one. a: seconds since it went off. p: where. R: how big it gets
 boom(k,a,p,R,cam,col){if(a<0||a>3.3)return;PH.blast(a,p,R*3,1,1.3);const g=R*(.30+.70*(1-Math.exp(-a*7)))*(1+.16*a),c=p.clone();c.y+=R*(.25+.38*a);const q=use(k,a,c,g,cam,0,col);q.L.position.copy(c);q.L.intensity=R*95*Math.exp(-a*3.2)*(1+.2*Math.sin(a*60))},
 // a fire that keeps burning
 burn(k,t,p,R,cam,i=1,col){const c=p.clone();c.y+=R*.72;const q=use(k,t,c,R,cam,1,col);q.L.position.copy(c);q.L.intensity=R*22*i*(.85+.12*Math.sin(t*13+k)+.08*Math.sin(t*29))}}};
