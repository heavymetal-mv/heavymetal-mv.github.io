# album pages that search engines can read: a/<slug>.html with the notes as plain HTML, plus sitemap.xml and robots.txt
import json, re, os, sys, unicodedata, html, datetime
repo = sys.argv[1]
s = open('/home/claude/metal-multiverse.html', encoding='utf-8').read()
i = s.index('const ALBUMS'); j = s.index('];', i)
rows = json.loads(s[s.index('[', i):j+1])
D = json.load(open(os.path.join(repo, 'albums.json'), encoding='utf-8'))
covers = json.load(open(os.path.join(repo, 'covers.json'), encoding='utf-8'))
GN = dict(re.findall(r'\{id:"([a-z]+)",n:"([^"]+)"', s))
e = html.escape
SITE = 'https://heavymetal-mv.github.io/'
def b36(n):
    d = '0123456789abcdefghijklmnopqrstuvwxyz'; o = ''
    while True:
        n, r = divmod(n, 36); o = d[r] + o
        if n == 0: return o
def bslug(n):
    t = ''.join(c for c in unicodedata.normalize('NFKD', n) if not unicodedata.combining(c)).lower()
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t or ('jp' + ''.join(b36(ord(c)) for c in n)[:16])
def slug(r):
    b = bslug(r[0] + '-' + r[1]); return 'a-' + b + (('-' + str(r[2])) if b.startswith('jp') else '')
CSS = "body{margin:0;background:#111;color:#e6e0d6;font-family:system-ui,-apple-system,'Hiragino Sans','Noto Sans JP',sans-serif;line-height:1.8}main{max-width:720px;margin:0 auto;padding:20px 16px 60px}a{color:#ff9a52}.top{display:block;padding-bottom:10px;margin-bottom:6px;border-bottom:1px solid #2a2a2a;font-size:.74rem;letter-spacing:.12em;color:#ff6a13;font-weight:800;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.top small{color:#bdb6aa;letter-spacing:0;font-weight:700;margin-left:8px}h1{font-size:1.6rem;line-height:1.3;margin:10px 0 4px}.meta{color:#bdb6aa;margin:0 0 14px}.cv{float:right;width:120px;height:120px;margin:4px 0 10px 14px;border-radius:8px;background:#222;font-size:0;color:transparent}@media(max-width:420px){.cv{width:96px;height:96px}h1{font-size:1.35rem}}.go{display:block;text-align:center;background:#ff6a13;color:#111;font-weight:900;text-decoration:none;padding:14px;border-radius:10px;margin:18px 0}h2{font-size:1rem;color:#f0c08a;margin:20px 0 4px;clear:both}ul{padding-left:1.2em}.src{font-size:.8rem;color:#9a958c}.rel a{display:inline-block;margin:0 10px 6px 0}footer{margin-top:30px;font-size:.75rem;color:#8d887e}"
def page(r, rel):
    art, ttl, yr, cc, g = r[0], r[1], r[2], r[3], r[4]
    d = D.get(art + '|' + ttl, {}); sl = slug(r)
    J = lambda k: (d.get(k) or ['', ''])[0]
    title = f'『{ttl}』{art}（{yr}年）の解説｜ヘヴィメタルディスクガイド'
    desc = (J('s') or r[6])[:110]
    cv = covers.get(art + '|' + ttl)
    img = cv['img'] if cv else SITE + 'icon-512.png'
    gname = GN.get(g, g)
    h = [f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>{e(title)}</title><meta name="description" content="{e(desc)}">',
         f'<link rel="canonical" href="{SITE}a/{sl}.html"><meta name="theme-color" content="#111111">',
         f'<meta property="og:type" content="article"><meta property="og:site_name" content="Heavy Metal Multiverse"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}a/{sl}.html"><meta property="og:image" content="{e(img)}"><meta name="twitter:card" content="summary">',
         '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "MusicAlbum", "name": ttl, "byArtist": {"@type": "MusicGroup", "name": art}, "datePublished": str(yr), "genre": gname, "url": f"{SITE}a/{sl}.html"}, ensure_ascii=False).replace('<', '\\u003c') + '</script>',
         f'<style>{CSS}</style></head><body><main>',
         f'<a class="top" href="../">‹ HEAVY METAL MULTIVERSE<small>ヘヴィメタルディスクガイド</small></a>']
    if cv: h.append(f'<a href="{e(cv["url"])}" rel="noopener"><img class="cv" src="{e(cv["img"].replace("600x600bb","300x300bb"))}" alt="{e(ttl)} のジャケット（Apple Music）" width="140" height="140" loading="lazy"></a>')
    h.append(f'<h1>{e(ttl)}</h1><p class="meta">{e(art)} ・ {yr}年 ・ {e(gname)}</p>')
    h.append(f'<p>{e(J("s") or r[6])}</p>')
    h.append(f'<a class="go" href="../?a={sl}">▶ 聴く・系譜をたどる（サイトで開く）</a>')
    for k, lab in (('bg', '背景'), ('hl', '聴きどころ'), ('pos', '歴史的な位置づけ')):
        if J(k): h.append(f'<h2>{lab}</h2><p>{e(J(k))}</p>')
    recs = d.get('rec') or []
    if recs: h.append('<h2>評価・記録</h2><ul>' + ''.join(f'<li>{e(x[0])}</li>' for x in recs) + '</ul>')
    if rel: h.append(f'<h2>{e(gname)}のほかの名盤</h2><p class="rel">' + ''.join(f'<a href="{slug(x)}.html">『{e(x[1])}』{e(x[0])}（{x[2]}）</a>' for x in rel) + '</p>')
    srcs = d.get('src') or []
    if srcs: h.append('<p class="src">出典：' + '、'.join(f'<a href="{e(u)}" rel="noopener nofollow">{e(n)}</a>' for n, u in srcs) + '</p>')
    h.append('<footer>ヘヴィメタルディスクガイド ― 知るほど、聴きたくなる。<br><a href="../">トップへ</a></footer></main></body></html>\n')
    return sl, '\n'.join(h)
os.makedirs(os.path.join(repo, 'a'), exist_ok=True)
byg = {}
for r in rows: byg.setdefault(r[4], []).append(r)
urls = [SITE]
for r in rows:
    rel = [x for x in sorted(byg[r[4]], key=lambda x: (abs(x[2] - r[2]), x[2])) if x is not r][:6]
    sl, txt = page(r, rel)
    open(os.path.join(repo, 'a', sl + '.html'), 'w', encoding='utf-8').write(txt); urls.append(f'{SITE}a/{sl}.html')
pass  # situation pages only forward to the app, so they stay out of the sitemap
today = datetime.date.today().isoformat()
open(os.path.join(repo, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(repo, 'robots.txt'), 'w').write(f'User-agent: *\nDisallow: /classic.html\nSitemap: {SITE}sitemap.xml\n')
print('album pages', len(rows), 'sitemap urls', len(urls))
