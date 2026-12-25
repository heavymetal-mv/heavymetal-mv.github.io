"""Collect official album artwork from the iTunes Search API into covers.json.
Each entry keeps the artwork URL and the Apple Music page it must link to.
Runs on GitHub Actions; only albums not yet in covers.json are looked up."""
import json, re, time, unicodedata, urllib.parse, urllib.request, os
START = time.time(); BUDGET = 45 * 60  # stop in time to save what was found before the job limit

HTML = "index.html"; OUT = "covers.json"
src = open(HTML, encoding="utf-8").read()
i = src.index("const ALBUMS"); j = src.index("];", i)
albums = re.findall(r'\["((?:[^"\\]|\\.)+)","((?:[^"\\]|\\.)+)",(\d{4})', src[i:j])
# albums shown only in columns (e.g. a band's full discography), not in the guide itself
if os.path.exists("tools/extra_albums.json"):
    albums += [(a, t, str(y)) for a, t, y in json.load(open("tools/extra_albums.json", encoding="utf-8"))]
covers = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
miss = json.load(open("tools/misses.json", encoding="utf-8")) if os.path.exists("tools/misses.json") else {}

def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = re.sub(r"\(.*?\)|\[.*?\]", "", s)
    s = re.sub(r"\bpt\.?\s", "part ", s); s = re.sub(r"\bpart (1|one)\b", "part i", s); s = re.sub(r"\bpart (2|two)\b", "part ii", s)
    s = re.sub(r"\b(remaster(ed)?|deluxe|edition|expanded|anniversary|version|bonus|tracks?)\b", "", s)
    return re.sub(r"[^0-9a-z\u3040-\u30ff\u4e00-\u9fff]+", "", s)

RAW_BAD = re.compile(r" / |\blive\b|\bsingle\b|\bep\b|instrumental|karaoke|en vivo|tavastia|\bdemos?\b|remix|tribute|\bpart ii\b")
BAD = re.compile(r"live|single|ep$|instrumental|^i+[iv]|^iv|^v[0-9i]|envivo|karaoke|acoustic|demo|remix|tavastia|cover|tribute|best|greatest|collection")

def search(term, country):
    q = urllib.parse.urlencode({"term": term, "entity": "album", "limit": 25, "country": country})
    for wait in (0, 30, 90, 180):
        if wait: print("  backoff", wait); time.sleep(wait)
        try:
            with urllib.request.urlopen("https://itunes.apple.com/search?" + q, timeout=30) as r:
                return json.load(r).get("results", [])
        except Exception as e:
            print("  error", e)
    raise RuntimeError("search failed")

ART = {}
def catalogue(art):
    """All albums of the artist from the US store (English names), via artist search + lookup."""
    if art in ART: return ART[art]
    out = []
    try:
        q = urllib.parse.urlencode({"term": art, "entity": "musicArtist", "limit": 10, "country": "us"})
        with urllib.request.urlopen("https://itunes.apple.com/search?" + q, timeout=30) as r: res = json.load(r).get("results", [])
        ids = [x["artistId"] for x in res if norm(x.get("artistName", "")) == norm(art)][:2]
        time.sleep(4)
        for aid in ids:
            with urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={aid}&entity=album&limit=200&country=us", timeout=30) as r:
                out += [x for x in json.load(r).get("results", []) if x.get("wrapperType") == "collection"]
            time.sleep(4)
    except Exception as e:
        print("  catalogue error", art, e)
    ART[art] = out; return out

def pick(res, art, ttl, yr):
    na, nt = norm(art), norm(ttl)
    best = None
    for x in res:
        a, t = norm(x.get("artistName", "")), norm(x.get("collectionName", ""))
        raw = x.get("collectionName", "").lower()
        if RAW_BAD.search(raw) and not RAW_BAD.search(ttl.lower()): continue
        if not a or not t: continue
        if not (a == na or na in a or a in na): continue
        if t != nt and t in (na + "s" + nt, na + nt): t = nt
        if t != nt:
            if not t.startswith(nt): continue
            rest = t[len(nt):]
            if BAD.search(rest): continue
        score = (t == nt) * 4 + (a == na) * 2 + (str(x.get("releaseDate", ""))[:4] == yr) * 1
        if not best or score > best[0]: best = (score, x)
    return best and best[1]

