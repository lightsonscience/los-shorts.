from e1 import ed
ed('ruins.js',[("'vec3 transformed=fC+fR*(position-fP);')","'vec3 transformed=fC+fR*(position-fP);if(uB>0.&&uSr>0.&&length(fC-bc.xyz)>1.2){vec3 wc=(modelMatrix*vec4(fC,1.)).xyz,sd_=uS1-uS0;float su=clamp(dot(wc-uS0,sd_)/dot(sd_,sd_),0.,1.);vec3 qd=wc-uS0-sd_*su;if(length(qd*vec3(1.,.6,1.))<uSr)transformed=vec3(0.,-400.,0.);}')"),
("Object.assign(s.uniforms,U);","Object.assign(s.uniforms,U,SEG);"),("s.vertexShader=FALL+'\\n'+","s.vertexShader='uniform vec3 uS0,uS1;uniform float uSr;'+FALL+'\\n'+"),
("export async function ruins(","// fallen pieces that would lie between the lens and the people are left out of that shot\nexport const SEG={uS0:{value:new T.Vector3()},uS1:{value:new T.Vector3()},uSr:{value:0}};\nexport async function ruins(")])
s=open('ep2_head.js').read();s="import {SEG} from './ruins.js';\n"+s;open('ep2_head.js','w').write(s)
t=open('ep2_shots.js').read()
a=" const q0=C[3][0].position,cx="
assert t.count(a)==1
t=t.replace(a," {const g=({227.3:[V(2,3,47),11],234.3:[V(-8,3,57),8],222.9:[V(0,3,42),5]})[s.a];SEG.uSr.value=g?g[1]:0;if(g){SEG.uS0.value.copy(C[3][0].position);SEG.uS1.value.copy(g[0])}}\n"+a)
open('ep2_shots.js','w').write(t)
ed('ep2_shots.js',[("hit(t0,h1,.75,p1)+.9*hit(t0,h2,.85,p2)+hit(t0,h3,1.35,p3)","hit(t0,h1,.6,p1)+.9*hit(t0,h2,.7,p2)+hit(t0,h3,1.15,p3)"),
("L(-27,0,k)","L(-27,0,k)")][:1])
