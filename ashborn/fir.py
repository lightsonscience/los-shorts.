import sys,bpy,numpy as np;sys.argv=['x'];exec(open('prep.py').read().split("which=")[0])
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
rng=np.random.default_rng(7);obs=sorted(imp('fir_tree_01'),key=lambda o:o.name);src=obs[2];me=src.data
co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);nl=len(me.loops);li=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',li);tri=li.reshape(-1,3)
uv=np.empty(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,3,2);mi=np.empty(len(tri),np.int32);me.polygons.foreach_get('material_index',mi);mats=list(me.materials);nm=[m.name for m in mats];tw=nm.index(next(n for n in nm if 'twig' in n))
nv=len(co);g=coo_matrix((np.ones(nl,np.int8),(tri.ravel(),np.roll(tri,1,1).ravel())),shape=(nv,nv));nc,lb=cc(g,directed=False);tl=lb[tri[:,0]]
f=mi==tw;ids=np.unique(tl[f]);c0=np.zeros((nc,3));n_=np.bincount(lb,minlength=nc)[:,None]
for k in range(3): c0[:,k]=np.bincount(lb,co[:,k],nc)
c0/=n_;print('twigs',len(ids),'extent',np.median([np.ptp(co[tri[tl==i].ravel()],0) for i in ids[:60]],0),flush=True)
def lod(name,keep,grow,solid):
    K=np.zeros(nc,bool);K[rng.choice(ids,int(len(ids)*keep),replace=False)]=True
    V=[];F=[];U=[];M=[]
    t=tri[f&K[tl]];u=uv[f&K[tl]];s=np.sort(t,1);_,ix=np.unique(s,axis=0,return_index=True);t=t[ix];u=u[ix]
    p=co.copy();q=K[lb];p[q]=c0[lb[q]]+(co[q]-c0[lb[q]])*grow
    used,inv=np.unique(t,return_inverse=True);m=bpy.data.meshes.new(name+'_twig');m.from_pydata(p[used].tolist(),[],inv.reshape(-1,3).tolist());l=m.uv_layers.new();l.data.foreach_set('uv',u.ravel());m.materials.append(mats[tw]);o=bpy.data.objects.new(name+'_twig',m);bpy.context.scene.collection.objects.link(o)
    # crown normals point out of the tree, so light wraps round it as it does on a real one
    c=p[used];n=c-np.array([0,0,0]);n[:,2]=(c[:,2]-4)*.35;r=np.hypot(c[:,0],c[:,1])[:,None];n[:,:2]/=np.maximum(r,.2);n[:,2]=.35;n/=np.linalg.norm(n,axis=1)[:,None];m.normals_split_custom_set_from_vertices(n.tolist())
    for j,b in enumerate(mats):
        if j==tw: continue
        t=tri[mi==j];u=uv[mi==j];used,inv=np.unique(t,return_inverse=True);m=bpy.data.meshes.new(name+'_'+b.name[-9:]);m.from_pydata(co[used].tolist(),[],inv.reshape(-1,3).tolist());l=m.uv_layers.new();l.data.foreach_set('uv',u.ravel());m.materials.append(b);o=bpy.data.objects.new(m.name,m);bpy.context.scene.collection.objects.link(o)
        for q in m.polygons: q.use_smooth=True
        dec(o,solid) if 'trunk' in b.name else None
for n,k,gr,s in(('firA',.30,1.75,9000),('firB',.07,3.3,2200)):
    lod(n,k,gr,s)
    for o in bpy.data.objects: o.select_set(o.name.startswith(n))
    bpy.ops.export_scene.gltf(filepath=O+n+'.glb',export_format='GLB',use_selection=True);print(n,[(o.name,len(o.data.polygons)) for o in bpy.data.objects if o.name.startswith(n)],os.path.getsize(O+n+'.glb')//1024,'KB',flush=True)
