// the people of Harrow, each kneeling in three ways on the same vertices: praying, looking up, bowing
import * as T from 'three';import {person,CAST} from './char.js';
const V=(x,y,z)=>new T.Vector3(x,y,z),WHO=['osric','maeve','nadia','pax','theo','wren'];window.OUT=[];
for(const k of WHO){const P=person(CAST[k]);const sc=new T.Scene();sc.add(P.root);const R={};
 for(const[n,o]of Object.entries({A:{T:.20,N:.42,H:.02,ry:0,r:{L:[-.17,2.55,1.02,1],R:[.17,2.55,1.02,1]},th:.06,kn:1.50,dy:0},C:{T:-.02,N:-.12,H:0,ry:0,r:null,th:.06,kn:1.50,dy:0},B:{T:.78,N:.55,H:.62,r:{L:[-.62,.10,2.9,1],R:[.62,.10,2.9,1]},th:-.95,kn:1.95,dy:-.25}})){
  P.dyn=null;let t=10;for(let i=0;i<46;i++){t+=1/24;P.idle(t);P.still=0;P.legL.rotation.set(o.th,0,.02);P.legR.rotation.set(o.th,0,-.02);P.knee=o.kn;P.torso.rotation.x=o.T;P.neck.rotation.x=o.N;P.hip.rotation.x=o.H;P.exact=1;if(o.r)P.reach=o.r;P.grip={L:.1,R:.1};P.wind=.15;P.set('shut');P.finish(t,1/24);P.sim(t,1)}
  P.root.updateMatrixWorld(true);const vs=[],ns=[],ix=[];let off=0,sole=9;for(const s of['L','R']){const q=P['shin'+s].getWorldPosition(V(0,0,0));sole=Math.min(sole,q.y)}
  P.root.traverse(m=>{if(!m.isMesh||!m.visible||m==P.face||m.material.isMeshBasicMaterial||m.material.side==T.BackSide)return;let p=m;while(p){if(!p.visible)return;p=p.parent}const g=m.geometry.index?m.geometry:m.geometry,a=g.attributes.position,N=g.attributes.normal,nm=new T.Matrix3().getNormalMatrix(m.matrixWorld),v=V(0,0,0);for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(m.matrixWorld);vs.push(v.x,v.y,v.z);v.fromBufferAttribute(N,i).applyMatrix3(nm).normalize();ns.push(v.x,v.y,v.z)}if(g.index)for(let i=0;i<g.index.count;i++)ix.push(off+g.index.getX(i));else for(let i=0;i<a.count;i++)ix.push(off+i);off+=a.count});
  const gy=sole-.42*P.root.scale.x;for(let i=1;i<vs.length;i+=3){vs[i]-=gy;if(vs[i]<.04)vs[i]=.04+.02*vs[i]/9}R[n]=[vs,ns,ix]}
 OUT.push([k,R]);console.log(k,R.A[0].length/3,R.B[0].length/3,R.A[2].length/3)}
const b64=a=>{const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)};
window.get=(i)=>{const R=OUT[i][1];return{k:OUT[i][0],ix:b64(new Uint32Array(R.A[2])),...Object.fromEntries(['A','C','B'].flatMap(n=>[['p'+n,b64(new Float32Array(R[n][0]))],['n'+n,b64(new Float32Array(R[n][1]))]]))}};window.done=1;
