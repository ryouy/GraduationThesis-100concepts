# 01〜12 Colab再現ノートブック（100概念版）

研究プロトコル v1.1。5カテゴリ × 20概念 ＝ **X概念100個**（初期X 100・カテゴリあたり最大20ペア）で、01から12まで通して実行するためのノートブックです。
旧実験（38ペア）のリポジトリ [ryouy/GraduationThesis](https://github.com/ryouy/GraduationThesis) は**変更していません**。結果はこのリポジトリの `main_experiment/runs/<RUN_ID>/` に保存されます。

## 推奨：統合版（7冊）

| 新しいノートブック | 工程 | 引継ぎと注意点 |
|---|---|---|
| [01](01.ipynb) | 01+02：概念候補・Probe文 | **固定Pythonソース44件をコードセル内に収録**。既存の動作中runは変更しない。 |
| [03](03.ipynb) | 03+04：Probe抽出・学習 | 03 GPU抽出後、GPU run/commitを04へ渡す。CPU/GPU切替は明示的に実施する。 |
| [05](05.ipynb) | 05a+05b：引継ぎ・独立確認 | **05a→06→07→05b** の順。05bは07が終わるまで動かさない。 |
| [06](06.ipynb) | 06+07：Cue生成・選定 | 06のEXPORT_RUNを07へ渡す。人手確認を飛ばさない。 |
| [08](08.ipynb) | 08+09：本実験抽出・Lens | 08の正式保存後に09。04のProbe runと整合性を確認。 |
| [10](10.ipynb) | 10：5 seed回答生成 | GPUと保存の独立チェックを保持。 |
| [11](11.ipynb) | 11+12：回答評価・統計 | AI評価、人手検証、探索的統計の区別を保持。 |

**実行順：** 01 → 03（03→04）→ 05の05a → 06（06→07）→ 05の05b → 08（08→09）→ 10 → 11（11→12）。

### 実装の透明性と互換性

- 新しい01は固定commit `500cff3edb34373759b8d38db4f3a45c212facd4` のPython/JSONファイルをノートブック内の `%%writefile` セルに内蔵しています。**Pythonソースのclone/fetchは行いません**。元コードのGit checkout照合を、内蔵モジュールの固定blob照合へ変更しています。
- 新しい03/05/06/08/10/11は、まず個別ノートブックの工程別コードをそのまま収録した**構成統合版**です。03/04/05の外部Python実装への既存依存までは、まだ完全内蔵化していません。これらを完全自己完結版として動作検証したという意味ではありません。
- 新しい統合版のColab GPU・課金API・GitHub保存の本番通し試験は未実施です。旧個別ノートブックを互換性のため残しています。特に**現在走行中の旧01/02のノートブックやrunを停止・変更・移行しないでください**。
- Driveは使わず、`/content/` 一時領域 + GitHubへの保存/チェックポイントを継続します。既存runを同時に2端末から実行しないでください。

## 実行順と、次のノートブックへ渡す値

**05は[統合ノートブック](05_concept_handoff_and_confirmation.ipynb)を推奨します。** 05a部分を実行した後、06→07を実行し、同じ05ノートブックへ戻って05b部分を実行してください。05a/05bの旧個別ファイルも互換性のため保持しています。統合しただけで、独立確認やBH補正を省略するものではありません。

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

**実行順は 01 → 02 → 03 → 04 → 05a → 06 → 07 → 05b → 08 → … → 12 です。** 05aと05bは同一ノートブック内の独立した節です。05bは07の凍結結果が必要なため、06・07の完了後に実行します。各ノートブックは1回の実行で完結します。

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

## 100概念の設定

概念数は `main_experiment/config_v0100/experiment.json` が唯一の設定元です（ノートブックやコードに件数を直書きしていません）。

| 設定 | 値 | 意味 |
|---|---|---|
| `initial_x_per_category` | 20 | カテゴリごとに処理するX概念数（5カテゴリ → 100） |
| `reserve_x_per_category` | 0 | 予備Xは使わない（全件を初期Xとして処理） |
| `pairs_per_category` | 20 | カテゴリごとの探索ペア数の上限（→ 最大100ペア） |
| `target_per_category` | 20 | 05の正式選定でカテゴリごとに採用する上限 |

ペア数は、探索Probeを通過した数に応じて**最大100**になります。06以降の件数（Cue数・入力数・回答数）は、上流のmanifestからその都度導出します（旧実験の「38ペア・1,900入力・9,500回答」は固定していません）。

## 非公開リポジトリで使う場合

コードの取得（`git fetch`）とデータの読み出しは、Colab Secretsのトークン（`GITHUB_RESULTS_TOKEN` または `GITHUB_TOKEN`）があれば認証付きで行います。トークンは対象リポジトリへの読み書き権限が必要です。公開リポジトリでもそのまま動きます。

## 検証状況

- オフラインのテスト（`python -m unittest discover -s main_experiment/tests`）とノートブックの静的検査（構文・設定フォーム・件数の導出）は実施済みです。
- **Colab上での実行（GPU計算・有料API・GitHub保存・01→12の通し）は未実施**です。最初は、各ノートブックを少数テストで通してください。
- 11の**別名辞書**は、新しい概念には既製のものが無いため、概念名と単純な複数形から自動生成します。`mention_dictionary_status` に「研究者確認待ち」と記録されます。確認・修正した辞書は `alias_json` で指定できます。

## 旧実験からの変更点

[docs/100concepts_changes.md](../../../docs/100concepts_changes.md) を参照してください。
