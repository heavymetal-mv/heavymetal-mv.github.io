"""Find an official music video per band (from the songs listed in BAND_DB).
Searches YouTube, then checks each candidate with YouTube's oEmbed: the channel
must be the band's own (or its VEVO / label channel) and the title must name the song.
Writes mv.json: {band: {id, song, title, author}} for review."""
import json, re, time, unicodedata, urllib.parse, urllib.request, os
src = open("index.html", encoding="utf-8").read()
i = src.index("const BAND_DB = ") + 16; j = src.index("];", i) + 1
bands = json.loads(src[i:j])
out = json.load(open("mv.json", encoding="utf-8")) if os.path.exists("mv.json") else {}
# channels checked by hand and found not to be official
BLOCK = json.load(open("tools/mv_block.json", encoding="utf-8")) if os.path.exists("tools/mv_block.json") else {}
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36", "Accept-Language": "en-US,en;q=0.8"}
LABELS = re.compile(r"vevo|nuclear ?blast|century ?media|napalm ?records|roadrunner|metal ?blade|spinefarm|sumerian|epitaph|rise ?records|universal ?music|sony ?music|warner|bmg|toy'?s factory|amuse|avex|pony ?canyon|victor|king ?records|relapse|season ?of ?mist|peaceville|earache|svart|prosthetic|solid ?state|fearless", re.I)
def norm(s): return re.sub(r"[^0-9a-z\u3040-\u30ff\u4e00-\u9fff]+", "", unicodedata.normalize("NFKC", s).lower())
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: return r.read().decode("utf-8", "replace")
for b in bands:
    n = b["n"]
    if n in out: continue
    found = None
    for song in b.get("songs", [])[:3]:
        try: html = get("https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": f"{n} {song} official video"}))
        except Exception as e: print("search error", n, e); time.sleep(10); continue
        ids = list(dict.fromkeys(re.findall(r'"videoId":"([\w-]{11})"', html)))[:6]
        for vid in ids:
            try: o = json.loads(get("https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}")))
            except Exception: continue
            au, ti = o.get("author_name", ""), o.get("title", "")
            if norm(song) not in norm(ti): continue
            if au in BLOCK.get(n, []): continue
            a2 = norm(au)
            own = a2 in (norm(n), norm(n) + "official", norm(n) + "vevo", norm(n) + "topic", norm(n) + "band", "the" + norm(n), norm(n) + "officialchannel")
            if not (own or (LABELS.search(au) and norm(n) in norm(ti))): continue
            if re.search(r"\b(cover|lyrics?|karaoke|reaction|tutorial|lesson|guitar|drum|bass|remix|fan ?made)\b", ti, re.I) and not re.search(r"official", ti, re.I): continue
            found = {"id": vid, "song": song, "title": ti, "author": au}; break
        time.sleep(2)
        if found: break
    print(("ok   " if found else "miss ") + n, found and (found["author"] + " | " + found["title"]))
    if found: out[n] = found
json.dump(out, open("mv.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
print(len(out), "of", len(bands))
