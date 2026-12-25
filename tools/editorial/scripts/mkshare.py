# build small share pages: a/<album>.html and s/<situation>.html, each with a preview card, then on to the page
import json, re, os, sys, unicodedata, html
repo = sys.argv[1]
s = open('/home/claude/metal-multiverse.html', encoding='utf-8').read()
i = s.index('const ALBUMS'); j = s.index('];', i)
rows = json.loads(s[s.index('[', i):j+1])
covers = json.load(open(os.path.join(repo, 'covers.json'), encoding='utf-8'))
def b36(n):
    d = '0123456789abcdefghijklmnopqrstuvwxyz'; o = ''
    while True:
        n, r = divmod(n, 36); o = d[r] + o
        if n == 0: return o
def bslug(n):
    t = ''.join(c for c in unicodedata.normalize('NFKD', n) if not unicodedata.combining(c)).lower()
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t or ('jp' + ''.join(b36(ord(c)) for c in n)[:16])
SITE = 'https://heavymetal-mv.github.io/'
def page(title, desc, img, target, url):
    e = html.escape
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Heavy Metal Multiverse">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}"><meta property="og:image" content="{e(img)}">
<meta name="twitter:card" content="summary"><meta name="robots" content="noindex,follow">
<link rel="canonical" href="{e(SITE + target)}"><meta http-equiv="refresh" content="0;url=../{e(target)}">
<style>body{{background:#111;color:#ddd;font-family:sans-serif;padding:24px}}a{{color:#ff8a3d}}</style></head>
<body><p><a href="../{e(target)}">{e(title)}</a></p><script>location.replace("../{target}")</script></body></html>
'''
os.makedirs(os.path.join(repo, 'a'), exist_ok=True); os.makedirs(os.path.join(repo, 's'), exist_ok=True)
seen = set(); n = 0
for r in rows:
    art, ttl, yr = r[0], r[1], r[2]
    b = bslug(art + '-' + ttl); slug = 'a-' + b + (('-' + str(yr)) if b.startswith('jp') else '')
    if slug in seen: print('DUP slug', slug); continue
    seen.add(slug)
    cv = covers.get(art + '|' + ttl)
    img = cv['img'] if cv else SITE + 'icon-512.png'
    title = f'『{ttl}』{art}（{yr}）｜ヘヴィメタルディスクガイド'
    open(os.path.join(repo, 'a', slug + '.html'), 'w', encoding='utf-8').write(page(title, r[6], img, '?a=' + slug, SITE + 'a/' + slug + '.html')); n += 1
k = s.index('const SCENES'); blk = s[k:s.index('function openScene', k)]
sc = re.findall(r'\{ id: "([a-z-]+)", j: "([^"]+)", e: "[^"]+", ej: "([^"]+)"', blk)
for sid, j_, ej in sc:
    open(os.path.join(repo, 's', sid + '.html'), 'w', encoding='utf-8').write(page(f'{j_}｜ヘヴィメタルディスクガイド', ej, SITE + 'icon-512.png', '?s=' + sid, SITE + 's/' + sid + '.html'))
# features and columns: r/<id>.html
os.makedirs(os.path.join(repo, 'r'), exist_ok=True)
k = s.index('const READS'); blk = s[k:s.index('];', k)]
rd = re.findall(r'\{ id: "([a-z0-9]+)", k: \["([^"]+)"[^\]]*\], t: \["([^"]+)"[^\]]*\], d: \["([^"]+)"', blk)
RIMG = {'col4': (covers.get('Manowar|Kings of Metal') or {}).get('img')}
for rid, kind, t_, d_ in rd:
    open(os.path.join(repo, 'r', rid + '.html'), 'w', encoding='utf-8').write(page(f'{t_}｜ヘヴィメタルディスクガイド', d_, RIMG.get(rid) or SITE + 'icon-512.png', '?r=' + rid, SITE + 'r/' + rid + '.html'))
print('albums', n, 'scenes', len(sc), 'reads', len(rd))
