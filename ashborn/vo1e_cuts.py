import numpy as np,subprocess
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000
def dec(f,a=0,b=999,tempo=1):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',S+'vo/'+f,'-af',f'atempo={tempo}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout;return np.frombuffer(o,np.float32).copy()
def cuts(f2,d):
    # which pauses are the ends of lines: group the pieces so each line keeps its share of the time
    x=dec(f2);h=480;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));on=e>np.percentile(e,90)*.055;seg=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+6].any():j+=1
            seg.append((i*.01,j*.01));i=j
        else:i+=1
    seg=[s for s in seg if s[1]-s[0]>.07];n,m=len(d),len(seg);d=np.array(d);d=d*sum(b-a for a,b in seg)/d.sum();INF=1e9
    D=np.full((n+1,m+1),INF);P=np.zeros((n+1,m+1),int);D[0,0]=0
    for a in range(1,n+1):
        for b in range(a,m+1):
            for c in range(a-1,b):
                if D[a-1,c]<INF:
                    w=seg[b-1][1]-seg[c][0];gap=seg[c][0]-seg[c-1][1] if c else .5
                    v=D[a-1,c]+(np.log(w/d[a-1]))**2*4-min(gap,.7)*1.6
                    if v<D[a,b]:D[a,b]=v;P[a,b]=c
    b=m;r=[]
    for a in range(n,0,-1):c=P[a,b];r.append((max(0,seg[c][0]-.04),seg[b-1][1]+.06));b=c
    return r[::-1]
