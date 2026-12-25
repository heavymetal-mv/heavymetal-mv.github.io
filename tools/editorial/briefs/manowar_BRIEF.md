# MANOWAR feature column — research + writing (internal)

Goal: a long Japanese feature essay for the site's 読みもの section, written by an editorial team whose favourite band in the world is MANOWAR. Maximum love and respect; the aim is that readers who don't know them fall for them. Blood-boiling, passionate — but every fact sourced. No mockery, no "so bad it's good" framing, no ironic distance. Celebrate what the band stands for (loyalty to fans, "true metal", volume, epic storytelling, craftsmanship).

## Research (do this first, save notes to facts.json as you go: [[claim_ja, url], ...])
WebSearch first, then WebFetch only URLs that appeared in results. Good sources: Wikipedia (en/ja), Louder/Metal Hammer/Classic Rock, Kerrang!, Loudwire, Decibel, Blabbermouth, Guinness World Records, AllMusic, Rolling Stone, interviews (Joey DeMaio, Eric Adams, Ross the Boss, Scott Columbus, Karl Logan), Japanese sources (BARKS, natalie, Real Sound, rockinon, BURRN!-related) for Japan history (Japan tours, Japan-only releases if any).
Cover at least:
- Origins: DeMaio and Ross the Boss meeting (Black Sabbath Heaven and Hell tour, DeMaio as bass tech), Ross's Dictators background; Eric Adams; drummers (Carl Canedy, Donnie Hamzik, Scott Columbus).
- The ethos: "Death to False Metal", "Other bands play, Manowar kill", the fans as "Immortals"/brotherhood, contract signed in blood (Battle Hymns era / Music for Nations deal — verify exact story), loyalty songs ("Brothers of Metal", "Warriors of the World United", "The Gods Made Heavy Metal").
- Albums & songs that matter, with specific listening moments: Battle Hymns (Orson Welles narration on "Dark Avenger"), Into Glory Ride, Hail to England (recorded in 6 days? verify), Sign of the Hammer, Fighting the World, Kings of Metal ("Hail and Kill", "The Crown and the Ring" with choir, "Sting of the Bumblebee" bass), The Triumph of Steel ("Achilles, Agony and Ecstasy" 28 min), Louder Than Hell, Warriors of the World (Nessun dorma cover), Gods of War. Joey DeMaio's piccolo bass/bass solos.
- Records: Guinness loudest performance (1984 and 2008 claims — verify carefully what Guinness actually recorded), longest heavy metal concert (Bulgaria 2008, ~5h1m — verify), volume as philosophy.
- Influence: epic/power metal, bands citing them (HammerFall, Sabaton, Blind Guardian etc. — only sourced), Magic Circle Festival, Earthshaker Fest, popularity in Germany/Bulgaria/Greece etc.
- Japan connection if any (tours, fans) — sourced only.
- Recent era (2020s tours, "The Final Battle", 40th anniversary etc.) — check current status as of 2026.
Do not dwell on controversies; mention nothing negative unless needed for accuracy (no gossip). Do not reproduce lyrics beyond a few words of a title/slogan.

## Writing (after research)
Write essay.json = {"ja": [paragraphs...], "en": [shorter English paragraphs...], "src": [urls...], "albums": [[artist,title]...]}
- Format: each array item is a paragraph; headings start with "## ". Inline play links: [[MANOWAR|Song Title]] (opens the song on the reader's music service). Use 8–14 such links to songs mentioned.
- Japanese: plain, vivid, passionate. Read /tmp/claude-0/-home-claude/eaa34c0b-74e7-523d-8ecc-ea3ad3b4867b/scratchpad/review2/STYLE.md for style (no AI-like stock phrases, concrete over abstract, one idea per sentence). Passion comes from concrete details (sounds, numbers, scenes, quotes) not adjectives. Metal terms OK with a plain explanation once.
- Length: ja about 5,000–7,000 characters, 7–10 sections: e.g. 入口（なぜ今MANOWARか）/ 誕生 / 信条 / 音（声・ベース・音量）/ まず聴く10曲の道のり / 記録 / ファンとの絆 / 受け継いだ者たち / 締め（ライブへ）. Final paragraph should make the reader want to press play.
- Quotes: attribute; translate briefly; keep short.
- Every factual claim must be in facts.json with a URL. Drop what you can't verify.
- en: 8–12 paragraphs summary version.
Reply in Japanese with a short list of sections and any doubts.
