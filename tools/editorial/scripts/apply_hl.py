import json,sys
D='/tmp/claude-0/-home-claude/eaa34c0b-74e7-523d-8ecc-ea3ad3b4867b/scratchpad/review2/'
p='/home/claude/metal-multiverse.html'; s=open(p).read()
k0='ALB_D = '; i=s.index(k0)+len(k0); A,end=json.JSONDecoder().raw_decode(s,i)
n=0
for N in sys.argv[1:]:
  F=json.load(open(D+f'style_final_{N}.json')); C=json.load(open(D+f'cross{N}.json'))
  for k,v in F.items():
    if k not in A or not v.get('hl'): print('skip',k); continue
    A[k]['hl']=v['hl']; n+=1
    mj=[x for x in v.get('moved',[]) if x]; me=[x for x in v.get('moved_en',[]) if x]
    if mj: A[k]['more']=[' '.join(mj),' '.join(me) if me else ' '.join(mj)]
    else: A[k].pop('more',None)
    have={u for _,u in A[k]['src']}
    for u in (C.get(k,{}).get('final_sources') or [])[:4]:
      if u and u not in have:
        lab='Wikipedia' if 'wiki' in u else u.split('/')[2].replace('www.','')
        A[k]['src'].append([lab,u]); have.add(u)
s=s[:i]+json.dumps(A,ensure_ascii=False)+s[end:]
open(p,'w').write(s); print('applied',n)
