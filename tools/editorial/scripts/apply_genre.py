import json,sys
p='/home/claude/metal-multiverse.html'; s=open(p).read()
j=s.index('const ALBUMS'); a0=s.index('[',j); e=s.index('];',j)+1
seg=s[a0:e]; rows=json.loads(seg)
ch=json.load(open(sys.argv[1])) if sys.argv[1].endswith('.json') else []
extra=[{'artist':x[0],'title':x[1],'to':x[2]} for x in json.loads(sys.argv[2])] if len(sys.argv)>2 else []
n=0
for c in (ch.get('changes',ch) if isinstance(ch,dict) else ch)+extra:
  for r in rows:
    if r[0]==c['artist'] and (c.get('title') in ('*',None) or r[1]==c['title']) and r[4]!=c['to']:
      r[4]=c['to']; n+=1
# keep the original one-row-per-line layout
out='[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n]'
s=s[:a0]+out+s[e:]
open(p,'w').write(s); print('changed',n)
