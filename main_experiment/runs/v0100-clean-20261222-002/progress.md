# v0.100 Run: v0100-clean-20261222-002

**本実験・準備：v0100-clean-20261222-002**　｜　**完了工程：1 / 20**　｜　**正式採択X：未確定 / 100（目標）**

最終保存：2026-12-22T14:55:50.053732+00:00　｜　[manifest](../../../main_experiment/runs/v0100-clean-20261222-002/manifest.json)

![フェーズ別の完了工程数](./phase_progress.svg)

| フェーズ | 完了工程 | 状態 |
|---|---:|---|
| 1. 候補・説明文の準備 | 1 / 2 | 実行中 |
| 2. Probe学習・概念採択・Cue準備 | 0 / 5 | 未開始 |
| 3. 本実験 | 0 / 3 | 未開始 |
| 4. 評価・統計・可視化 | 0 / 10 | 未開始 |

<details>
<summary>Phase 1：候補・説明文の準備（1 / 2）</summary>

| 工程 | 環境 | 保存済み / 対象数 | 状態 |
|---|---|---:|---|
| 01 X/Y候補・距離・順位 | CPU/API | 224 / 200 X候補 | 完了 |
| 02 Probe説明文生成・監査 | CPU/API | 0 / 未確定 説明文 | 実行中 |

- **X/Y候補・距離・順位**：内訳 {"formal&#95;adopted": 0, "per&#95;category": {"スポーツ用品": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "乗り物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "天体": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "家具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "工具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "建築物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "文房具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "昆虫": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "果物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "植物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "楽器": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "海洋動物": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "職業": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "自然地形": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "衣類": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "調理器具": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "野菜": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "電子機器": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "食器": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}, "鳥類": {"x&#95;generated": 10, "x&#95;ranked": 10, "y&#95;ranked": 200}}, "x&#95;generated": 200, "x&#95;ranked": 200, "y&#95;eligible": 3123, "y&#95;ranked": 4000} ／ 再開位置 all ranked ／ エラー &#91;&#93; ／ メモ 候補順位のみ。Probe/Cue探索・正式採択は未実施
- **Probe説明文生成・監査**：内訳 {"approved": 0, "audited": 296, "generated": 400, "human&#95;wait": 22, "mode": "explore", "pair&#95;counts": {"explore:c01-01-17": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 4, "status": "audit&#95;wait"}, "explore:c01-02-19": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 9, "regenerated": 0, "rejected": 9, "status": "audit&#95;wait"}, "explore:c01-03-13": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c01-05-11": {"approved": 0, "audited": 8, "category": "乗り物", "generated": 96, "human&#95;wait": 0, "regenerated": 0, "rejected": 1, "status": "running"}, "explore:c01-06-16": {"approved": 0, "audited": 0, "category": "乗り物", "generated": 16, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c01-07-18": {"approved": 0, "audited": 0, "category": "乗り物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c01-09-15": {"approved": 0, "audited": 0, "category": "乗り物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c01-12-17": {"approved": 0, "audited": 0, "category": "乗り物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-02-08": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-04-16": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-06-17": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-07-18": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-08-20": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-09-19": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-10-19": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c02-11-20": {"approved": 0, "audited": 0, "category": "海洋動物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-01-19": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-02-14": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-03-14": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-04-19": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-05-20": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-06-11": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-08-16": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c03-09-17": {"approved": 0, "audited": 0, "category": "楽器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-02-17": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-03-20": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-04-13": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-05-15": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-06-09": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-07-17": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-08-15": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c04-09-20": {"approved": 0, "audited": 0, "category": "家具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-01-18": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-02-19": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-05-06": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-06-20": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-07-14": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-08-14": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-09-18": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c05-10-14": {"approved": 0, "audited": 0, "category": "植物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}}, "per&#95;category": {"乗り物": {"approved": 0, "audited": 296, "generated": 400, "human&#95;wait": 22, "regenerated": 0, "rejected": 15}, "家具": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "植物": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "楽器": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "海洋動物": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}}, "regenerated": 0, "rejected": 15} ／ 再開位置 human review / next tick / Phase 2 decision ／ エラー &#91;&#93; ／ メモ 全保存済みペアの説明文進捗。正式採択ではない。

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
| GitHub API残り枠（保存前の記録） | 478 / 500 |
| API使用トークン | 2704976 |
| API費用 USD | 0.9459788000000006 |
| GPU時間（秒） | — |
| 保存容量（bytes） | 46793597 |

GitHub API上限：500回/60分（通常450回、保存予備50回）。未記録値は実績に含めません。

</details>

<details>
<summary>OpenAI API・Batch処理状況（862ジョブ）</summary>

| API方式 | 入力token | 出力token | 費用推定 USD | 予約・未確定 USD |
|---|---:|---:|---:|---:|
| standard | 1,016,273 | 1,688,703 | 0.945979 | 0.000000 |
| batch | 0 | 0 | 0.000000 | 0.000000 |
| background | 未確定 | 未確定 | 0.000000 | 0.000000 |

**Batch / Background：実行・送信確認中 0 ／ 待機 0 ／ 回収待ち 0 ／ 回収済み 0**


run予算：5.0 USD。費用はトークン単価からの推定（未確定分を別表示）。

| 工程 / job | API方式 | 状態 | 要求数 | 成功 / 失敗 / 不明 | Provider ID |
|---|---|---|---:|---|---|
| 02&#95;probe&#95;text&#95;generation / std-3c0c444a7552ab3c5aa98219 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-46c273e3c7bd806e1ae96add | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-6bb49cfddd9b5bad059d8814 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-33bbe9c547aa05c61b6bb3f4 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-c33dbea9238f758a5a444e03 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-dcb29ad946e5fe947f0e7936 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-09643eb55c2199dc55cc441a | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-362ca3b4a0b544e74623ec94 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-62c8d65502b7147713ab0111 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-36b3a731678223b22f840b2e | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-ea93382722c6f2620a8a4f6c | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-ff97a256f29aae07516da324 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-4b40cb1738345b7ec3cda729 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-25db0e7ac5da9d76be7a5069 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-5c93d7ed7140d954eaf605cc | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-4324379ad273f8052774b772 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-b956146419278c1996787da1 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-7cfe315215e5d9f2126ad3b1 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-4b8c89f95ec7c6aa5e0ca1ca | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-5239aefa27d3e57fb5700263 | standard | collected | 1 | 1 / 0 / 0 | — |

直近20ジョブのみ表示。成功はAPI結果の保存を意味し、文章品質合格や実験工程の完了とは別。全件はmanifest参照。

</details>
