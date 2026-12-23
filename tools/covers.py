"""Collect official album artwork from the iTunes Search API into covers.json.
Each entry keeps the artwork URL and the Apple Music page it must link to.
Runs on GitHub Actions; only albums not yet in covers.json are looked up."""
import json, re, time, unicodedata, urllib.parse, urllib.request, os

HTML = "index.html"; OUT = "covers.json"
src = open(HTML, encoding="utf-8").read()
i = src.index("const ALBUMS"); j = src.index("];", i)
albums = re.findall(r'\["((?:[^"\\]|\\.)+)","((?:[^"\\]|\\.)+)",(\d{4})', src[i:j])
covers = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
miss = json.load(open("tools/misses.json", encoding="utf-8")) if os.path.exists("tools/misses.json") else {}

def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = re.sub(r"\(.*?\)|\[.*?\]", "", s)
    s = re.sub(r"\b(remaster(ed)?|deluxe|edition|expanded|anniversary|version|bonus|tracks?)\b", "", s)
    return re.sub(r"[^0-9a-z\u3040-\u30ff\u4e00-\u9fff]+", "", s)

def search(term, country):
    q = urllib.parse.urlencode({"term": term, "entity": "album", "limit": 25, "country": country})
    with urllib.request.urlopen("https://itunes.apple.com/search?" + q, timeout=30) as r:
        return json.load(r).get("results", [])

def pick(res, art, ttl, yr):
    na, nt = norm(art), norm(ttl)
    best = None
    for x in res:
        a, t = norm(x.get("artistName", "")), norm(x.get("collectionName", ""))
        if not a or not t: continue
        if not (a == na or na in a or a in na): continue
        if not (t == nt or t.startswith(nt) or nt.startswith(t)): continue
        score = (t == nt) * 4 + (a == na) * 2 + (str(x.get("releaseDate", ""))[:4] == yr) * 1
        if not best or score > best[0]: best = (score, x)
    return best and best[1]

n = 0
for art, ttl, yr in albums:
    art = art.replace('\\"', '"'); ttl = ttl.replace('\\"', '"'); k = f"{art}|{ttl}"
    if k in covers or miss.get(k, 0) >= 2: continue
    hit = None
    for country in ("jp", "us"):
        try: hit = pick(search(f"{art} {ttl}", country), art, ttl, yr)
        except Exception as e: print("error", k, e); time.sleep(20)
        time.sleep(3.2)
        if hit: break
    if hit:
        url = hit["artworkUrl100"].replace("100x100bb", "600x600bb")
        covers[k] = {"img": url, "url": hit["collectionViewUrl"].split("?")[0]}
        print("ok  ", k)
    else:
        miss[k] = miss.get(k, 0) + 1; print("miss", k)
    n += 1
    if n % 20 == 0:
        json.dump(covers, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
json.dump(covers, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
json.dump(miss, open("tools/misses.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
print(len(covers), "covers,", len(miss), "misses")