# store names that differ from the guide's (US title, romanised name, original script)
ALT = {
    "Negură Bunget|Om": [("Negura Bunget", "Om")],
    "Hermética|Ácido argentino": [("Hermetica", "Acido Argentino")],
    "Batushka|Hospodi": [("Batushka", "Господи")],
    "Amorphis|Tales from the Thousand Lakes": [("Amorphis", "Tales from the Thousand Lakes / Black Winter Day")],
    "Architects|Lost Forever // Lost Together": [("Architects", "Lost Forever / Lost Together")],
    "Sólstafir|Svartir Sandar": [("Solstafir", "Svartir Sandar"), ("Sólstafir", "Svartir Sandar")],
    "Krisiun|Conquerors of Armageddon": [("Krisiun", "Conquerors of Armagedon")],
    "Mayhem|Deathcrush": [("Mayhem", "Deathcrush - EP")],
    "My Dying Bride|The Angel and the Dark River": [("My Dying Bride", "The Angel & The Dark River")],
    "Sepultura|Morbid Visions": [("Sepultura", "Morbid Visions / Bestial Devastation")],
    "X JAPAN|ART OF LIFE": [("X JAPAN & YOSHIKI", "Art Of Life - EP"), ("X Japan", "Art Of Life - EP")],
    "Grave|Into the Grave": [("Grave", "Into the Grave / Tremendous Pain - EP")],
    "Gorefest|False": [("Gorefest", "False / Erase")],
    "Periphery|Periphery II: This Time It's Personal": [("Periphery", "Periphery II")],
    "Hanabie.|Reborn Superstar!": [("Hanabie.", "Reborn Superstar!"), ("花冷え。", "Reborn Superstar!")],
    "Judas Priest|Killing Machine": [("Judas Priest", "Hell Bent for Leather")],
    "Extreme|Pornograffitti": [("Extreme", "Extreme II: Pornograffitti")],
    "Yngwie J. Malmsteen|Rising Force": [("Yngwie Malmsteen", "Yngwie J. Malmsteen's Rising Force"), ("Yngwie Malmsteen", "Rising Force")],
    "Sabbat (UK)|History of a Time to Come": [("Sabbat", "History of a Time to Come")],
    "Down|Down II: A Bustle in Your Hedgerow": [("Down", "Down II")],
    "マキシマム ザ ホルモン|ぶっ生き返す": [("Maximum the Hormone", "Buiikikaesu"), ("Maximum the Hormone", "Bu-ikikaesu")],
    "マキシマム ザ ホルモン|予襲復讐": [("Maximum the Hormone", "Yoshu Fukushu"), ("Maximum the Hormone", "Yoshū Fukushū")],
    "Aria|Hero of Asphalt": [("Ария", "Герой асфальта")],
    "Seikima-II|悪魔が来たりてヘヴィメタる": [("SEIKIMA-II", "聖飢魔II〜悪魔が来たりてヘヴィメタる"), ("聖飢魔Ⅱ", "聖飢魔II〜悪魔が来たりてヘヴィメタる")],
    "My Dying Bride|As the Flower Withers": [("My Dying Bride", "As the Flowers Withers")],
    "Rotting Christ|Thy Mighty Contract": [("Rotting Christ", "The Mighty Contract")],
    "Devin Townsend|Ocean Machine: Biomech": [("Devin Townsend", "Ocean Machine"), ("Ocean Machine", "Biomech")],
}
dbg = {}
n = 0
for art, ttl, yr in albums:
    if time.time() - START > BUDGET: print("time budget reached; the next run continues"); break
    art = art.replace('\\"', '"'); ttl = ttl.replace('\\"', '"'); k = f"{art}|{ttl}"
    if k in covers or miss.get(k, 0) >= 3: continue
    hit = None; failed = False
    cat = catalogue(art)
    if cat: hit = pick(cat, art, ttl, yr)
    for a2, t2 in ([] if hit else ALT.get(k, [])):
        c2 = catalogue(a2)
        hit = pick(c2, a2, t2, yr) if c2 else None
        if not hit:
            try: hit = pick(search(f"{a2} {t2}", "us"), a2, t2, yr) or pick(search(f"{a2} {t2}", "jp"), a2, t2, yr)
            except Exception: pass
            time.sleep(6)
        if hit: break
    for country in (() if hit else ("us", "jp")):
        try:
            res = search(f"{art} {ttl}", country)
            dbg.setdefault(k, []).extend([f'{country}: {x.get("artistName")} | {x.get("collectionName")}' for x in res[:6]])
            if not res and not cat: failed = True  # an empty answer with no catalogue usually means throttling
            hit = pick(res, art, ttl, yr)
        except Exception: failed = True
        time.sleep(6)
        if hit: break
    if failed and not hit:
        print("skip", k); continue
    if hit:
        url = hit["artworkUrl100"].replace("100x100bb", "600x600bb")
        covers[k] = {"img": url, "url": hit["collectionViewUrl"].split("?")[0]}
        print("ok  ", k)
    else:
        miss[k] = miss.get(k, 0) + 1; print("miss", k)
        if cat: dbg.setdefault(k, []).extend(["cat: " + x.get("collectionName", "") for x in cat if norm(ttl)[:5] in norm(x.get("collectionName", ""))][:8] or ["cat: (%d albums, none similar)" % len(cat)])
        else: dbg.setdefault(k, []).append("cat: artist not found in the US store")
    n += 1
    if n % 20 == 0:
        json.dump(covers, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
json.dump(covers, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
json.dump(miss, open("tools/misses.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
json.dump({k: v for k, v in dbg.items() if k not in covers}, open("tools/miss_debug.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(covers), "covers,", len(miss), "misses")
