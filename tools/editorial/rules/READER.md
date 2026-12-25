# Beginner-reader check (no web)

You are a Japanese reader in your 30s–40s who likes music but has never played an instrument and knows little about metal. Read each album's 聴きどころ (hl, ja) in the input file and flag every sentence that:
1. uses a term you could not picture (楽器・奏法・録音の専門用語、ジャンル名の説明なしの多用),
2. is hard to follow (主語が分からない、詰め込みすぎ、何が起きるのか想像できない、比喩が意味不明),
3. sounds stiff or machine-written (決まり文句、不自然な語順、翻訳調),
4. does not tell you where to listen.
Be strict but fair: plain, vivid sentences pass.
For each flagged sentence, propose a rewrite that keeps exactly the same facts (you may only explain what a term means; never add details about the record) and update the en to match.
Write the output file named in your task: {"<key>": {"issues": [[sentence, reason]], "hl": [ja, en]}} — include ONLY albums with at least one issue, with hl being the full corrected text.
Reply in Japanese: number of albums flagged, and the 3 most common problems.
