# scans -> light GLB for three.js. foliage is thinned by whole leaves, solids are decimated
import bpy,sys,glob,os,time
import numpy as np
L='/tmp/claude-0/s/337099311801/scratchpad/lib/';O='/tmp/claude-0/s/337099311801/scratchpad/eng/scan/'
def imp(n):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=glob.glob(f'{L}polyhaven-models-*/{n}/1k/*.gltf')[0]);r=[]
    for o in list(bpy.data.objects):
        if o.type!='MESH': continue
        w=o.matrix_world.copy();w.translation=(0,0,0);o.data.transform(w);o.parent=None;o.matrix_world.identity();r.append(o)
    return r
def dec(o,n):
    k=len(o.data.polygons)
    if k<=n: return
    m=o.modifiers.new('d','DECIMATE');m.ratio=n/k;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='d')
def out(n):
    bpy.ops.export_scene.gltf(filepath=O+n+'.glb',export_format='GLB',export_yup=True,export_image_format='AUTO',export_animations=False);print(n,[(o.name,len(o.data.polygons)) for o in bpy.data.objects if o.type=='MESH'],os.path.getsize(O+n+'.glb')//1024,'KB',flush=True)
def thin(o,keep,grow,rng):
    """keep a share of the loose leaves, grow the survivors about their own centre"""
    me=o.data;nv=len(me.vertices);co=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    nl=len(me.loops);li=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',li);tri=li.reshape(-1,3);mi=np.empty(len(tri),np.int32);me.polygons.foreach_get('material_index',mi)
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    g=coo_matrix((np.ones(nl,np.int8),(tri.ravel(),np.roll(tri,1,1).ravel())),shape=(nv,nv));nc,lb=cc(g,directed=False);print(o.name,'parts',nc,[ (m.name,int((mi==i).sum())) for i,m in enumerate(me.materials)],co.min(0),co.max(0),flush=True)
    return me,co,tri,mi,nc,lb
which=sys.argv[1:]
T=time.time()
if 'solid' in which:
    for n,k in(('rock_moss_set_01',5000),('rock_moss_set_02',5000),('boulder_01',16000),('namaqualand_boulder_05',16000),('namaqualand_cliff_02',60000),('coastal_cliff_01',90000),('dead_tree_trunk',16000),('dead_tree_trunk_02',16000),('tree_stump_01',12000),('pine_roots',12000),('dry_branches_medium_01',1600),('bark_debris_01',2500)):
        for o in imp(n): dec(o,k)
        out(n)
if 'leaf' in which:
    for n in('fern_02','grass_medium_01','grass_medium_02','nettle_plant','shrub_02','shrub_04','modular_fort_01'): imp(n);out(n)
if 'firinfo' in which:
    r=np.random.default_rng(3)
    for o in imp('fir_tree_01'):
        me,co,tri,mi,nc,lb=thin(o,1,1,r);sz=np.bincount(lb[tri[:,0]],minlength=nc)
        for i,m in enumerate(me.materials):
            s=sz[np.unique(lb[tri[mi==i,0]])];print('  ',m.name,len(s),np.percentile(s,[0,10,50,90,100]))
print('T',time.time()-T)
