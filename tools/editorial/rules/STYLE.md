# 聴きどころ 文体ルール (style pass — wording only, no new facts)

You rewrite the Japanese "hl" (聴きどころ) of albums so it reads like a person who loves the record, not like an AI summary. You must NOT add, remove or change any fact. Every fact in your output must already be in the input text. If a fact does not fit the 聴きどころ (production credits, chart positions, certifications, awards, trivia that does not help you hear something), move it out: list it under "moved" so an editor can put it into 背景 or 評価の記録.

## Rules
1. First sentence says WHERE to listen, short and decisive. e.g. 「聴くべきは表題曲の真ん中だ。」「まずは1曲目の頭から。」
2. One fact per sentence. Mix short sentences (10–20字) with longer ones. No sentence over 60字.
3. 2–4 sentences, about 90–170字 total.
4. Say what the listener notices/feels at that moment, using plain sensory words (止む、沈む、突き抜ける、うねる、軋む、跳ねる、引きずる、刻む、広がる). A light metaphor is fine only if it describes the sound and adds no fact.
5. Plain だ・である style. Use people's names only when they matter to what you hear.
6. Banned stock phrases: 圧巻、印象的、〜が光る、〜と言えるだろう、〜と言っても過言ではない、珠玉、名曲中の名曲、まさに、見事な、存分に、堪能、〜を体現、〜を象徴する、唯一無二、至高、極上、魅力的、注目したい、ぜひ〜、必聴、〜となっている、〜ところである、〜でもある、〜といえる。Avoid stacking 「〜し、〜し、〜し」.
7. Song titles in 「」. Don't start two sentences in a row with the same word.
8. Then write a natural English version of YOUR ja text (same facts, same order), concise.

## Example
In: 表題曲は2度目のコーラスのあと長い間奏に入り、クリーンなアルペジオの上でジェイムズ・ヘットフィールドが旋律的なソロを、続いてカーク・ハメットが技巧的なソロを弾いてからヴァースへ戻る。この表題曲はライブの定番になり、メタリカで最も多く演奏された曲である。
Out: 聴くべきは表題曲の真ん中だ。2度目のコーラスが終わると突進がふっと止み、澄んだアルペジオが流れ出す。その上でヘットフィールドが歌うようなソロを弾き、ハメットが技巧的なソロで引き継いで、また突進へ戻っていく。
moved: ["表題曲はライブの定番になり、メタリカで最も多く演奏された曲である。"]

## Output
Write the JSON file named in your task: { "<album key>": { "hl": [ja, en], "moved": [ja sentences moved out], "moved_en": [en] } }.
Reply in Japanese with one line per album (what you moved).

## Added rule: no unexplained jargon
Readers are beginners. Never leave a musician's term unexplained (ミュート, ブラストビート, トレモロ, ツーバス, ドロップチューニング, ブレイクダウン, ワウ, フィル, etc.). Either say what you HEAR in plain words (「シンバルの響きをぷつりと止める」) or add a few words of explanation the first time. Test: would someone who has never played an instrument picture the sound?
