"""Models v2. Same people, same outfits, same blocks. Hair becomes one solid sculpted piece, cloth and skin get PBR surfaces that hold still.
call upgrade() after finish()"""
import bpy,math,numpy as np,bmesh
from mathutils import Vector as Vec
from mathutils.bvhtree import BVHTree
import kit
from kit import lin
def _fade(N,L,near=6,far=20):
    """fine detail is let go with distance, so it can never shimmer"""
    c=N.new('ShaderNodeCameraData'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=near; r.inputs[2].default_value=far; r.inputs[3].default_value=1; r.inputs[4].default_value=0; L(c.outputs['View Distance'],r.inputs[0]); return r.outputs[0]
def hairmat(col):
    n='solidhair_'+col; m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=.36; b.inputs['Specular IOR Level'].default_value=.45; b.inputs['Coat Weight'].default_value=.25; b.inputs['Coat Roughness'].default_value=.18
    tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,5,.7); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],no.inputs[0]); no.inputs['Detail'].default_value=1; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.28; r.inputs[4].default_value=.50; L(no.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness'])
    bu=N.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.02; q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.22; L(_fade(N,L),q.inputs[0]); L(q.outputs[0],bu.inputs['Strength']); L(no.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); return m
def clothmat(m):
    if m.get('v2'): return
    m['v2']=1; N=m.node_tree.nodes; L=m.node_tree.links.new; b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]; tc=N.new('ShaderNodeTexCoord'); a=[]
    for d in('X','Z'): w=N.new('ShaderNodeTexWave'); w.bands_direction=d; w.inputs['Scale'].default_value=26; L(tc.outputs['Object'],w.inputs[0]); a.append(w.outputs[1])
    mx=N.new('ShaderNodeMath'); mx.operation='MULTIPLY'; L(a[0],mx.inputs[0]); L(a[1],mx.inputs[1]); bu=N.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0035; q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.5; L(_fade(N,L,3,8),q.inputs[0]); L(q.outputs[0],bu.inputs['Strength']); L(mx.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.70; r.inputs[4].default_value=.94; L(tc.outputs['Object'],no.inputs[0]); L(no.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness'])
def solidhair(K,vox=.032):
    H=[o for o in K.children_recursive if o.type=='MESH' and not o.name.startswith(('pig','hairsolid')) and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('hair_','#')) and (o.data.materials[0].name.startswith('hair_') or o.name.startswith('ha'))]
    if not H: return None
    cols={}
    for o in H: c=o.data.materials[0].name.replace('hair_','')[:7]; cols[c]=cols.get(c,0)+len(o.data.polygons)
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); Ki=K.matrix_world.inverted(); v=[];f=[]
    for o in H:
        if o.data.shape_keys:
            for k in o.data.shape_keys.key_blocks[1:]: k.value=0
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    for o in H:
        e=o.evaluated_get(dg); me=e.to_mesh(); M=Ki@o.matrix_world; k=len(v); v+=[M@p.co for p in me.vertices]; f+=[tuple(q+k for q in p.vertices) for p in me.polygons]; e.to_mesh_clear()
    # look at the haircut from every side and keep only its outer shape: one closed, solid piece
    bv=BVHTree.FromPolygons(v,f); C=Vec((0,.02,.62)); nu,nv=192,120; rr=np.full((nv+1,nu),np.nan)
    for j in range(nv+1):
        ph=math.pi*j/nv; sp,cp=math.sin(ph),math.cos(ph)
        for i in range(nu if 0<j<nv else 1):
            t=2*math.pi*i/nu; d=Vec((sp*math.cos(t),sp*math.sin(t),cp)); h=bv.ray_cast(C+d*4,-d)
            if h[0] is not None and h[3]<3.75: rr[j,i]=(h[0]-C).length
        if j in(0,nv): rr[j,:]=rr[j,0]
    from scipy.ndimage import median_filter,gaussian_filter,binary_closing,binary_opening,distance_transform_edt
    has=~np.isnan(rr); pad=np.hstack([has]*3); pad=binary_closing(pad,np.ones((9,9)),border_value=0)|pad; pad=binary_opening(pad,np.ones((5,5))); hs=pad[:,nu:2*nu]; hs[:int(nv*.17)]=True
    R=np.where(has,rr,0); T=np.hstack([np.where(has,rr,np.nan)]*3); ix=distance_transform_edt(np.isnan(T),return_distances=False,return_indices=True); T=T[tuple(ix)]; T=median_filter(T,9,mode='nearest'); T=gaussian_filter(T,1.6,mode='nearest')
    ph=np.pi*np.arange(nv+1)[:,None]/nv; th=2*np.pi*np.arange(nu)[None]/nu; dx,dy,dz=np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th),np.cos(ph)*np.ones_like(th)
    head=(np.abs(dx/.60)**5+np.abs(dy/.58)**5+np.abs(dz/.62)**5+1e-9)**(-1/5); r=np.maximum(T[:,nu:2*nu],head+.045)
    M3=np.hstack([hs.astype(float)]*3); M3=gaussian_filter(M3,.8)[:,nu:2*nu]; k=np.clip((M3-.30)/.4,0,1); r=(head-.10)*(1-k)+r*k; r[0]=r[0].mean(); r[-1]=min(r[-1].min(),head[-1].min()-.1)
    X=np.stack([dx*r,dy*r+.02,dz*r+.62],-1); q=X.reshape(-1,3); lowz=q[:,2]<.02; q[lowz&(q[:,1]>0),1]+=(.02-q[lowz&(q[:,1]>0),2])*.30
    fc=[(j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu) for j in range(nv) for i in range(nu)]; n=bpy.data.meshes.new('hairsolid'); n.from_pydata(q.tolist(),[],fc); o=bpy.data.objects.new('hairsolid',n); kit.link(o,K); n.materials.append(hairmat(max(cols,key=cols.get))); n.polygons.foreach_set('use_smooth',[True]*len(n.polygons)); n.update()
    for q in H: q.hide_render=True; q.hide_viewport=True
    return o
def upgrade(bodies=None):
    for r in(bodies or kit.BODIES):
        try: solidhair(r['neck'])
        except ReferenceError: continue
        for o in r['root'].children_recursive:
            if o.type!='MESH': continue
            for m in o.data.materials:
                if m and m.use_nodes:
                    b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
                    if b and b[0].inputs['Sheen Weight'].default_value>.2: clothmat(m)
                    for n in m.node_tree.nodes:
                        if n.type=='TEX_IMAGE': n.interpolation='Cubic'
def stable(spp=48):
    e=bpy.context.scene.eevee; e.taa_render_samples=spp; e.use_shadows=True; e.shadow_ray_count=3; e.shadow_step_count=10; bpy.context.scene.render.filter_size=1.5
