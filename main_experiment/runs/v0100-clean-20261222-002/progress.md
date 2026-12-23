# v0.100 Run: v0100-clean-20261222-002

**本実験・準備：v0100-clean-20261222-002**　｜　**完了工程：1 / 20**　｜　**正式採択X：未確定 / 100（目標）**

最終保存：2026-12-23T15:12:29.739729+00:00　｜　[manifest](../../../main_experiment/runs/v0100-clean-20261222-002/manifest.json)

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
- **Probe説明文生成・監査**：内訳 {"approved": 0, "audited": 3736, "generated": 3736, "human&#95;wait": 265, "mode": "explore", "pair&#95;counts": {"explore:c01-01-17": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 4, "status": "audit&#95;wait"}, "explore:c01-02-19": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 9, "regenerated": 0, "rejected": 9, "status": "audit&#95;wait"}, "explore:c01-03-13": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c01-05-11": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 9, "regenerated": 0, "rejected": 3, "status": "audit&#95;wait"}, "explore:c01-06-16": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 10, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c01-07-18": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 13, "status": "audit&#95;wait"}, "explore:c01-09-15": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 10, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c01-12-17": {"approved": 0, "audited": 96, "category": "乗り物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 2, "status": "audit&#95;wait"}, "explore:c02-02-08": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 6, "status": "audit&#95;wait"}, "explore:c02-04-16": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 3, "status": "audit&#95;wait"}, "explore:c02-06-17": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c02-07-18": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 2, "status": "audit&#95;wait"}, "explore:c02-08-20": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 0, "regenerated": 0, "rejected": 2, "status": "running"}, "explore:c02-09-19": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 8, "status": "audit&#95;wait"}, "explore:c02-10-19": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 8, "regenerated": 0, "rejected": 4, "status": "audit&#95;wait"}, "explore:c02-11-20": {"approved": 0, "audited": 96, "category": "海洋動物", "generated": 96, "human&#95;wait": 8, "regenerated": 0, "rejected": 9, "status": "audit&#95;wait"}, "explore:c03-01-19": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 8, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c03-02-14": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 9, "regenerated": 0, "rejected": 3, "status": "audit&#95;wait"}, "explore:c03-03-14": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 10, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c03-04-19": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 2, "status": "audit&#95;wait"}, "explore:c03-05-20": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 5, "regenerated": 0, "rejected": 2, "status": "audit&#95;wait"}, "explore:c03-06-11": {"approved": 0, "audited": 88, "category": "楽器", "generated": 88, "human&#95;wait": 0, "regenerated": 0, "rejected": 2, "status": "running"}, "explore:c03-08-16": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 5, "regenerated": 0, "rejected": 7, "status": "audit&#95;wait"}, "explore:c03-09-17": {"approved": 0, "audited": 96, "category": "楽器", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c04-02-17": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 1, "status": "audit&#95;wait"}, "explore:c04-03-20": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 3, "status": "audit&#95;wait"}, "explore:c04-04-13": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 3, "status": "audit&#95;wait"}, "explore:c04-05-15": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 3, "status": "audit&#95;wait"}, "explore:c04-06-09": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 9, "regenerated": 0, "rejected": 8, "status": "audit&#95;wait"}, "explore:c04-07-17": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 8, "regenerated": 0, "rejected": 6, "status": "audit&#95;wait"}, "explore:c04-08-15": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 9, "regenerated": 0, "rejected": 4, "status": "audit&#95;wait"}, "explore:c04-09-20": {"approved": 0, "audited": 96, "category": "家具", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 5, "status": "audit&#95;wait"}, "explore:c05-01-18": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 4, "status": "audit&#95;wait"}, "explore:c05-02-19": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 2, "status": "audit&#95;wait"}, "explore:c05-05-06": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 8, "status": "audit&#95;wait"}, "explore:c05-06-20": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 6, "regenerated": 0, "rejected": 0, "status": "audit&#95;wait"}, "explore:c05-07-14": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 8, "regenerated": 0, "rejected": 2, "status": "audit&#95;wait"}, "explore:c05-08-14": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 9, "status": "audit&#95;wait"}, "explore:c05-09-18": {"category": "植物", "human&#95;wait": 0, "quarantine&#95;sha256": "83d0b7295c1bd18a6549c21b212e16cb71eed5a2141eb83501dde66ed0cdc682", "recovery&#95;request": "pt-explore-c05-09-18-r0-dup-0028", "status": "recovery&#95;wait"}, "explore:c05-10-14": {"approved": 0, "audited": 96, "category": "植物", "generated": 96, "human&#95;wait": 7, "regenerated": 0, "rejected": 0, "status": "audit&#95;wait"}, "explore:c06-01-15": {"approved": 0, "audited": 0, "category": "鳥類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c06-02-20": {"approved": 0, "audited": 0, "category": "鳥類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c06-03-16": {"approved": 0, "audited": 0, "category": "鳥類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c06-04-18": {"approved": 0, "audited": 0, "category": "鳥類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c06-05-13": {"approved": 0, "audited": 0, "category": "鳥類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c06-06-18": {"approved": 0, "audited": 0, "category": "鳥類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c07-01-19": {"approved": 0, "audited": 0, "category": "昆虫", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c07-02-18": {"approved": 0, "audited": 0, "category": "昆虫", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c07-03-13": {"approved": 0, "audited": 0, "category": "昆虫", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c07-04-10": {"approved": 0, "audited": 0, "category": "昆虫", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c07-05-19": {"approved": 0, "audited": 0, "category": "昆虫", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c07-06-17": {"approved": 0, "audited": 0, "category": "昆虫", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c08-01-20": {"approved": 0, "audited": 0, "category": "果物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c08-02-18": {"approved": 0, "audited": 0, "category": "果物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c08-03-19": {"approved": 0, "audited": 0, "category": "果物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c08-04-19": {"approved": 0, "audited": 0, "category": "果物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c08-05-20": {"approved": 0, "audited": 0, "category": "果物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c08-06-19": {"approved": 0, "audited": 0, "category": "果物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c09-01-18": {"approved": 0, "audited": 0, "category": "野菜", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c09-02-19": {"approved": 0, "audited": 0, "category": "野菜", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c09-03-19": {"approved": 0, "audited": 0, "category": "野菜", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c09-04-20": {"approved": 0, "audited": 0, "category": "野菜", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c09-05-19": {"approved": 0, "audited": 0, "category": "野菜", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c09-06-19": {"approved": 0, "audited": 0, "category": "野菜", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c10-01-06": {"approved": 0, "audited": 0, "category": "衣類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c10-03-17": {"approved": 0, "audited": 0, "category": "衣類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c10-04-18": {"approved": 0, "audited": 0, "category": "衣類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c10-05-18": {"approved": 0, "audited": 0, "category": "衣類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c10-06-17": {"approved": 0, "audited": 0, "category": "衣類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c10-07-19": {"approved": 0, "audited": 0, "category": "衣類", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c11-01-18": {"approved": 0, "audited": 0, "category": "調理器具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c11-02-20": {"approved": 0, "audited": 0, "category": "調理器具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c11-03-17": {"approved": 0, "audited": 0, "category": "調理器具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c11-04-18": {"approved": 0, "audited": 0, "category": "調理器具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c11-05-11": {"approved": 0, "audited": 0, "category": "調理器具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c11-06-16": {"approved": 0, "audited": 0, "category": "調理器具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c12-01-17": {"approved": 0, "audited": 0, "category": "文房具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c12-02-20": {"approved": 0, "audited": 0, "category": "文房具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c12-03-14": {"approved": 0, "audited": 0, "category": "文房具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c12-04-09": {"approved": 0, "audited": 0, "category": "文房具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c12-05-18": {"approved": 0, "audited": 0, "category": "文房具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c12-06-19": {"approved": 0, "audited": 0, "category": "文房具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c13-01-17": {"approved": 0, "audited": 0, "category": "建築物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c13-02-17": {"approved": 0, "audited": 0, "category": "建築物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c13-03-03": {"approved": 0, "audited": 0, "category": "建築物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c13-04-13": {"approved": 0, "audited": 0, "category": "建築物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c13-05-19": {"approved": 0, "audited": 0, "category": "建築物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c13-06-19": {"approved": 0, "audited": 0, "category": "建築物", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c14-01-20": {"approved": 0, "audited": 0, "category": "工具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c14-02-12": {"approved": 0, "audited": 0, "category": "工具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c14-05-20": {"approved": 0, "audited": 0, "category": "工具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c14-06-20": {"approved": 0, "audited": 0, "category": "工具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c14-08-12": {"approved": 0, "audited": 0, "category": "工具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c14-09-16": {"approved": 0, "audited": 0, "category": "工具", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c15-01-20": {"approved": 0, "audited": 0, "category": "スポーツ用品", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c15-03-17": {"approved": 0, "audited": 0, "category": "スポーツ用品", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c15-04-19": {"approved": 0, "audited": 0, "category": "スポーツ用品", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c15-05-16": {"approved": 0, "audited": 0, "category": "スポーツ用品", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c15-06-16": {"approved": 0, "audited": 0, "category": "スポーツ用品", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c15-07-12": {"approved": 0, "audited": 0, "category": "スポーツ用品", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c16-01-13": {"approved": 0, "audited": 0, "category": "電子機器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c16-02-18": {"approved": 0, "audited": 0, "category": "電子機器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c16-03-18": {"approved": 0, "audited": 0, "category": "電子機器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c16-05-14": {"approved": 0, "audited": 0, "category": "電子機器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c17-01-19": {"approved": 0, "audited": 0, "category": "自然地形", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c17-02-17": {"approved": 0, "audited": 0, "category": "自然地形", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c17-03-20": {"approved": 0, "audited": 0, "category": "自然地形", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c17-04-15": {"approved": 0, "audited": 0, "category": "自然地形", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c18-01-11": {"approved": 0, "audited": 0, "category": "天体", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c18-02-19": {"approved": 0, "audited": 0, "category": "天体", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c18-03-14": {"approved": 0, "audited": 0, "category": "天体", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c18-04-09": {"approved": 0, "audited": 0, "category": "天体", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c19-01-09": {"approved": 0, "audited": 0, "category": "職業", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c19-02-15": {"approved": 0, "audited": 0, "category": "職業", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c19-03-12": {"approved": 0, "audited": 0, "category": "職業", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c19-04-20": {"approved": 0, "audited": 0, "category": "職業", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c20-01-13": {"approved": 0, "audited": 0, "category": "食器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c20-06-07": {"approved": 0, "audited": 0, "category": "食器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c20-07-17": {"approved": 0, "audited": 0, "category": "食器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}, "explore:c20-08-14": {"approved": 0, "audited": 0, "category": "食器", "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0, "status": "running"}}, "per&#95;category": {"スポーツ用品": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "乗り物": {"approved": 0, "audited": 768, "generated": 768, "human&#95;wait": 64, "regenerated": 0, "rejected": 34}, "天体": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "家具": {"approved": 0, "audited": 768, "generated": 768, "human&#95;wait": 58, "regenerated": 0, "rejected": 33}, "工具": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "建築物": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "文房具": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "昆虫": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "果物": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "植物": {"approved": 0, "audited": 672, "generated": 672, "human&#95;wait": 47, "regenerated": 0, "rejected": 25}, "楽器": {"approved": 0, "audited": 760, "generated": 760, "human&#95;wait": 50, "regenerated": 0, "rejected": 19}, "海洋動物": {"approved": 0, "audited": 768, "generated": 768, "human&#95;wait": 46, "regenerated": 0, "rejected": 35}, "職業": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "自然地形": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "衣類": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "調理器具": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "野菜": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "電子機器": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "食器": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}, "鳥類": {"approved": 0, "audited": 0, "generated": 0, "human&#95;wait": 0, "regenerated": 0, "rejected": 0}}, "regenerated": 0, "rejected": 146} ／ 再開位置 human review / next tick / Phase 2 decision ／ エラー &#91;&#93; ／ メモ 全保存済みペアの説明文進捗。正式採択ではない。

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
| GitHub API残り枠（保存前の記録） | 479 / 500 |
| API使用トークン | 6296417 |
| API費用 USD | 2.178556900000001 |
| GPU時間（秒） | — |
| 保存容量（bytes） | 113206599 |

