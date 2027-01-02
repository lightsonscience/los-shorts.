import sys,bpy,numpy as np;sys.argv=['x'];exec(open('prep.py').read().split("which=")[0])
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
rng=np.random.default_rng(5);O='/tmp/claude-0/s/337099311801/scratchpad/eng2/scan/'
src=imp('island_tree_02')[0];me=src.data;nv=len(me.vertices);co=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);nl=len(me.loops);li=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',li);tri=li.reshape(-1,3)
uv=np.empty(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,3,2);mi=np.empty(len(tri),np.int32);me.polygons.foreach_get('material_index',mi);mats=list(me.materials);nm=[m.name for m in mats];print(nm,co.min(0),co.max(0),flush=True)
lf=next(i for i,n in enumerate(nm) if 'leaves' in n);br=next(i for i,n in enumerate(nm) if 'branches' in n)
g=coo_matrix((np.ones(nl,np.int8),(tri.ravel(),np.roll(tri,1,1).ravel())),shape=(nv,nv));nc,lb=cc(g,directed=False);tl=lb[tri[:,0]];f=mi==lf;ids=np.unique(tl[f]);n_=np.bincount(lb,minlength=nc)[:,None];c0=np.stack([np.bincount(lb,co[:,k],nc) for k in range(3)],1)/n_
print('leaves',len(ids),'tris each',f.sum()/len(ids),flush=True);ctr=np.median(c0[ids],0)
sz=np.bincount(tl[mi==br],minlength=nc);bid=np.argsort(-sz)
def mk(nme,t,u,p,mt,nrm=None):
    used,inv=np.unique(t,return_inverse=True);m=bpy.data.meshes.new(nme);m.from_pydata(p[used].tolist(),[],inv.reshape(-1,3).tolist());l=m.uv_layers.new();l.data.foreach_set('uv',u.ravel());m.materials.append(mt);o=bpy.data.objects.new(nme,m);bpy.context.scene.collection.objects.link(o)
    for q in m.polygons:q.use_smooth=True
    if nrm is not None:
        n=p[used]-nrm;n/=np.linalg.norm(n,axis=1)[:,None]+1e-6;n[:,2]+=.35;n/=np.linalg.norm(n,axis=1)[:,None];m.normals_split_custom_set_from_vertices(n.tolist())
    return o
from scipy.spatial import ConvexHull
# every leaf keeps its own shape as a six-sided card, so there can be six times as many of them
def cards(name,n,grow):
    o=np.argsort(tl[f],kind='stable');T_=tri[f][o];U_=uv[f][o];g_=tl[f][o];st=np.r_[0,np.flatnonzero(np.diff(g_))+1,len(g_)];pick=rng.choice(len(st)-1,min(n,len(st)-1),replace=False);V=[];F=[];Q=[]
    for i in pick:
        t=T_[st[i]:st[i+1]].ravel();u=U_[st[i]:st[i+1]].reshape(-1,2);p=co[t]
        try:h=u[ConvexHull(u).vertices]
        except Exception:continue
        while len(h)>6:
            e=np.roll(h,1,0);d=np.roll(h,-1,0);h=np.delete(h,np.argmin(np.abs((e[:,0]-h[:,0])*(d[:,1]-h[:,1])-(e[:,1]-h[:,1])*(d[:,0]-h[:,0]))),0)
        A=np.linalg.lstsq(np.c_[u,np.ones(len(u))],p,rcond=None)[0];q=np.c_[h,np.ones(len(h))]@A;c=p.mean(0);q=c+(q-c)*grow;k=len(V)
        V+=q.tolist()
        for j in range(1,len(h)-1):F.append((k,k+j,k+j+1));Q+=[h[0],h[j],h[j+1]]
    V=np.array(V);m=bpy.data.meshes.new(name);m.from_pydata(V.tolist(),[],F);l=m.uv_layers.new();l.data.foreach_set('uv',np.array(Q).ravel());m.materials.append(mats[lf]);ob=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(ob)
    for q in m.polygons:q.use_smooth=True
    nr=V-ctr;nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-6;nr[:,2]+=.35;nr/=np.linalg.norm(nr,axis=1)[:,None];m.normals_split_custom_set_from_vertices(nr.tolist())
for n,a,gr,so,bs in(('oakA',17000,1.55,5000,9000),('oakB',3200,3.3,900,1200)):
    cards(n+'_twig',a,gr)
    for j,b in enumerate(mats):
        if j==lf:continue
        o=mk(n+'_'+('branch' if j==br else 'trunk'),tri[mi==j],uv[mi==j],co,b);dec(o,bs if j==br else so)
    for o in bpy.data.objects:o.select_set(o.name.startswith(n))
    bpy.ops.export_scene.gltf(filepath=O+n+'.glb',export_format='GLB',use_selection=True);print(n,[(o.name,len(o.data.polygons)) for o in bpy.data.objects if o.name.startswith(n)],flush=True)
