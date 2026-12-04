# しげっち ロゴ10案（ChatGPT描き下ろし・赤瀬ミナ）
ボード: https://yukitchy.github.io/mina-shigecchi-logo-01/
- 生成: `tools/gen.sh <番号> [追加指示]` → gen/N.png（案の中身は tools/concepts.tsv、3列目が - ならアイコンのみ）
- 切り分け: `python3 tools/split.py 1 2 …` → out/
- ボード: `python3 tools/build.py`
- 実測: `node tools/check.js`
