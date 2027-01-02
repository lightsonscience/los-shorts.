import re,shutil,sys
S='/tmp/claude-0/s/337099311801/scratchpad/'
W=open(S+'engG2/moor.js').read() if 'SWAY' not in open(S+'engG2/moor.js').read() else None
new="""const wind=(m,amp,tree)=>{const o=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{o&&o.call(m,s,r);s.uniforms.uT=time;s.uniforms.uW=WIND;Object.assign(s.uniforms,PH.U);s.vertexShader='uniform float uT,uW;uniform sampler2D uWg,uGt;uniform vec3 uGo;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>'+PH.SWAY(amp,tree))};m.customProgramCacheKey=()=>'p'+amp+(tree?1:0)+(m.userData.k||'');return m}; export const WIND={value:1};"""
for d in sys.argv[1:]:
    p=S+d+'/moor.js';s=open(p).read()
    shutil.copy(S+'phys.js',S+d+'/phys.js')
    if 'PH.SWAY' not in s:
        i=s.index('const wind=(m,amp,tree)=>');j=s.index('export const WIND={value:1};')+len('export const WIND={value:1};')
        s=s[:i]+new+s[j:];k=s.index('import * as T');s=s[:k]+"import * as PH from './phys.js';"+s[k:];open(p,'w').write(s)
    p=S+d+'/fx.js';s=open(p).read()
    if 'PH.blast' not in s:
        s="import * as PH from './phys.js';\n"+s if not s.startswith('//') else s.replace('\n',"\nimport * as PH from './phys.js';\n",1)
        a="return(a,p,R_,life=.45,face)=>{m.visible=";assert s.count(a)==1;s=s.replace(a,"return(a,p,R_,life=.45,face)=>{PH.blast(a,p,R_,life);m.visible=");open(p,'w').write(s)
    p=S+d+'/fireball.js';s=open(p).read()
    if 'PH.blast' not in s:
        s="import * as PH from './phys.js';\n"+s;a="boom(k,a,p,R,cam,col){if(a<0||a>3.3)return;";assert s.count(a)==1;s=s.replace(a,a+"PH.blast(a,p,R*3,1,1.3);");open(p,'w').write(s)
    import os
    p=S+d+'/river.js'
    if os.path.exists(p):
        s=open(p).read()
        if 'uQt' not in s:
            s="import * as PH from './phys.js';\n"+s
            def r(a,b):
                global s
                assert s.count(a)==1,a;s=s.replace(a,b)
            r("uSk:{value:new T.Color(.5,.55,.6)}}","uSk:{value:new T.Color(.5,.55,.6)},...PH.U}")
            r("uniform mat4 uM;uniform float uT;void main(){d_=dp;w=position;","uniform mat4 uM;uniform float uT;uniform sampler2D uQt;uniform vec3 uQo;void main(){d_=dp;w=position;if(uQo.z>0.){vec2 c=(w.xz-uQo.xy)/uQo.z+.5;if(c.x>0.&&c.x<1.&&c.y>0.&&c.y<1.)w.y+=texture2D(uQt,c).x;}")
            r("uniform vec3 uS,uD,uSk;\n","uniform vec3 uS,uD,uSk,uQo;uniform sampler2D uQt;\n")
            r("-(hgt(w.xz+vec2(0.,e))-h)/e*.30));vec3 V","-(hgt(w.xz+vec2(0.,e))-h)/e*.30));float wk=0.;if(uQo.z>0.){vec2 c=(w.xz-uQo.xy)/uQo.z+.5;vec2 b=smoothstep(vec2(0.),vec2(.06),c)*smoothstep(vec2(1.),vec2(.94),c);float k=b.x*b.y,o=.0052;if(k>0.){vec4 m=texture2D(uQt,c);vec2 g=vec2(texture2D(uQt,c+vec2(o,0.)).x-texture2D(uQt,c-vec2(o,0.)).x,texture2D(uQt,c+vec2(0.,o)).x-texture2D(uQt,c-vec2(0.,o)).x)/(2.*o*uQo.z);n=normalize(n+vec3(-g.x,0.,-g.y)*k*1.1);wk=m.y*k;}}vec3 V")
            r("fo*=.35+.65*vn(w.xz*9.-vec2(uT*18.,0.));","fo*=.35+.65*vn(w.xz*9.-vec2(uT*18.,0.));fo=max(fo,wk*(.35+.9*vn(w.xz*7.-vec2(uT*12.,0.))));")
            open(p,'w').write(s)
def main(p,w):
    s=open(p).read()
    if 'PHW' in s:return
    i=s.index('window.frame=');s=s[:i]+"PH.init(sc,M.RIVw?{WL:M.RIVw}:null,H);const PHP=()=>typeof ALLP=='function'?ALLP():[...Object.values(P),...(typeof XP=='undefined'?[]:XP)];\n// let the wind, the grass and the water settle into where this moment finds them\nconst PHW=(s,t)=>{PH.drop0();pose(s,t-1.5,0);PH.clear(t-1.5,PHP(),s.o.water);for(let i=1;i<18;i++){PH.drop0();pose(s,t-1.5+i/12,1/12);PH.step(t-1.5+i/12,1/12,PHP())}PH.drop0()};window.phst=()=>PH.stats();\n"+s[i:]
    a="const t=f/FPS,s=cur;pose(s,t,1/FPS);";k=s.index(a,s.index('window.frame='));s=s[:k]+"const t=f/FPS,s=cur;if(first)PHW(s,t);PH.drop0();pose(s,t,1/FPS);PH.step(t,first?1/12:1/FPS,PHP());"+s[k+len(a):]
    k=s.index('import * as T');s=s[:k]+"import * as PH from './phys.js';"+s[k:];open(p,'w').write(s)
F={'engG2':['ep2.js'],'engG1':['ep1.js'],'engN':['ep3.js','ep3_tail.js']}
for d in sys.argv[1:]:
    for f in F.get(d,[]):
        if f=='ep3_tail.js':
            s=open(S+'engN/ep3_tail.js').read()
            if 'PHW' not in s:
                h=open(S+'engN/ep3_head.js').read()
                if 'phys.js' not in h: open(S+'engN/ep3_head.js','w').write(h.replace('import * as T',"import * as PH from './phys.js';import * as T",1))
                t="import * as T from 'x';"+s;open('/tmp/claude-0/s/337099311801/scratchpad/_t.js','w').write(t);main('/tmp/claude-0/s/337099311801/scratchpad/_t.js',0);q=open('/tmp/claude-0/s/337099311801/scratchpad/_t.js').read().replace("import * as PH from './phys.js';import * as T from 'x';",'');open(S+'engN/ep3_tail.js','w').write(q)
        else: main(S+d+'/'+f,0)
