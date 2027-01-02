import json,re
S='/tmp/claude-0/s/337099311801/scratchpad/'
L=json.load(open(S+'len_used.json'));p=S+'engN/ep3_sd.js';s=open(p).read()
s=re.sub(r"/\*LEN\*/.*?/\*END\*/",lambda m:'/*LEN*/'+json.dumps({k:L[k] for k in 's2 s3 f1 f2 f3 dn1 dm1 dr2 dr3 dm2'.split()})+'/*END*/',s,count=1,flags=re.S);open(p,'w').write(s)
