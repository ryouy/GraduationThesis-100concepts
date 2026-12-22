# v0.100 Run: v0100-clean-20261222-002

**本実験・準備：v0100-clean-20261222-002**　｜　**完了工程：1 / 20**　｜　**正式採択X：未確定 / 100（目標）**

最終保存：2026-12-22T14:10:20.854793+00:00　｜　[manifest](../../../main_experiment/runs/v0100-clean-20261222-002/manifest.json)

![フェーズ別の完了工程数](./phase_progress.svg)

| フェーズ | 完了工程 | 状態 |
|---|---:|---|
| 1. 候補・説明文の準備 | 1 / 2 | 進行中 |
| 2. Probe学習・概念採択・Cue準備 | 0 / 5 | 未開始 |
| 3. 本実験 | 0 / 3 | 未開始 |
| 4. 評価・統計・可視化 | 0 / 10 | 未開始 |

<details>
<summary>Phase 1：候補・説明文の準備（1 / 2）</summary>

| 工程 | 環境 | 保存済み / 対象数 | 状態 |
|---|---|---:|---|
| 01 X/Y候補・距離・順位 | CPU/API | 200 / 200 X候補 | 完了 |
| 02 Probe説明文生成・監査 | CPU/API | 0 / 4,000 説明文（計画値） | 未開始 |

- **X/Y候補・距離・順位**：内訳 {"formal&#95;adopted": 0, "per&#95;category": {"スポーツ用品": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "乗り物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "天体": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "家具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "工具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "建築物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "文房具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "昆虫": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "果物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "植物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "楽器": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "海洋動物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "職業": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "自然地形": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "衣類": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "調理器具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "野菜": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "電子機器": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "食器": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "鳥類": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}}, "x&#95;generated": 200, "x&#95;ranked": 200, "y&#95;eligible": 3123, "y&#95;ranked": 4000} ／ 再開位置 all ranked ／ エラー &#91;&#93; ／ メモ 候補順位のみ。Probe/Cue探索・正式採択は未実施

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
| GitHub API残り枠（保存前の記録） | 382 / 500 |
| API使用トークン | 2080805 |
| API費用 USD | 0.7285400999999994 |
| GPU時間（秒） | — |
| 保存容量（bytes） | 35755577 |

GitHub API上限：500回/60分（通常450回、保存予備50回）。未記録値は実績に含めません。

</details>

<details>
<summary>OpenAI API・Batch処理状況（536ジョブ）</summary>

| API方式 | 入力token | 出力token | 費用推定 USD | 予約・未確定 USD |
|---|---:|---:|---:|---:|
| standard | 779,656 | 1,301,149 | 0.728540 | 0.000000 |
| batch | 0 | 0 | 0.000000 | 0.000000 |
| background | 未確定 | 未確定 | 0.000000 | 0.000000 |

**Batch / Background：実行・送信確認中 0 ／ 待機 0 ／ 回収待ち 0 ／ 回収済み 0**


run予算：5.0 USD。費用はトークン単価からの推定（未確定分を別表示）。

| 工程 / job | API方式 | 状態 | 要求数 | 成功 / 失敗 / 不明 | Provider ID |
|---|---|---|---:|---|---|
| 01&#95;concept&#95;candidates / std-b544b99cce22b9b26e8194f6 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-83bf7ddc401bf19890bfd176 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-70a53b2cefa689df8e4489a7 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-b72c1c4b4402e94a46e0b794 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-d1b3a1c190c7b48ea023318c | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-b885063efc20fa51520496c2 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-9bb2075467b209e5bafcfe9a | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-61fc7681183e525a701db314 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-c70520f9820390a60d2192fe | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-2da78c6e7e42d88eb6bcdd5e | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-476d55326d3cfd56d63762e0 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-a7dc10e86de042bcf9d226f5 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-8cf81d0fef9c20d382b48a32 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-466e6cf337ac186792d52f47 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-51c4c349b7c8f74800bfc735 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-8da1cfa816bcd27782ad11af | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-58798e6d0bf844e5d48c6874 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-d4bd1dc0ac5597b164f1be80 | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-4f34f2f2ef48936c1968d54d | standard | collected | 1 | 1 / 0 / 0 | — |
| 01&#95;concept&#95;candidates / std-a099c2d761c3df746fc6fbf2 | standard | collected | 1 | 1 / 0 / 0 | — |

直近20ジョブのみ表示。成功はAPI結果の保存を意味し、文章品質合格や実験工程の完了とは別。全件はmanifest参照。

</details>
