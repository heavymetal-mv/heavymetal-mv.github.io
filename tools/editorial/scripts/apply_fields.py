import json,sys
p='/home/claude/metal-multiverse.html'; s=open(p).read()
k0='ALB_D = '; i=s.index(k0)+len(k0); A,end=json.JSONDecoder().raw_decode(s,i)
n=0
for f in sys.argv[1:]:
  O=json.load(open(f))
  for k,v in O.items():
    if k not in A or not isinstance(v,dict) or v.get('unchecked'): continue
    for fld in ['s','bg','pos']:
      if v.get(fld) and len(v[fld])==2 and v[fld][0]: A[k][fld]=v[fld]
    if isinstance(v.get('rec'),list) and all(isinstance(x,list) and len(x)==2 for x in v['rec']): A[k]['rec']=v['rec']
    have={u for _,u in A[k]['src']}
    for lab,u in v.get('add_src') or []:
      if u not in have: A[k]['src'].append([lab,u]); have.add(u)
    n+=1
s=s[:i]+json.dumps(A,ensure_ascii=False)+s[end:]
open(p,'w').write(s); print('applied',n)
