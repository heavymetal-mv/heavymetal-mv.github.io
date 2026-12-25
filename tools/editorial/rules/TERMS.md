# Round 2: meaning check + bring useful terms back (no web)

Input file: {"<key>": {"before": [ja,en], "after": [ja,en]}}. "before" is the checked text; "after" is a beginner-friendly rewrite of it.
Goals, in order:
1. MEANING: the final text must contain exactly the facts of "before" — nothing added, nothing lost, nothing distorted. Explanations of what a term means are fine; anything else new is not (e.g. naming who plays something when "before" did not say so is NOT allowed unless it is in "before").
2. TERMS: the owner WANTS readers to learn some real metal terms. Keep (or restore) the musician's term next to a plain description of the sound, in natural Japanese, e.g. 「両足でバスドラムを連打するツーバス」「歪みのない澄んだクリーン・ギター」「テンポを落としてずしりと刻むブレイクダウン」. These glossary terms show a "?" note on the site automatically, so a short descriptor is enough: リフ, パワーコード, 三全音, ディストーション, ダウンチューニング, パームミュート, トレモロ・ピッキング, ツインギター, 速弾き, ハーモニック・マイナー, 多弦ギター, ポリリズム, 変拍子, ブラストビート, ツーバス, ブレイクダウン, グロウル, スクリーム, クリーン, ハイトーン, ヘッドバンギング, モッシュ, 様式美, アルペジオ, スタッカート, ワウ, タッピング, ギャロップ, フィードバック, ファズ, ヴァース, ブリッジ, グルーヴ.
   Common words need no explanation: リフ, ソロ, サビ, イントロ, インスト, ギター, ベース, ドラム, ライブ, genre names like スラッシュ／デス／ドゥーム (one short hint at most).
3. READABILITY: avoid clutter — at most two parentheses per album; prefer descriptor+term over brackets. Keep 2–4 sentences, だ・である, sentences ideally ≤60字. en must match ja.
Write the output file named in your task: {"<key>": {"hl": [ja,en], "note": "what you changed vs after"}} for ALL albums in the input.
Reply in Japanese briefly: how many you changed and any meaning problems you fixed.
