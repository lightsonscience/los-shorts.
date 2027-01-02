s=open('ep1.js').read().split('\n')
i=[k for k,l in enumerate(s) if l.startswith('const SH=[];const S=')][0]
h='\n'.join(s[:i+1])
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
r("// ASHBORN 1, The Hunt.","// ASHBORN 2, Ashfall.")
r("time,H,D as MD,WIND}","time,H,D as MD,WIND,PXz}")
r("'tl.json'","'tl2.json'");r("MD.on=1;const M=","MD.on=0;const M=")
r("const S_=120,D=await hill(S_,M)","const S_=120,D=await hill(S_,null)")
r("const PX=z=>9*Math.sin(z*.021)+5*Math.sin(z*.053+1)-4;","const PX=PXz;")
import re
h=re.sub(r"const ARC=new Map\(\[.*?\]\]\);","const ARC=new Map([[2.85,.30],[40.2,-.42],[44,.24],[48.3,-.26],[62.6,.34],[69.5,-.30],[96.6,.30],[99.7,-.22],[118,.2],[126.2,-.25],[146.6,.36],[150.45,-.3],[155.9,.24]]);",h,flags=re.S)
r("const DP={x:-6,z:-108,ry:.10}","const DP={x:12,z:-128,ry:0}")
r("ce.value.set(0,H(0,-70),-70)","ce.value.set(0,20,-60)")
r("U.cover.value=0;","U.cover.value=0;",1)
open('ep2_head.js','w').write(h+'\n')
