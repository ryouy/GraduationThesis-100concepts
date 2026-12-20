# v0.100 Run: v0100-colab-c20x5-001

**本実験・準備：v0100-colab-c20x5-001**　｜　**完了工程：0 / 20**　｜　**正式採択X：未確定 / 100（目標）**

最終保存：2026-12-20T07:06:17.627603+00:00　｜　[manifest](../../../main_experiment/runs/v0100-colab-c20x5-001/manifest.json)

![フェーズ別の完了工程数](./phase_progress.svg)

| フェーズ | 完了工程 | 状態 |
|---|---:|---|
| 1. 候補・説明文の準備 | 0 / 2 | 実行中 |
| 2. Probe学習・概念採択・Cue準備 | 0 / 5 | 未開始 |
| 3. 本実験 | 0 / 3 | 未開始 |
| 4. 評価・統計・可視化 | 0 / 10 | 未開始 |

<details>
<summary>Phase 1：候補・説明文の準備（0 / 2）</summary>

| 工程 | 環境 | 保存済み / 対象数 | 状態 |
|---|---|---:|---|
| 01 X/Y候補・距離・順位 | CPU/API | 17 / 200 X候補 | 実行中 |
| 02 Probe説明文生成・監査 | CPU/API | 0 / 4,000 説明文（計画値） | 未開始 |

