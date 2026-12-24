"""Japanese names for every artist, so searches like 「メタリカ」 find Metallica.
Looks the artist up in the US store (English name -> artist id), then asks the
Japanese store for the same id; Apple's Japanese catalogue lists most artists
in katakana. Writes aliases.json: {"Metallica": "メタリカ", ...}."""
import json, os, re, time, unicodedata, urllib.parse, urllib.request
src = open("index.html", encoding="utf-8").read()
i = src.index("const ALBUMS"); j = src.index("];", i)
names = set(re.findall(r'\["((?:[^"\\]|\\.)+)","(?:[^"\\]|\\.)+",\d{4}', src[i:j]))
i = src.index("const BAND_DB = ") + 16; j = src.index("];", i) + 1
names |= {b["n"] for b in json.loads(src[i:j])}
out = json.load(open("aliases.json", encoding="utf-8")) if os.path.exists("aliases.json") else {}
def norm(s): return re.sub(r"[^0-9a-z]+", "", unicodedata.normalize("NFKC", s).lower())
def get(url):
    for wait in (0, 30, 90):
        if wait: time.sleep(wait)
        try:
            with urllib.request.urlopen(url, timeout=30) as r: return json.load(r).get("results", [])
        except Exception as e: print("  error", e)
    return None
for n in sorted(names):
    n = n.replace('\\"', '"')
    if out.get(n) or re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", n): continue
    res = get("https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": n, "entity": "musicArtist", "limit": 10, "country": "us"})); time.sleep(4)
    if res is None: continue
    ids = [x["artistId"] for x in res if norm(x.get("artistName", "")) == norm(n)][:1]
    if not ids: out[n] = ""; print("none", n); continue
    # the Japanese store shows its own spelling in search results; match on the same artist id
    name = ""
    for ent in ("musicArtist", "album"):
        jp = get("https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": n, "entity": ent, "limit": 50, "country": "jp", "lang": "ja_jp"})); time.sleep(4)
        hit = [x for x in (jp or []) if x.get("artistId") == ids[0]]
        if hit: name = hit[0].get("artistName", ""); break
    out[n] = name if name and name != n else ""
    print("ok  ", n, "->", out[n])
json.dump(out, open("aliases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
print(sum(1 for v in out.values() if v), "aliases of", len(out))
