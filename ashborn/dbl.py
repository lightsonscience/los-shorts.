import numpy as np,json,contextlib,io
from scipy.signal import fftconvolve
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000;g={}
with contextlib.redirect_stdout(io.StringIO()):exec(open(S+'vo1e.py').read(),g)
def sc(y,a,b,q):
    w=y[int(max(a,0)*SR):int(b*SR)];c=np.abs(fftconvolve(w,q[::-1],'full')).max();return c/(np.linalg.norm(q)**2)
for name in('slow1_dbl','slow1'):
    y=np.fromfile(S+f'vo/{name}.f32',np.float32);r=[]
    for l in json.load(open(S+'eng/slow1.json')):
        for id in(l['id'],{'mal1':'d17','sera3':'c13'}.get(l['id'])):
            if id in g['C'] and id[0]!='x':
                o=next(x for x in g['L'] if x['id']==id);q=g['y'][int(o['t']*SR):int(o['e']*SR)]
                r.append((round(float(sc(y,l['t']-1,l['e']+1,q)),2),id))
    print(name,'strongest trace of an old take (1 = fully there)',sorted(r,reverse=True)[:4])
