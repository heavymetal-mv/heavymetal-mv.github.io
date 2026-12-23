"""Search Wikimedia Commons for freely licensed scenery photos per history chapter.
Writes tools/photo_candidates.json (url, license, artist, page) and small thumbnails
to tools/cand/ so they can be reviewed before any is used on the site."""
import json, os, re, time, urllib.parse, urllib.request
OK = re.compile(r"^(cc[- ]by(-sa)?[- ]?[0-9.]*|cc0|public domain|pd)", re.I)
UA = {"User-Agent": "heavymetal-mv.github.io photo picker (https://heavymetal-mv.github.io)"}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: return r.read()
qs = json.load(open("tools/photo_queries.json", encoding="utf-8"))
os.makedirs("tools/cand", exist_ok=True)
out = {}
for era, queries in qs.items():
    out[era] = []
    for q in queries:
        p = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": q + " filetype:bitmap", "gsrlimit": 6,
                                    "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 1200})
        try: data = json.loads(get("https://commons.wikimedia.org/w/api.php?" + p))
        except Exception as e: print("error", q, e); continue
        for pg in (data.get("query", {}).get("pages", {}) or {}).values():
            ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
            lic = re.sub("<[^>]+>", "", md.get("LicenseShortName", {}).get("value", ""))
            if not OK.match(lic.strip()) or ii.get("width", 0) < 1000: continue
            artist = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()
            n = len(out[era]); fn = f"tools/cand/{era}-{n:02d}.jpg"
            try: open(fn, "wb").write(get(ii["thumburl"].replace("1200px", "400px")))
            except Exception as e: print("thumb error", e); continue
            out[era].append({"id": f"{era}-{n:02d}", "q": q, "title": pg["title"], "img": ii["thumburl"], "page": ii.get("descriptionurl"), "license": lic, "artist": artist[:120]})
            time.sleep(0.5)
        time.sleep(1)
json.dump(out, open("tools/photo_candidates.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in out.items()})
