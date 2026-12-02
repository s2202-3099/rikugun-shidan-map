# 日本陸軍 師団所在図 1931–1945

満洲事変（1931年9月）から終戦（1945年8月）までの日本陸軍の師団・軍司令部・独立混成旅団・旅団級部隊の所在を、月単位で地図と3D時空図に描くページです。

- `docs/` … 公開用の完成ページ（`index.html` を開けば動きます。GitHub Pages は `docs/` を指定）
- `data/` … 元データ（師団の所在 `div*.txt`、軍司令部 `units_hq.txt`、独立混成旅団 `units_brig.txt`、騎兵・砲兵ほか `units_arm.txt`、連隊 `units_reg.txt`、作戦・戦闘 `events.txt`、地名 `places.txt`、鉄道 `rail.txt`、海没した移動 `sealoss.txt`、人事 `staff*.json` `staff_add.txt` など）
- `scripts/` … `build_data.py`（data → data.json）、`assemble.py`（テンプレート＋データ → docs）、`make_xlsx.py`（表の書き出し）ほか
- `template/` … ページのテンプレート `template.html` と海岸線データ
- `front/` … 勢力圏・前線の区画を作るスクリプトとデータ

## 作り直し方

```
python3 scripts/build_data.py
python3 scripts/assemble.py
```

スクリプトは作業環境の絶対パス（`/home/claude/...`）を前提にしているので、手元で動かすときはパスを直してください。

## 出典と注意

主な出典は日本語版Wikipedia「大日本帝国陸軍師団一覧」と各師団・各軍の記事、アジア歴史資料センター所蔵の「主要部隊略歴表」「主要部隊長参謀一覧表 昭和20年3月」「単一部隊概見表 昭和19年8月以降」「支那事変動員部隊調査表」ほか。編制区分は黄力民「日本陸軍師団組建与編組分類」による。所在は主要な移動だけを拾った概略で、誤りを含む可能性があります。研究に使う場合は戦史叢書などの原典で確認してください。

`docs/three.min.js` は three.js（MIT License）です。
