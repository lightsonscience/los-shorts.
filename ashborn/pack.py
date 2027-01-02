# each ground: colour, and one picture holding slope x, slope y and height
import cv2,glob,numpy as np
L='/tmp/claude-0/s/337099311801/scratchpad/lib/';O='/tmp/claude-0/s/337099311801/scratchpad/eng/tx/'
r=[]
for n in('cobblestone_floor_08','cobblestone_floor_04','mossy_cobblestone','grassy_cobblestone','forest_leaves_03','leaves_forest_ground','leafy_grass','mud_forest','forrest_ground_01','forest_floor','forest_ground_04'):
    d=glob.glob(f'{L}polyhaven-textures-*/{n}/2k')[0];f=lambda k,fl=1:cv2.imread(glob.glob(f'{d}/*{k}*2k.jpg')[0],fl)
    c=f('diff');m=f('nor_gl');h=f('disp',0).astype(np.float32);a,b=np.percentile(h,[1,99]);h=np.clip((h-a)/(b-a+1e-6),0,1)*255
    cv2.imwrite(O+n+'_nh.png',np.dstack([h.astype(np.uint8),m[:,:,1],m[:,:,2]]));cv2.imwrite(O+n+'_diff_2k.jpg',c,[1,94]);r.append(cv2.resize(c,(420,420)));print(n,c.reshape(-1,3).mean(0).round())
cv2.imwrite(L+'../b.jpg',np.vstack([np.hstack(r[:5]),np.hstack(r[5:10])]))
