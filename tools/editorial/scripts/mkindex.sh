#!/bin/bash
# build the site's index.html from the master page; album notes go to albums.json next to it (loaded on demand)
OUT="$1"; DIR=$(dirname "$OUT")
python3 - "$OUT" "$DIR" <<'PY'
import sys, json, re
out, d = sys.argv[1], sys.argv[2]
s = open('/home/claude/metal-multiverse.html', encoding='utf-8').read()
i = s.index('let ALB_D = '); j = s.index(';\n', i)
data = s[i+len('let ALB_D = '):j]
json.loads(data)
open(d + '/albums.json', 'w', encoding='utf-8').write(data)
import os
D = json.loads(data); os.makedirs(d + '/albums', exist_ok=True)
def chunk(k):
    h = 5381; b = k.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h = ((h * 33) ^ (b[i] | (b[i+1] << 8))) & 0xffffffff
    return h % 8
parts = [{} for _ in range(8)]
for k, v in D.items(): parts[chunk(k)][k] = v
for n, p_ in enumerate(parts): open(f'{d}/albums/{n}.json', 'w', encoding='utf-8').write(json.dumps(p_, ensure_ascii=False, separators=(',', ':')))
s = s[:i] + 'let ALB_D = null;' + s[j+1:]
# band histories and sources go to bands.json (loaded when a band's "More" opens)
bi = s.index('const BAND_DB = ') + len('const BAND_DB = '); bj = s.index('];', bi) + 1
BD = json.loads(s[bi:bj]); txt = {}
for b in BD:
    txt[b['n']] = [b.pop('h'), b.pop('src')]
open(d + '/bands.json', 'w', encoding='utf-8').write(json.dumps(txt, ensure_ascii=False, separators=(',', ':')))
s = s[:bi] + json.dumps(BD, ensure_ascii=False, separators=(',', ':')) + s[bj:]
head = '''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>ヘヴィメタルディスクガイド｜Heavy Metal Multiverse</title>
<meta name="description" content="知るほど、聴きたくなる。メタルのアルバム1,000枚超（うち名盤100）を、出典つきの解説と「どこから来て、どこへつながるか」の系譜つきで。読んだその場で聴けます。">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Heavy Metal Multiverse">
<meta property="og:title" content="ヘヴィメタルディスクガイド">
<meta property="og:description" content="知るほど、聴きたくなる。メタルのアルバム1,000枚超（うち名盤100）を、出典つきの解説と「どこから来て、どこへつながるか」の系譜つきで。読んだその場で聴けます。">
<meta property="og:url" content="https://heavymetal-mv.github.io/">
<link rel="canonical" href="https://heavymetal-mv.github.io/">
<meta property="og:image" content="https://heavymetal-mv.github.io/icon-512.png">
<meta name="twitter:card" content="summary">
<style>html,body{margin:0;padding:0}</style>
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="#1c1e21">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="HM Multiverse">
<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script>
</head>
<body>
'''
open(out, 'w', encoding='utf-8').write(head + s + '\n</body>\n</html>\n')
PY
