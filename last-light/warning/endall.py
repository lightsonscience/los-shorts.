import json,subprocess,glob,os,sys,cv2,numpy as np
TT='/home/claude/tt/'; OUT='/home/claude/ec/'; os.makedirs(OUT,exist_ok=True)
FC={1:(59,.5,.32,.62),2:(39,.47,.33,.5),3:(92,.65,.35,.6),4:(61,.5,.35,.55),5:(29,.45,.2,.4),6:(79,.4,.25,.45),7:(11,.47,.33,.6),8:(42,.5,.33,.6),9:(84,.4,.28,.5),10:(13,.4,.35,.6),11:(95,.5,.6,.8),12:(55,.5,.5,.9),13:(39,.5,.36,.55),14:(88,.5,.33,.55),15:(23,.5,.36,.55),16:(23,.5,.35,.6),17:(89,.4,.15,.3),18:(32,.5,.33,.6),19:(70,.4,.2,.4),20:(94,.45,.4,.5),21:(18,.5,.36,.4),22:(117,.5,.45,.4),23:(108,.5,.42,.4),24:(33,.6,.3,.5),25:(71,.5,.42,.4),26:(108,.5,.4,.5),27:(110,.5,.35,.6),28:(107,.5,.3,.5),29:(100,.72,.38,.4),30:(43,.5,.42,.45),31:(4,.2,.4,.4),32:(50,.45,.35,.6),33:(28,.5,.4,.5),34:(50,.55,.4,.5),35:(64,.5,.32,.6),36:(106,.5,.35,.6),37:(74,.55,.28,.3),38:(74,.5,.2,.4),39:(32,.5,.35,.6),40:(68,.6,.3,.45),41:(60,.5,.3,.6),42:(48,.5,.33,.6),43:(73,.5,.4,.5),44:(23,.45,.28,.5),45:(78.1,.5,.32,.35),46:(84,.45,.72,.5),48:(76,.45,.2,.4),49:(79.8,.5,.45,.7),50:(76.6,.5,.4,.5),51:(78,.5,.42,.4),52:(62,.5,.3,.5),53:(69,.5,.4,.7),54:(39,.5,.4,.45),55:(41.9,.5,.7,.6),56:(26,.5,.3,.5),57:(31,.5,.38,.4),58:(22,.6,.4,.3),59:(47.5,.72,.2,.35),60:(34,.55,.3,.3),61:(37.8,.45,.2,.3),62:(31,.5,.38,.5),63:(8,.5,.4,.5),64:(6,.5,.35,.5),65:(39.6,.78,.5,.3),66:(33,.7,.17,.33),67:(6,.5,.4,.5),68:(28,.6,.35,.5),69:(118,.5,.42,.4),70:(28,.5,.4,.75),71:(38,.5,.35,.6)}
LO={1:"a child's bedroom",2:"a rented house",3:"the cornfield",4:"a dead woman's garden",5:"a hallway closet",6:"a nursery",7:"a funeral",8:"the school nurse's office",9:"the last house awake",10:"an empty bed",11:"under the ice",12:"the middle of the lake",13:"a locked box",14:"an attic",15:"a family game table",16:"the public pool",17:"an unset table",18:"a front lawn",19:"a boy's bedroom",20:"a babysitter's bag",21:"under a child's bed",22:"an operating room",23:"Bus 9",24:"the corner of a room",25:"a hearing aid",26:"a doorbell",27:"a test kit",28:"Room 9",29:"a missed call",30:"a closet",31:"the back seat of a car",32:"a dog's collar",33:"the other side of a door",34:"a school bus",35:"a crib",36:"the cave",37:"an empty chair",38:"under the school",39:"a church drain",40:"inside the walls",41:"the school furnace",42:"a kitchen table",43:"the crater",44:"a cellar",45:"a confession booth",46:"under the choir",47:"the tree line",48:"a telephone pole",49:"behind your house",50:"Route Nine",51:"a dead letter box",52:"a hunting blind",53:"the lighthouse",54:"behind a wall",55:"a puddle",56:"a crow's nest",57:"the extra hour",58:"the tunnel",59:"the empty swing",60:"Aunt Ruth's oven",61:"the school gym",62:"under the bridge",63:"under a pillow",64:"a white van",65:"a gap in the wall",66:"the lost and found",67:"an open field",68:"a blanket",69:"the grocery store",70:"a crawl space",71:"a buried coffin"}
SU={11:"the Borrower",12:"the Borrower",13:"the Borrower",15:"one mask too many",24:"something that is not a chair",26:"a face that is not a face",47:"a face that is not a face",32:"something that is not a dog",56:"a voice that is not a voice",25:"a voice that is not a voice",29:"a voice that is not a voice"}
SD=["a face that is not a face","something wearing a person","a child who is not a child","the last one who saw it","something that is still there"]
W="it was never the monsters they were children once the town made a deal in winter every name you hear was given look at the last light it is still on count the doors one of them was not there before he knows the way home do not let him in we are sorry the list is not finished your name is next keep watching it learns from being watched again".split()
def wrap(s,n=28):
    L=[];c=''
    for w in s.split():
        if len(c)+len(w)+1>n: L.append(c); c=w
        else: c=(c+' '+w).strip()
    return L+[c]
