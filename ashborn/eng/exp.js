// exports the locked cast (meshes, cloth, textures, faces) and their motion for Blender
import * as T from 'three'; import {person,CAST,face} from './char.js';
const Q=new URLSearchParams(location.search);
const post=(n,b)=>fetch('/save/'+n,{method:'POST',body:b});
const png=async c=>await new Promise(r=>c.toBlob(r,'image/png'));
const texDone={};
async function texOut(t,n){if(texDone[n])return;texDone[n]=1;await post('tex/'+n+'.png',await png(t.image))}
const num=u=>({G:u.uG.value.toArray(),H:u.uH.value.toArray()});
let mid=0;const matId=new Map();
export function build(id){const p=person(CAST[id]);if(id=='ezra'&&p.sword)p.sword.visible=true;let n=0;p.list=[];p.root.traverse(o=>{if(!o.isMesh||o==p.face)return;let v=true;for(let q=o;q;q=q.parent)if(!q.visible)v=false;o.userData.xid=n++;o.userData.vis0=v;p.list.push(o)});return p}
async function exportStatic(id){
  const p=build(id),J={id,scale:p.root.scale.x,meshes:[]},bufs=[];let off=0;
  const add=(a)=>{const f=new Float32Array(a),o=off;bufs.push(f);off+=f.length;return[o,f.length]};
  for(const o of p.list){const g=o.geometry.index?o.geometry.toNonIndexed():o.geometry,fl=(p.flows||[]).includes(o),m=o.material,gg=fl?o.geometry:g;
    const e={i:o.userData.xid,flow:fl,hair:o==p.hair,vis:o.userData.vis0,sword:0,n:gg.attributes.position.count};
    for(let q=o;q;q=q.parent)if(q==p.sword)e.sword=1;
    for(const k of['position','normal','uv','hm','ao','rp','color'])if(gg.attributes[k])e[k]=add(gg.attributes[k].array);
    if(gg.index){e.index=add(gg.index.array)}
    const k=m.uuid;if(!matId.has(k)){const q={name:'m'+(mid++),color:m.color?m.color.toArray():[1,1,1],rough:m.roughness??1,metal:m.metalness??0,emis:m.emissive?m.emissive.toArray().map(x=>x*m.emissiveIntensity):[0,0,0],vc:!!m.vertexColors,basic:!!m.isMeshBasicMaterial,ns:m.normalScale?m.normalScale.x:1};
      if(m.userData.u){Object.assign(q,num(m.userData.u));q.rep=m.map.repeat.x;const c=m.map.image;c._n=c._n||('t'+Object.keys(texDone).length);q.map=c._n+'a';q.nor=c._n+'n';q.orm=c._n+'o';q.iron=!!m.metalnessMap;await texOut(m.map,q.map);await texOut(m.normalMap,q.nor);await texOut(m.roughnessMap,q.orm)}
      matId.set(k,q)}
    e.mat=matId.get(k);J.meshes.push(e)}
  // face plate
  {const g=p.face.geometry.index?p.face.geometry.toNonIndexed():p.face.geometry;J.face={n:g.attributes.position.count,position:add(g.attributes.position.array),uv:add(g.attributes.uv.array),normal:add(g.attributes.normal.array)}}
  const all=new Float32Array(off);let w=0;for(const b of bufs){all.set(b,w);w+=b.length}
  await post(id+'.bin',all.buffer);await post(id+'.json',JSON.stringify(J));return J.meshes.length}
const faceDone={};
async function faceOut(id,k){const[ex,gz]=k.split('>');const n=id+'_'+ex+'_'+gz;if(faceDone[n])return n;faceDone[n]=1;await post('face/'+n+'.png',await png(face(person_(id).o,k).image));return n}
const PC={};const person_=id=>PC[id]||(PC[id]=build(id));
window.exportCast=async ids=>{for(const id of ids)console.log(id,await exportStatic(id))};
window.T=T;window.build=build;window.CAST=CAST;window.post=post;window.faceOut=faceOut;
// ---- motion: run one shot at 24 fps, keep what Blender needs on the frames it renders
window.runShot=async(name,step=2)=>{
  const S=(await import('./ep1.js?'+Date.now())).default(T,build);const sh=S[name];if(!sh)throw Error('no shot '+name);
  const P={};for(const k of sh.cast){const[id]=k.split('#');P[k]=build(id)}
  const pre=sh.pre??18,N=Math.round(sh.d*24),fr=[],bufs=[];let off=0;const scene=new T.Scene();for(const k in P)scene.add(P[k].root);
  for(let i=-pre;i<N+1;i++){const t=i/24,dt=i==-pre?0:1/24;
    for(const k in P){const p=P[k];p.idle(t);p.root.visible=true;p.air=0}
    const X=sh.f(t,P,{N})||{};
    for(const k in P){const p=P[k];p.finish(t+50,dt);p.sim(t+50,sh.wind??1)}
    if(i<0||(i%step&&i!=N)){if(sh.after)sh.after(t,P,X);continue}
    scene.updateMatrixWorld(true);if(sh.after)sh.after(t,P,X);
    const F={i,x:X,p:{}};
    for(const k in P){const p=P[k],id=k.split('#')[0],m=[],fl=[];
      for(const o of p.list){let v=p.root.visible;for(let q=o;q&&q!=p.root;q=q.parent)if(!q.visible)v=false;if(!v){m.push(0);continue}m.push(o.matrixWorld.toArray().map(x=>+x.toFixed(5)));
        if((p.flows||[]).includes(o)){const a=new Float32Array(o.geometry.attributes.position.array);fl.push([o.userData.xid,off,a.length]);bufs.push(a);off+=a.length}}
      F.p[k]={m,fl,face:await faceOut(id,p.fk),fm:p.face.matrixWorld.toArray(),vis:p.root.visible};
      if(p.sword){const L=p.sword.userData.len||4.3;F.p[k].sw=[p.sword.localToWorld(new T.Vector3(0,-.9,0)).toArray(),p.sword.localToWorld(new T.Vector3(0,-.5-L,0)).toArray()]}
      F.p[k].hd=p.neck.localToWorld(new T.Vector3(0,.6,0)).toArray()}
    fr.push(F)}
  const all=new Float32Array(off);let w=0;for(const b of bufs){all.set(b,w);w+=b.length}
  await post('shot/'+name+'.bin',all.buffer);await post('shot/'+name+'.json',JSON.stringify({name,d:sh.d,N,cast:sh.cast,set:sh.set||{},frames:fr}));return fr.length};
window.done=1;
