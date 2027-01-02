from e1 import ed
ed('hill.js',[
# mouth: the two jaws come apart instead of stretching
("attribute float heat,ao;varying float hT,aO;","attribute float heat,ao,jw;varying float hT,aO,jW;"),
("\\nhT=heat;aO=ao;","\\nhT=heat;aO=ao;jW=jw;"),
("s.fragmentShader='varying float hT,aO;","s.fragmentShader='varying float hT,aO,jW;uniform float uJ;"),
("uD:U.dead});s.vertexShader='attribute float heat","uD:U.dead,uJ:U.jaw});s.vertexShader='attribute float heat"),
("dead:{value:0}};","dead:{value:0},jaw:{value:0}};"),
("  float id;hg=hgt(oP,sm,id);","  ${head?'if(uJ>.10&&(oP.z-2.)/.262>-.03&&jW>.03&&jW<.97)discard;':''}float id;hg=hgt(oP${head?'*1.0':''},sm,id);"),
("+vec3(.62,.62,.60)*(1.-smoothstep(.0,.020,abs(f3(hp*vec3(5.,5.,3.)+6.)-.47)))*mk*.9;sk=mix(sk,sb,mk);skB=mk;}","+vec3(.055,.055,.06)*smoothstep(.45,.75,n2)*mk;sk=mix(sk,sb,mk*.55);skB=mk*.25;}"),
("diffuseColor.rgb*=1.-.35*uD;`)","diffuseColor.rgb*=1.-.35*uD;${head?'if(!gl_FrontFacing){diffuseColor.rgb=mix(vec3(.008),vec3(.060,.052,.054),f3(oP*60.))*(.5+.5*sin(oP.z*260.+n1*6.)*.5+.5);cv=0.;}':''}`)"),
("mix(mix(.86,.58,sm*smoothstep(.4,1.1,hg)),.95,cv)","mix(mix(.80,.36,sm*smoothstep(.4,1.1,hg)),.95,cv)"),
("outgoingLight+=outgoingLight*fz*.5+vec3(.045,.050,.058)*fz*(1.-cv)*aO;","outgoingLight+=outgoingLight*fz*.9+vec3(.085,.094,.112)*fz*(1.-cv)*aO*(.35+.65*clamp(wNn.y*.7+.5,0.,1.));"),
("const SK=skin(0),SH=skin(1),","const SK=skin(0),SH=skin(1);SH.side=T.DoubleSide;const "),
("hw[i*4]=1-w;hw[i*4+1]=w}","hw[i*4]=1-w;hw[i*4+1]=w;JW_[i]=w}hg.setAttribute('jw',new T.BufferAttribute(JW_,1));"),
("hw=new Float32Array(Hd.nv*4);","hw=new Float32Array(Hd.nv*4),JW_=new Float32Array(Hd.nv);"),
("hd.scale.setScalar(.262)","hd.scale.setScalar(.262*(opt.head||1))"),("hill(S,M){","hill(S,M,opt={}){"),
("jb.rotation.x=-.17+.30*(o.jaw||0);","jb.rotation.x=-.17+.30*(o.jaw||0);U.jaw.value=o.jaw||0;"),
("const D={g,by,","const D={ub,skE,g,by,"),
# wings: bigger, three times the feathers, long primaries, fingers that lag and ripple
("{on:'body',sc:1,","{on:'body',sc:1.18,"),("{on:'n3',sc:.50,","{on:'n3',sc:.56,"),("{on:'pelv',sc:.66,","{on:'pelv',sc:.78,"),
("FR=[[0,.34,9],[.10,.36,9],[.24,.40,8],[.40,.46,8],[.56,.62,7]],nS=5","FR=[[0,.24,17],[.07,.25,17],[.16,.28,16],[.27,.32,15],[.40,.40,13],[.55,.50,11],[.66,.86,8]],nS=6"),
("if(q<.07&&r_>1)continue","if(q<.05&&r_>2)continue"),("(4-r_)*(1-v)","(6-r_)*.7*(1-v)"),
("ww=wd*.95*(1-.25*v)","ww=wd*(r_>5?.62:.86)*(1-.35*v)"),
(",bl=-.05*Math.cos(f-.6)*k;",",bl=-.05*Math.cos(f-.6)*k-.018*Math.sin(tt*2.1);F.forEach((q,i)=>{q.y+=sc*(.045*Math.sin(tt*1.7-i*.55-1.1)+.018*Math.sin(tt*3.9-i*1.1))*k});"),
# feathers: fine barbs, pale shaft, black with bone-white worn edges
("float br=.70+.30*sin(bar*6.283*1.0);","float fb=y*150.-abs(x)*22.;float br=1.+.38*sin(fb*6.283)*(1.-smoothstep(.10,.45,fwidth(fb)));"),
("a=mix(mix(vec3(.020,.020,.024),vec3(.50,.50,.49),wf),vec3(.005,.005,.006),.94*smoothstep(.45,1.05,y+.35*(v3(vec3(id*3.1,mU.x*9.,y*5.))-.5)))","wn_=vec3(v3(vec3(id*3.1,x*3.,y*6.)));a=mix(vec3(.010,.010,.012),vec3(.050,.050,.056),wn_*.8+.2*k3(vec3(id,1.,2.)));a=mix(a,vec3(.42,.42,.41),smoothstep(.16,.03,w_-abs(x))*smoothstep(.25,.9,y)*smoothstep(.25,.6,wn_.x)*wf);a=mix(a,vec3(.50,.49,.47),step(.93,k3(vec3(id,7.,1.)))*(1.-y*.7)*.8)"),
("diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.040,.037,.036),sh*.7);","diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.30,.29,.28)*(1.-.7*y),sh*.8);"),
("max(0.,-dot(normal,directionalLights[0].direction))*.28;","max(0.,-dot(normal,directionalLights[0].direction))*.45;reflectedLight.directDiffuse+=vec3(.030,.033,.040)*pow(1.-abs(dot(normal,normalize(vViewPosition))),3.);"),
("color:'#070607',roughness:.55","color:'#131214',roughness:.42"),("reflectedLight.directDiffuse+=vec3(.05,.05,.053)*directionalLights[0].color*b_*(.25+.8*n)*(1.-.5*min(vn,1.))*.10","reflectedLight.directDiffuse+=vec3(.10,.095,.10)*directionalLights[0].color*b_*(.25+.8*n)*(1.-.8*min(vn,1.))*.30"),
])
ed('ep2_head.js',[("const S_=120,D=await hill(S_,null);sc.add(D.g);","const S_=150,D=await hill(S_,null,{head:.90});vesper(D);sc.add(D.g);"),
("feet0={fL:[24,35],fR:[-20,42],hL:[18,-22],hR:[-16,-14]}","feet0={fL:[29,42],fR:[-25,50],hL:[23,-27],hR:[-20,-18]}"),
("z=o.z??DP.z,gy=H(x,z),p=V(x,gy+(o.y??44),z);","z=(o.z??DP.z)-10,gy=H(x,z),sw_=o.sway??1,p=V(x+1.6*Math.sin(t*.47)*sw_,gy+(o.y??44)*1.25+(1.1*Math.sin(t*.95)+.5*Math.sin(t*1.7+1))*sw_,z+1.2*Math.sin(t*.38+2)*sw_);if(o.head){const s0=x=>{const i=Math.floor(x),f=x-i,h=n=>hs(n,91)*2-1,e=f<.14?f/.14:1;return h(i-1)+(h(i)-h(i-1))*e*e*(3-2*e)};const h=o.head,c=t*.8;o={...o,head:{...h,to:h.to.clone().add(V(1.3*s0(c)+.5*Math.sin(t*1.3),.8*s0(c+40)+.5*Math.sin(t*.95-.6),.9*Math.sin(t*.95-.9)).multiplyScalar(sw_)),yaw:(h.yaw||0)+.055*s0(c+.06)*sw_,roll:(h.roll||0)+.10*s0(c*.7+9)*sw_,pitch:(h.pitch||0)+.025*Math.sin(t*.95-1.2)*sw_}}}"),
("flap:.85+.10*Math.sin(t*.8),low:.5,...o}","flap:.85+.20*Math.sin(t*1.05)+.05*Math.sin(t*2.3),low:.5,breath:2.3,ta:2.1,bx:.022*Math.sin(t*.95)*sw_,by:.045*Math.sin(t*.47)*sw_,bz:.03*Math.sin(t*.6+1)*sw_,px:-.02*Math.sin(t*.95)*sw_,py:-.05*Math.sin(t*.47)*sw_,...o,ry,rx:o.rx}"),
("+H(f[0],f[2])+9,","+H(f[0],f[2])+11,"),("q.y=H(q.x,q.z)+10}","q.y=H(q.x,q.z)+12.5}")])
s=open('ep2_head.js').read();i=s.index("import");s=s[:i]+"import {vesper} from './vesper.js';\n"+s[i:];open('ep2_head.js','w').write(s)
s=open('ep2_shots.js').read();s=s.replace("drag(t,{x:-4,z:-70,y:40,wing:1,flap:.5,low:.8,","drag(t,{sway:.15,x:-4,z:-70,y:40,wing:1,flap:.5+.08*Math.sin(t*2.1),low:.8,");open('ep2_shots.js','w').write(s)