GitHub API上限：500回/60分（通常450回、保存予備50回）。未記録値は実績に含めません。

</details>

<details>
<summary>OpenAI API・Batch処理状況（3062ジョブ）</summary>

| API方式 | 入力token | 出力token | 費用推定 USD | 予約・未確定 USD |
|---|---:|---:|---:|---:|
| standard | 2,424,129 | 3,872,288 | 2.178557 | 0.005513 |
| batch | 0 | 0 | 0.000000 | 0.000000 |
| background | 未確定 | 未確定 | 0.000000 | 0.000000 |

**Batch / Background：実行・送信確認中 0 ／ 待機 0 ／ 回収待ち 0 ／ 回収済み 0**


run予算：20.0 USD。費用はトークン単価からの推定（未確定分を別表示）。

| 工程 / job | API方式 | 状態 | 要求数 | 成功 / 失敗 / 不明 | Provider ID |
|---|---|---|---:|---|---|
| 02&#95;probe&#95;text&#95;generation / std-941d779a162531b3631e2e0b | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-c0533d528917c0b72eaf5a82 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-06a9fc1ac9f6d49bf72eb6fa | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-c58b8723efff4bb4d1f195ea | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-05c90a699f53141ca5d37173 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-a7dea477fe36a038dcf960bf | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-5725ec4074117dab013c75ac | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-38f5696a8fa5ec9b7ba10404 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-c9593fc68180d1a2fc1cac57 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-97a2ee9201f2083123aa29e4 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-af2135241fcb0bbe12a65f4b | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-8e1163dcf1629cbeecbb30c0 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-0a0a6d814fa796580f60f554 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-dd98de75acc564ee401d856e | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-ce805db6a64a298ded060f3c | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-ae9f2b951249bcd9c55f5673 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-c880466bfb64cbe543065e8e | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-b3ec64133fcb29baedae892f | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-8fc5f86e46715e9bf7c6dea7 | standard | collected | 1 | 1 / 0 / 0 | — |
| 02&#95;probe&#95;text&#95;generation / std-70ea1dabb26da79e40eae789 | standard | collected | 1 | 1 / 0 / 0 | — |

直近20ジョブのみ表示。成功はAPI結果の保存を意味し、文章品質合格や実験工程の完了とは別。全件はmanifest参照。

</details>