def msg(n,v):
    if v==0: return ["The following footage is for","HOLLOW CREEK eyes ONLY.","Distribution of this tape","to the public is punishable","by imprisonment.","If you somehow discovered","this tape destroy it."]
    if v==1: return wrap("This recording was recovered from "+LO[n]+".")+["Viewing it outside the","town limits is a federal","offense. If you are watching","this, you were not supposed","to find it."]
    return wrap("The following footage contains "+SU.get(n,SD[n%5])+".")+["Do not pause. Do not rewind.","Do not watch it","a second time.","It learns from being watched."]
def has(code,L):
    it=iter(''.join(L).lower()); return all(c in it for c in code)
def tail(f,d):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,d-14)),'-i',f,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout; x=np.abs(np.frombuffer(r,np.float32)); k=400; e=x[:len(x)//k*k].reshape(-1,k).mean(1); i=np.nonzero(e>e.max()*.16)[0][-1]; b=max(0,d-14)+(i+1)*k/8000; return b-2.1,min(d,b+.05)
def one(f):
    n=int(os.path.basename(f)[:2]); o=OUT+os.path.basename(f)
    if os.path.exists(o): return
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout); t,cx,cy,w=FC[n]; R=np.random.RandomState(1000+n)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(min(t,d-.2)),'-i',f,'-frames:v','1','/tmp/ef.png']); im=cv2.imread('/tmp/ef.png'); H,Wd=im.shape[:2]; cw,ch=int(Wd*w),int(H*w); x=int(np.clip(cx*Wd-cw/2,0,Wd-cw)); y=int(np.clip(cy*H-ch/2,0,H-ch)); cv2.imwrite('/tmp/ef.jpg',im[y:y+ch,x:x+cw]); cv2.imwrite(OUT+f'f{n:02d}.png',cv2.resize(im[y:y+ch,x:x+cw],(108,192),interpolation=cv2.INTER_AREA))
    vs=[(n+k)%3 for k in range(3)]; code=W[(n-1)%len(W)]; v=next((v for v in vs if has(code,msg(n,v))),None)
    if v is None: code='run'; v=next(v for v in vs if has(code,msg(n,v)))
    a,b=tail(f,d); C=dict(seed=1000+n,code=code,pick=.3,counter=f'0:{R.randint(60):02d}:{R.randint(60):02d}:{R.randint(24):02d}',lines=msg(n,v),face='/tmp/ef.jpg',voice=[f,a,b],out='/tmp/ecv.mp4',hold=round(2.7+.3*R.rand(),2)); json.dump(C,open('/tmp/ecc.json','w'))
    r=subprocess.run([sys.executable,'/home/claude/ll4/endcard.py','/tmp/ecc.json'],capture_output=True,text=True); assert 'glitch' in r.stdout,r.stderr[-400:]
    cap=int(min(7500,86*8192/(d+4))); r=subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-i','/tmp/ecv.mp4','-filter_complex','[0:v]scale=1080:1920,setsar=1,fps=24,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[b];[0:a]aresample=48000,aformat=channel_layouts=stereo[c];[1:a]aresample=48000,aformat=channel_layouts=stereo[e];[a][c][b][e]concat=n=2:v=1:a=1[v][s]','-map','[v]','-map','[s]','-c:v','libx264','-preset','veryfast','-crf','17','-maxrate',f'{cap}k','-bufsize',f'{cap*2}k','-c:a','aac','-b:a','192k','-movflags','+faststart','/tmp/eco.mp4'],capture_output=True,text=True); assert r.returncode==0,r.stderr[-400:]
    os.replace('/tmp/ec.png',OUT+f'e{n:02d}.png'); subprocess.run(['cp','/tmp/eco.mp4',o]); print(n,code,v,round(d,1),cap,os.path.getsize(o)>>20,flush=True)
if __name__=='__main__':
    for f in sorted(glob.glob(TT+'*.mp4')):
        n=int(os.path.basename(f)[:2])
        if len(sys.argv)>1 and str(n) not in sys.argv[1:]: continue
        if n==47 and '47' not in sys.argv[1:]: continue
        try: one(f)
        except Exception as x: print('FAIL',n,repr(x)[:400],flush=True)
