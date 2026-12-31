import sys,re,numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
s=open('/home/claude/ll4/mac/world2.py').read(); a=s.index("    n=210; ax="); b=s.index("    v,f,_,_=marching_cubes(D,0)"); src=s[a:b].replace("n=210","n=118"); import textwrap,math
exec(textwrap.dedent(src))
v,f,_,_=marching_cubes(D,0); sc=np.array([10.4/(n-1),9.2/(D.shape[1]-1),11./(D.shape[2]-1)]); v=v*sc+np.array([-5.2,-6.0,-.6])
o=np.stack([v[:,0],v[:,2],-v[:,1]],1).astype('<f4'); np.concatenate([np.array([len(o),len(f)],'<u4').view('<f4'),o.ravel()]).tofile('titan_v.bin'); f.astype('<u4').tofile('titan_f.bin'); print(len(o),len(f))
