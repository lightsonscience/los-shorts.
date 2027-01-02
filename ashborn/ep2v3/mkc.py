import json,re,sys
sys.argv=['x'];ns={};exec(open('cutw.py').read().split("if __name__")[0],ns);NEW=ns['NEW']
LEN={k:round(v[2]-v[1],3) for k,v in NEW.items()}
import os,glob
def lens():
    f='lens.json'
    if os.path.exists(f):return json.load(open(f))
    return {}
LEN.update(lens())
json.dump(LEN,open('len_used.json','w'))
for d,src,dst in(('engG2',['c_a.js','c_b.js','c_c.js','c_d.js','c_e.js'],'ep2.js'),):
    s=open(d+'/'+dst).read();i=s.index('//NEW\n');j=s.index('//ENDNEW')
    body='const LEN='+json.dumps(LEN)+';\n'+'\n'.join(open(d+'/'+x).read() for x in src if os.path.exists(d+'/'+x))
    s=s[:i]+'//NEW\n'+body+'\n'+s[j:]
    if 'for(const f_ of late)' not in s:
        s=s.replace("stepC();cam.updateMatrixWorld()","for(const f_ of late)f_();late.length=0;stepC();cam.updateMatrixWorld()",1).replace("ji._tr=0;HW=null;","late.length=0;ji._tr=0;HW=null;",1)
    open(d+'/'+dst,'w').write(s)
    S=re.findall(r'^ *(?:LN\([^;]*;)*(?:const \w+=[^\n]*?;)?(?:S|N)\(([\d.]+),([\d.]+)',s,re.M)
    print(d,len(S),' '.join(f'{i}:{a}' for i,(a,b) in enumerate(S) if float(a)>=500))