- **X/Y候補・距離・順位**：内訳 {"formal&#95;adopted": 0, "per&#95;category": {"スポーツ用品": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "乗り物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "天体": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "家具": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "工具": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "建築物": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "文房具": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "昆虫": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "果物": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "植物": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "楽器": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "海洋動物": {"x&#95;generated": 10, "x&#95;ranked": 7, "y&#95;ranked": 140}, "職業": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "自然地形": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "衣類": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "調理器具": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "野菜": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "電子機器": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "食器": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}, "鳥類": {"x&#95;generated": 10, "x&#95;ranked": 0, "y&#95;ranked": 0}}, "x&#95;generated": 200, "x&#95;ranked": 17, "y&#95;eligible": 277, "y&#95;ranked": 340} ／ 再開位置 candidate generation/audit/ranking ／ エラー &#91;&#93; ／ メモ 候補順位のみ。Probe/Cue探索・正式採択は未実施

[工程予定・Colab](../../../main_experiment/notebooks/phase_01_preparation/README.md)

</details>

<details>
<summary>Phase 2：Probe学習・概念採択・Cue準備（0 / 5）</summary>

| 工程 | 環境 | 保存済み / 対象数 | 状態 |
|---|---|---:|---|
| 03 Probe用全層特徴量 | GPU | 0 / 未確定 入力 | 未開始 |
| 04 Probe学習・探索・独立確認 | CPU | 0 / 未確定 ペア | 未開始 |
| 05 正式概念選定 | CPU | 0 / 25 X（計画値） | 未開始 |
| 06 Cue候補・追加生成 | CPU/API | 0 / 3,500 候補文（計画値） | 未開始 |
| 07 距離・品質・joint選定 | CPU/API | 0 / 600 採択Cue（計画値） | 未開始 |


[工程予定・Colab](../../../main_experiment/notebooks/phase_02_training/README.md)

</details>

<details>
<summary>Phase 3：本実験（0 / 3）</summary>

| 工程 | 環境 | 保存済み / 対象数 | 状態 |
|---|---|---:|---|
| 08 生成直前の全層特徴量 | GPU | 0 / 1,250 入力（計画値） | 未開始 |
| 09 Probe・Logit Lens測定 | GPU/CPU | 0 / 1,250 入力（計画値） | 未開始 |
| 10 原回答生成 | GPU | 0 / 6,250 回答（計画値） | 未開始 |


[工程予定・Colab](../../../main_experiment/notebooks/phase_03_inference/README.md)

</details>

<details>
<summary>Phase 4：評価・統計・可視化（0 / 10）</summary>

| 工程 | 環境 | 保存済み / 対象数 | 状態 |
|---|---|---:|---|
| 11 最終出力評価 | CPU/API | 0 / 6,250 回答（計画値） | 未開始 |
| 12a 概念別相関・回帰 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12b 混合効果モデル | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12c 条件比較 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12d 層別分析 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12e カテゴリー比較 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12f 指標比較 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12g 出力との対応 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12h 感度分析 | CPU | 0 / 1 分析（計画値） | 未開始 |
| 12i 図表・レポート | CPU | 0 / 1 分析（計画値） | 未開始 |


[工程予定・Colab](../../../main_experiment/notebooks/phase_04_analysis/README.md)

</details>

<details>
<summary>カテゴリー別・実行資源</summary>

![カテゴリー別の正式採択数](./category_progress.svg)

| カテゴリー | 採択 / 目標 | 探索 / 初期候補 | 確認 | 監査 |
|---|---:|---:|---:|---:|
| 乗り物 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 海洋動物 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 楽器 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 家具 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 植物 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 鳥類 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 昆虫 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 果物 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 野菜 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 衣類 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 調理器具 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 文房具 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 建築物 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 工具 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| スポーツ用品 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 電子機器 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 自然地形 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 天体 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 職業 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |
| 食器 | 未確定 / 5 | 未確定 / 10 | 未確定 | 未確定 |

| 指標 | 記録値 |
|---|---:|
| 正式確認候補 | — |
| Probe通過 | — |
| Cue充足ペア | — |
| 人手監査済み | — |
| GitHub API残り枠（保存前の記録） | 486 / 500 |
| API使用トークン | 280959 |
| API費用 USD | 0.10370030000000001 |
| GPU時間（秒） | — |
| 保存容量（bytes） | 4703838 |

GitHub API上限：500回/60分（通常450回、保存予備50回）。未記録値は実績に含めません。

</details>

<details>
<summary>OpenAI API・Batch処理状況（87ジョブ）</summary>

| API方式 | 入力token | 出力token | 費用推定 USD | 予約・未確定 USD |
|---|---:|---:|---:|---:|
| standard | 91,948 | 189,011 | 0.103700 | 0.000000 |
| batch | 0 | 0 | 0.000000 | 0.000000 |
| background | 未確定 | 未確定 | 0.000000 | 0.000000 |

**Batch / Background：実行・送信確認中 0 ／ 待機 0 ／ 回収待ち 0 ／ 回収済み 0**


run予算：5.0 USD。費用はトークン単価からの推定（未確定分を別表示）。

| 工程 / job | API方式 | 状態 | 要求数 | 成功 / 失敗 / 不明 | Provider ID |
|---|---|---|---:|---|---|
| 01&#95;concept&#95;candidates / std-89ad6c5cd490dcd5373f3b35 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-c1dce44cf1142f22ec7f21e6 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-99d5e9dd158d8276ebfa46a5 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-9f74e1f37755fe6d631d76b6 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-86c574eb85e0605c7848a35f | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-2c0af91d87054497516f90b8 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-709919ecca95086e9992a0d0 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-19ccb15ef8dd42bf8ad9eec3 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-b5d9a3ecf5318a5acd7c80fa | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-0fe4df5aaea085cf411b15eb | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-ce0c5fdd234eef3855d2d267 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-da2ae065240cad587214f2fe | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-57cec57d4b731a0cae8dd5d2 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-f70ff6f31060d3cddd13e390 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-30b63bd2e9616eaa63a00f33 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-7ff1a79865321f12ee1240ce | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-5153d17c6e4f26efb78919ac | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-86c8eba1eceaa3b461068557 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-635173b167e2664f2dd56614 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-eea836b4bd22f7cfc382fd1d | standard | collected | 1 | 1 / 0 / 0 | — |

直近20ジョブのみ表示。成功はAPI結果の保存を意味し、文章品質合格や実験工程の完了とは別。全件はmanifest参照。

</details>
