# Editorial toolkit / 編集ツール一式

このフォルダは、サイト「ヘヴィメタルディスクガイド」の作り方・決まりごと・調査データの保管場所です。
作業環境は一時的なものなので、**GitHub上のこのフォルダ（main ブランチ）を正本**にします。zipで渡したものは、その時点のスナップショットです。公開手順のたびに `src/` へマスターをコピーするので、最新は常にここにあります。非公開の資料（評論家レンズのプロフィールなど）はこのリポジトリには置きません。（評論家レンズのプロフィールは非公開の編集ハンドブックにあります）

## 中身
- `src/metal-multiverse.html` … サイトの元ファイル（マスター）。index.html はここから組み立てる。
- `scripts/` … 組み立てと反映のスクリプト
  - `mkindex.sh OUT` … マスターから index.html と albums.json（解説を8分割）、bands.json を作る
  - `mkpages.py REPO` … sitemap など、`mkshare.py REPO` … 共有用ページ a/〜, s/〜, r/〜
  - `apply_full.py final.json` … 書き直した解説（s/bg/hl/more/pos/rec/src）をマスターに反映（unchecked は飛ばす）
  - `apply_genre.py` … ジャンル変更、`serve_run.sh test.js` … ローカルで Playwright 確認
- `rules/` … 文体ルール（STYLE）、初心者読者の観点（READER）、専門用語の扱い（TERMS）、相互チェック（CROSS）、ジャンル方針（GENRE）
- `briefs/` … 書く担当・確かめる担当への指示書の雛形
- `research/` … 調査データ（バンド間のつながり links.json、MANOWAR 調査、書き直し待ちの一覧 queue.json）

## 公開の手順
```
S=<作業フォルダ>; cd heavymetal-mv.github.io && git pull --rebase origin main
python3 $S/mkpages.py . && $S/mkindex.sh index.html
sed -e 's#<head>#<head><script>window.UI_V2=false</script><meta name="robots" content="noindex">#' index.html > classic.html
git -c user.name="Heavy Metal Multiverse" -c user.email="heavymetal-mv@users.noreply.github.com" add -A && git commit && git push
```
（slug が変わるときは mkshare.py も実行。作業後は src/ のマスターもこのフォルダにコピーして残す）

## 解説の書き直しの流れ
1. 書く担当：briefs の BRIEF に沿って、取得したページだけを根拠に s/bg/hl/more/pos/rec を書く
2. 確かめる担当（書いた人とは別）：CHECK に沿って出典を開き直し、事実と文体を直す
3. apply_full.py で反映 → 公開手順
WebFetch には5時間の利用上限がある。上限に当たったら、確認済みだけ保存し残りは unchecked にする。
