import json,sys
p='/home/claude/metal-multiverse.html'; s=open(p).read()
k0='ALB_D = '; i=s.index(k0)+len(k0); A,end=json.JSONDecoder().raw_decode(s,i)
F=json.load(open(sys.argv[1])); n=0
for k,v in F.items():
  if k in A and v.get('hl') and len(v['hl'])==2: A[k]['hl']=v['hl']; n+=1
s=s[:i]+json.dumps(A,ensure_ascii=False)+s[end:]
open(p,'w').write(s); print('applied',n)
# export all 100 hl for next round
if len(sys.argv)>2:
  import re
  ex=json.loads(re.search(r'const ESSENTIAL_EXTRA = (\[.*?\]);',s).group(1))
  j=s.index('const ALBUMS'); e=s.index('];',j); AL=json.loads(s[s.index('[',j):e+1])
  ess=[a[0]+'|'+a[1] for a in AL if a[5]]+ex
  ks=[k for k in ess if k in A]
  for h in range(2): json.dump({k:{'hl':A[k]['hl']} for k in ks[h*50:(h+1)*50]},open(sys.argv[2]+f'_{h}.json','w'),ensure_ascii=False,indent=1)
