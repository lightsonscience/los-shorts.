# the desert engine, made fresh from the Harrow engine every time
import os,re,shutil,glob,numpy as np
from PIL import Image
S='/tmp/claude-0/s/337099311801/scratchpad/'
for f in glob.glob(S+'engG2/*'):
    if f.endswith(('.js','.mjs','.html','.sh','.json')) and not os.path.islink(f): shutil.copy(f,S+'engD/')
for n in('aerial_beach_01','coast_sand_01','dense_sand'):
    o=S+'eng/tx/%s_nh1.png'%n
    if not os.path.exists(o):
        a=np.asarray(Image.open(S+'eng/tx/%s_nor_gl_2k.jpg'%n).convert('RGB').resize((1024,1024),3)).copy();d=np.asarray(Image.open(S+'eng/tx/%s_diff_2k.jpg'%n).convert('L').resize((1024,1024),3)).astype(float)
        lo,hi=np.percentile(d,[2,98]);a[...,2]=np.clip((d-lo)/(hi-lo),0,1)*150+80;Image.fromarray(a).save(o)
p=S+'engD/moor.js';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('const H0=(x,z)=>');j=s.index('\n',i)
s=s[:i]+'''// dunes: long windward backs, steep lee faces, smaller ones riding on them, and a hollow where the camp is
const DO=[2600,2600],dpf=u=>{u-=Math.floor(u);return u<.68?ss(0,.68,u)*.96+.04*u:Math.pow(1-(u-.68)/.32,1.25)};
const H0=(X,Z)=>{const x=X-DO[0],z=Z-DO[1],w=34*fb(x*.006+3,z*.006+8,31,3),d=Math.hypot(x,z);let h=L(10,30,fb(x*.0035,z*.0035,44,2))*dpf((x*.42+z*.90+w*2.2)/170+.16)+3.4*dpf((x*.20+z*.97+w*1.6)/37+.4)*ss(8,60,d)+.55*(fb(x*.05,z*.05,9,3)-.5);const k=ss(46,9,d);h=L(h,DH+.25*Math.sin(x*.16)*Math.cos(z*.13),k);const m=ss(900,3600,d);if(m>0){let q=0,a=1,f=.0007;for(let i=0;i<4;i++){q+=a*(1-Math.abs(2*vn(X*f+i*7,Z*f-i*3,60+i)-1));f*=2.07;a*=.47}h+=m*(Math.pow(q/1.9,2)*620-40)}return h};const DH=14;'''+s[j:]
r("H=RIV.H;","H=H0;")
r("forrest_ground_01_diff","coast_sand_01_diff");r("'mud_forest_diff'","'aerial_beach_01_diff'");r("'forest_leaves_03_diff'","'dense_sand_diff'");r("nh('forrest_ground_01')","nh('coast_sand_01')");r("nh('mud_forest')","nh('aerial_beach_01')");r("nh('forest_leaves_03')","nh('dense_sand')")
i=s.index('  vec4 gw(vec3 p,float pA)');j=s.index('\n',i)
s=s[:i]+"  vec4 gw(vec3 p,float pA){float a=smoothstep(.35,.62,qf(p.xz*.05)),b=smoothstep(.45,.7,qf(p.xz*.021+6.));return vec4((1.-a)*(1.-b)+.001,a*(1.-b),b,0.);}"+s[j:]
r("vec4(.45,.50,.42,.62)","vec4(.05,.05,.05,.0)");r(".16*(qf(P_*.30)-.5)",".05*(qf(P_*.30)-.5)")
i=s.index('   vec3 cg=texture2D(map,P*SC.x)');j=s.index('   // ash has settled')
s=s[:i]+'''   rK=0.;float l0=dot(texture2D(map,P*SC.x).rgb,vec3(.35,.5,.15)),l1=dot(two(m1,P*SC.y,kk),vec3(.35,.5,.15)),l2=dot(texture2D(m2,P*SC.z).rgb,vec3(.35,.5,.15));float lm=(l0*gB.x+l1*gB.y+l2*gB.z);
   vec3 c=mix(vec3(.50,.255,.105),vec3(.66,.40,.19),qf(P*.03+2.))*(.62+1.1*lm)*(.86+.28*n0);c=mix(c,vec3(.40,.16,.07),smoothstep(120.,520.,wP.y)*.8);c=mix(c,vec3(.010,.009,.009),bK*.95);
'''+s[j:]
r("float as=smoothstep(","float as=0.*smoothstep(")
r("vec3 N=normalize(wN+vec3(q.x,0.,-q.y)*1.5*f);","vec2 Pw=wP.xz+vec2(.9*qf(wP.xz*.12),1.6*qf(wP.xz*.09+5.));float rp=dot(Pw,vec2(.30,.954))*5.2,ra=smoothstep(95.,12.,dd)*smoothstep(.80,.93,wN.y);vec3 N=normalize(wN+vec3(q.x,0.,-q.y)*.55*f+vec3(.30,0.,.954)*ra*.26*(cos(rp)+.35*cos(rp*2.+.6)));")
r("float wt=gB.y*","float wt=0.*gB.y*")
# what grows in sand
i=s.index(' const KIND=[');j=s.index('}];',i)+3
s=s[:i]+''' const QM=once(m=>{m.metalness=0;m.side=T.DoubleSide;m.envMapIntensity=.6;tint(m,'#c9c08a',1.0,0,.2);return wind(m,.25,1)}),[qa,qb,dr1_]=await Promise.all([get('quiver_tree_01',QM),get('quiver_tree_02',QM),get('namaqualand_boulder_05',rough('#c88a58',.9))]);const QA=one(qa),QB=one(qb),far0=(x,z)=>Math.hypot(x-DO[0],z-DO[1]);
 const dry=(L_,c)=>L_.map(q=>({p:q.p.map(([g,m])=>{const k=m.clone();k.onBeforeCompile=()=>{};cut(k);k.metalness=0;k.roughness=.9;k.metalnessMap=null;tint(k,c,.55,.15,.5);wind(k,.35);return[g,k]})}));const SD=dry(s2,'#d8b070'),GD=dry(g1.filter(tall),'#e6c482');
 const KIND=[
  {k:'G',cell:3.1,R:130,pick:GD,s:[.7,1.5],ok:(x,z)=>far0(x,z)>9?.62*ss(.44,.60,fb(x*.03,z*.03,21,3)):0},
  {k:'s',cell:6.5,R:210,sh:1,pick:SD,s:[.6,1.3],ok:(x,z)=>far0(x,z)>13?.50*ss(.42,.60,fb(x*.02,z*.02,23,3)):0},
  {k:'r',cell:7.5,R:170,sh:1,pick:dr1_,s:[.12,.42],sink:.1,ok:(x,z)=>far0(x,z)>11?.30:0},
  {k:'b',cell:46,R:620,sh:1,pick:dr1_,s:[.8,2.0],sink:.3,ok:(x,z)=>far0(x,z)>30?.34:0},
  {k:'O',cell:31,R:700,sh:1,pick:[QA,QB,QA],s:[.95,1.9],tilt:.05,sink:.03,ok:(x,z)=>far0(x,z)>22?.40*ss(.40,.58,fb(x*.006,z*.006,27,3)):0}];
'''+s[j:]
r("/[O]/","/[O]/",0)
r("if(q==FA)SHL","if(0)SHL")
# two skies
r("sc.environment=new T.PMREMGenerator(rd).fromEquirectangular(hd).texture;","""const ev0=new T.PMREMGenerator(rd).fromEquirectangular(hd).texture;sc.environment=ev0;{const hn=await new HDRLoader().loadAsync('tx/qwantani_night_puresky_2k.hdr');hn.mapping=T.EquirectangularReflectionMapping;hn.wrapS=T.RepeatWrapping;const ev1=new T.PMREMGenerator(rd).fromEquirectangular(hn).texture;const fh=hn.type==T.HalfFloatType?T.DataUtils.fromHalfFloat:x=>x;let a=0,n=0;for(let i=0;i<hn.image.data.length/2;i+=404){a+=fh(hn.image.data[i])+fh(hn.image.data[i+1])+fh(hn.image.data[i+2]);n+=3}console.log('night sky mean',a/n);W.night=b=>{su.m.value=b?hn:hd;sc.environment=b?ev1:ev0}}""")
s=s.replace('as*(1.-sn)','as')
open(p,'w').write(s)
p=S+'engD/ep2.js';s=open(p).read()
i=s.index('//ENDNEW');s=s[:i]+open(S+'c_dz.js').read()+'\n'+s[i:]
r("MO.blood=","MO.moon={s:'#9db9ff',i:2.4,k:NK,tn:[.80,.92,1.25],cl:.12,h:.6,hc:'#5f7cc0',f:.55,fc:'#8fb0ff',e:.38,fg:'#141d33',fs:'#7f9ce0',v:.8,el:1,x:1,gl:['#8fb0ff',.10],ex:.92};MO.dune={...MO.gold,s:'#ffa65c',i:10,tn:[1.18,.95,.80],fg:'#8a5c3c',el:.26};\nMO.blood=")
r("const MO={gold","const NK=.26;const MO={gold")
r("const MT=[","const MT=[...[] ,")
s=re.sub(r"const MT=\[\.\.\.\[\] ,.*?\];","const MT=[[0,'dune'],[829,'dune'],[829.9,'moon'],[900,'moon'],[901,'moon']];",s,count=1,flags=re.S)
r("window.open_=(i)=>{const s=cur=SH[i];","window.open_=(i)=>{const s=cur=SH[i];M.night(s.a>829);")
r("const q0=C[3][0].position,cx=Math.round(cl(q0.x*.5,-60,60)/20)*20,cz=Math.round(cl(q0.z-40,-60,330)/20)*20;M.land(cx,cz);","M.land(2600,2600);")
r("PH.init(sc,M.RIVw?{WL:M.RIVw}:null,H)","PH.init(sc,null,H)")
r("if(s.o.sh>=150)q.set(0,20,-30)","if(s.o.sh>=150)q.set(2600,20,2590)")
open(p,'w').write(s)
print([ (i,a) for i,a in enumerate(re.findall(r'^ *(?:LN\([^;]*;)*(?:const \w+=[^\n]*?;)?(?:S|N)\(([\d.]+),',s,re.M)) if float(a)>=800])
