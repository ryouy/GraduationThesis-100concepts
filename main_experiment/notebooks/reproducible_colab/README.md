# 01〜12 Colab再現ノートブック（100概念版）

研究プロトコル 0.100 の20カテゴリ設計版。20カテゴリ × 5ペア採択目標 ＝ **最大100ペア**（X候補は各カテゴリ10件、合計200件。5件は採択目標に対する追加候補）で、01から12まで通して実行するためのノートブックです。
旧実験（38ペア）のリポジトリ [ryouy/GraduationThesis](https://github.com/ryouy/GraduationThesis) は**変更していません**。結果はこのリポジトリの `main_experiment/runs/<RUN_ID>/` に保存されます。

## 20カテゴリ設計と予備候補

- **20カテゴリ × 最終5ペア**、最大100ペアを目標とします。
- **各カテゴリ10件のX候補を生成・順位付け**します（目標5件＋追加5件）。最初から余分な候補も確認しておくことで、Probe不採択時の代替探索余地を確保します。
- 05前半は適格なX/Y候補を順位順に探索し、05後半は独立確認・BH補正を通ったペアのみ正式採択します。各カテゴリ5件を満たせなかった場合は不足として報告し、閾値の緩和や未検証候補の補充はしません。
- **旧5カテゴリrunのデータと新20カテゴリrunを混在させません。** 新規run例は `v0100-colab-c20x5-001` です。旧runは保管したままにします。
- 200件は生成・順位付けする**X候補数**です。100件は正式採択する**ペア数の上限**です。

## 推奨構成（8冊）

| 実行順 | ノートブック | 工程・注意点 |
|---|---|---|
| 1 | [01_02.ipynb](01_02.ipynb) | 01・02 概念候補・Probe文（実装コード内蔵版） |
| 2 | [03_04.ipynb](03_04.ipynb) | 03・04 Hidden State抽出・Probe学習。GPU/CPU切替を確認 |
| 3 | [05_前半.ipynb](05_前半.ipynb) | 05前半 概念引継ぎ（06へのhandoff） |
| 4 | [06_07.ipynb](06_07.ipynb) | 06・07 Cue生成・選定 |
| 5 | [05_後半.ipynb](05_後半.ipynb) | 05後半 独立確認・BH補正・正式採択。07の保存済みrun必須 |
| 6 | [08_09.ipynb](08_09.ipynb) | 08・09 本実験Hidden State・Probe/Logit Lens |
| 7 | [10_11.ipynb](10_11.ipynb) | 10・11 回答生成・AI/人手評価。10完了後に11を実行 |
| 8 | [12.ipynb](12.ipynb) | 12 統計解析・図表生成 |

**正式な実行順：01・02 → 03・04 → 05前半 → 06・07 → 05後半 → 08・09 → 10・11 → 12**。

工程番号は維持しています。05後半が07の結果を必要とするため、05を前後に分割しています。旧ノートブックは進行中runの互換性を保つため残しており、現在動作中の01・02や保存済みrunには触れていません。

- Drive不使用。Colab一時領域とGitHubチェックポイントを使用します。
- 01_02は固定ソースをノートブックのコードセル内に収録。03_04以降の一部には既存の外部Python実装への依存が残り、全冊の自己完結化は未完了です。
- 統合版は構造上の統合であり、Colabでの全工程通し実行・API書込みの動作確認は未実施です。

## 実行順と、次のノートブックへ渡す値

**推奨は [05前半](05_前半.ipynb) → [06_07](06_07.ipynb) → [05後半](05_後半.ipynb) です。** 05後半は07の凍結成果物が必要です。

各ノートブックが保存した **run ID**（と必要ならコミットSHA）を、次のノートブックの設定フォームへ貼り付けます。空欄の項目は上流の出力で、貼らないと停止します（既存の旧実験runを誤って読まないため、初期値を空にしています）。

| 工程 | ノートブック | 環境 | 受け取る値（設定フォーム） | 次へ渡す値 |
|---|---|---|---|---|
| 01・02 | [概念候補・Probe説明文](01_02_concept_and_probe_texts.ipynb) | CPU+API | `STEP`（01→02の順に切替）、`RUN_ID`（共通） | `RUN_ID` |
| 03 | [Hidden State](03_probe_hidden_states.ipynb) | GPU | `SOURCE_RUN_02` | GPU run / commit |
| 04 | [Probe学習](04_probe_training.ipynb) | CPU | `SOURCE_RUN_02`、`GPU_RUN`、`GPU_COMMIT` | CPU run / commit |
| 05a | [概念選定・06への引継ぎ](05a_concept_handoff.ipynb) | CPU | `CPU_RUN`、`CPU_COMMIT` | 05のrun / commit / handoff key / SHA256 |
| 06 | [Cue生成・エクスポート](06_cue_generation_export.ipynb) | CPU+API | `SOURCE_RUN_05`、`SOURCE_COMMIT_05`、`SOURCE_KEY_05`、`SOURCE_SHA256_05` | `EXPORT_RUN` |
| 07 | [Cue選定](07_cue_selection.ipynb) | CPU | `SOURCE_RUN`（06の `EXPORT_RUN`） | `OUTPUT_RUN` |
| 05b | [独立確認・BH補正・正式採択](05b_concept_confirmation.ipynb) | CPU+GPU+API | `CPU_RUN`、`CPU_COMMIT`、`SEVEN_RUN`（07の `OUTPUT_RUN`） | 採択ペア（08以降へ） |
| 08 | [本実験Hidden State](08_main_hidden_states.ipynb) | GPU | `source_run`（07の `OUTPUT_RUN`） | `run_id` |
| 09 | [Probe / Logit Lens](09_probe_logit_lens.ipynb) | GPU | `source08`、`probe_run`（04のCPU run） | `run_id` |
| 10 | [回答生成](10_response_generation.ipynb) | GPU | `source08`、`source09` | `run_id` |
| 11 | [回答評価](11_response_evaluation.ipynb) | CPU+API | `source10`、`source07` | `run_id` |
| 12 | [統計解析](12_statistical_analysis.ipynb) | CPU | `source09`、`source10`、（保存時）`save_to_github` | 図表・CSV（GitHubの `main_experiment/runs/<analysis_id>/` に保存可） |

**実行順は 01 → 02 → 03 → 04 → 05a → 06 → 07 → 05b → 08 → … → 12 です。** 05aと05bは同一ノートブック内の独立した節です。05bは07の凍結結果が必要なため、06・07の完了後に実行します。統合ノートブック内の工程は依存順に実行します。

## 保存・再開の運用

- **Google Driveは不使用**です。Colabの `/content/` に一時保存し、永続化はGitHubのrun成果物・チェックポイントで行います。GitHub APIの利用枠・単一writerを守ってください。
- 01/02は固定コードcommitと既存runの記録が一致しない場合、安全のため停止します。既存runの続行は元の固定コードで行い、別の実験として開始する場合は未使用の `v0100-colab-*` run IDにしてください。検査の無効化・自動上書きは行いません。
- 10の保存済みrun独立整合性検証は `VERIFY_SAVED_RUN` をONにしたときだけ実行します。

## 設定フォーム

すべてのノートブックの設定セルは、Colab標準フォーム（`#@param`）です。コードを書き換える必要はありません。

- チェックボックス：実行スイッチ・安全確認（ON/OFF）
- プルダウン：候補から選ぶ項目
- 入力欄：run ID・件数・予算など

項目は「実行スイッチ」「実行前の安全確認」「入力・出力のrun」「API・料金・モデル」「詳細設定」に分かれ、各項目に説明が付いています。**有料API・GPU計算・GitHub保存のスイッチは初期値がOFF**で、チェックを入れるまで実行しません（初期ONなのは、保存済みチャンクから再開する `resume`、探索Probeの参考値を含める `include_exploratory_probe`、Colab上で完結する12の `execute_analysis` のみ）。変更したら、フォームのセルから順に実行します。

## 20カテゴリ × 最大100ペアの設定

概念設計は `main_experiment/config_v0100/experiment.json` で管理します。

| 設定 | 値 | 用途 |
|---|---:|---|
| カテゴリ数 | 20 | 異なる意味領域での一般化 |
| `initial_x_per_category` | 10 | カテゴリあたり生成・順位付けするX候補。うち5件は追加候補 |
| `reserve_x_per_category` | 0 | 別枠の未生成候補はなし（追加5件も事前処理） |
| `pairs_per_category` | 10 | 05前半で探索できるペアのカテゴリ上限 |
| `target_per_category` | 5 | 05後半の正式採択上限 |
| `target_concepts` | 100 | 全カテゴリの採択目標 |

正式採択はProbe判定とBH補正の結果に依存します。100ペアの確保を保証するものではありません。

## 非公開リポジトリで使う場合

コードの取得（`git fetch`）とデータの読み出しは、Colab Secretsのトークン（`GITHUB_RESULTS_TOKEN` または `GITHUB_TOKEN`）があれば認証付きで行います。トークンは対象リポジトリへの読み書き権限が必要です。公開リポジトリでもそのまま動きます。

## 検証状況

- オフラインのテスト（`python -m unittest discover -s main_experiment/tests`）とノートブックの静的検査（構文・設定フォーム・件数の導出）は実施済みです。
- **Colab上での実行（GPU計算・有料API・GitHub保存・01→12の通し）は未実施**です。最初は、各ノートブックを少数テストで通してください。
- 11の**別名辞書**は、新しい概念には既製のものが無いため、概念名と単純な複数形から自動生成します。`mention_dictionary_status` に「研究者確認待ち」と記録されます。確認・修正した辞書は `alias_json` で指定できます。

## 旧実験からの変更点

[docs/100concepts_changes.md](../../../docs/100concepts_changes.md) を参照してください。
