import json,sys
p='/home/claude/metal-multiverse.html'; s=open(p).read()
k0='ALB_D = '; i=s.index(k0)+len(k0); A,end=json.JSONDecoder().raw_decode(s,i)
n=0
for f in sys.argv[1:]:
  for k,v in json.load(open(f)).items():
    if k not in A or not isinstance(v,dict) or v.get('unchecked'): continue
    for fld in ['s','bg','hl','pos']:
      if v.get(fld) and len(v[fld])==2 and v[fld][0]: A[k][fld]=v[fld]
    if v.get('more') and v['more'][0]: A[k]['more']=v['more']
    else: A[k].pop('more',None)
    if isinstance(v.get('rec'),list): A[k]['rec']=[x for x in v['rec'] if isinstance(x,list) and len(x)==2]
    if isinstance(v.get('src'),list) and v['src']:
      have={u for _,u in A[k]['src']}
      for x in v['src']:
        if isinstance(x,list) and len(x)==2 and x[1] not in have: A[k]['src'].append(x); have.add(x[1])
    n+=1
s=s[:i]+json.dumps(A,ensure_ascii=False)+s[end:]
open(p,'w').write(s); print('applied',n)
