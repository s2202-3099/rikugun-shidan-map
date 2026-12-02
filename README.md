# 日本陸軍 師団所在図 1931–1945

満洲事変（1931年9月）から終戦（1945年8月）までの日本陸軍の師団・軍司令部・独立混成旅団・旅団級部隊の所在を、月単位で地図と3D時空図に描くページです。

公開ページ：https://s2202-3099.github.io/rikugun-shidan-map/

## フォルダの中身

- `docs/` … 公開用の完成ページ（`index.html` を開けば動きます）と、表の書き出し `rikugun_shidan_1931-1945.xlsx`
- `data/` … 元データ
  - 所在：師団 `div*.txt`、軍司令部 `units_hq.txt`、独立混成旅団 `units_brig.txt`、騎兵・砲兵ほか `units_arm.txt`
  - 上級部隊：`oob.txt`（師団）、`armies.txt`（軍・方面軍の上下関係）
  - 作戦・戦闘 `events.txt`、地名と座標 `places.txt`、主要鉄道 `rail.txt`、海上輸送で大損害を受けた移動 `sealoss.txt`、連隊 `units_reg.txt`、作戦・戦いの上下関係 `ev_parent.txt`、地図の地名ラベルだけに使う地名 `places_label.txt`
  - 人事：`cmd.json`（師団長）、`staff.json`・`staff_add.txt`（司令官・参謀）、`ihq.json`（陸軍中央）
  - `data.json` は `build_data.py` が作る中間ファイル
- `scripts/` … ページと表を作るスクリプト
- `template/` … ページのテンプレート `template.html` と海岸線データ
- `front/` … 勢力圏・前線の区画 `front.json` と、それを作るスクリプト
- `tools/` … 元データを集めたときのスクリプト（Wikipediaの記事本文などを置いた `raw/` を前提にしていて、`raw/` はリポジトリに含めていないので、そのままでは動きません。どう集めたかの記録として残しています）

## 作り直し方

Python 3 で、リポジトリの最上位から：

```
python3 scripts/build_data.py   # data/*.txt → data/data.json
python3 scripts/assemble.py     # テンプレート＋データ → docs/
python3 scripts/make_xlsx.py    # docs/rikugun_shidan_1931-1945.xlsx（openpyxl が必要）
```

`docs/three.min.js` はリポジトリに入っています。three.js を入れ替えたいときや、海岸線・勢力圏を作り直すとき（`front/`）は、`template/` で `npm install` してください。

## データの書き方の要点

- 所在の推移は `YYYY-MM 地名;YYYY-MM 地名;…`。末尾の `✝YYYY-MM` は全滅、`⊘YYYY-MM` は廃止・改編。
- 地名は `places.txt` に座標を、`scripts/build_data.py` の `R` に地域を登録しないとビルドが止まります。
- 作戦・戦闘は `名称|開始|終了|地点|参加部隊のID（カンマ区切り）|説明|区分`。

## 出典と注意

主な出典は日本語版Wikipedia「大日本帝国陸軍師団一覧」と各師団・各軍の記事、アジア歴史資料センター所蔵の「主要部隊略歴表」「主要部隊長参謀一覧表 昭和20年3月」「単一部隊概見表 昭和19年8月以降」「支那事変動員部隊調査表」ほか。編制区分は黄力民「日本陸軍師団組建与編組分類」による。所在は主要な移動だけを拾った概略で、誤りを含む可能性があります。研究に使う場合は戦史叢書などの原典で確認してください。

`docs/three.min.js` は three.js（MIT License）です。
