# GraduationThesis-100concepts

Colab再現ノートブック（01〜12）と、それが使う実験コード一式。
研究プロトコル [v1.1](docs/main_experiment_protocol_v1_0.md) の実験を、**100概念（5カテゴリ×20）** で再現・実行するための独立リポジトリです。

- 元の実験（38ペア）のリポジトリ: [ryouy/GraduationThesis](https://github.com/ryouy/GraduationThesis)。**そのリポジトリは変更していません。**
- ノートブック: [main_experiment/notebooks/reproducible_colab/](main_experiment/notebooks/reproducible_colab/)
- 結果の保存先: このリポジトリの `main_experiment/runs/<RUN_ID>/`（各ノートブックの設定フォームで指定）

## Colabで開く（上から順に実行）

| 順 | 工程 | 環境 | 開く |
|---|---|---|---|
| 01・02 | 概念候補・X/Y順位 / Probe説明文（`STEP`で切替） | CPU+API | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/01_02_concept_and_probe_texts.ipynb) |
| 03 | Probe用Hidden State | **GPU・長時間** | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/03_probe_hidden_states.ipynb) |
| 04 | Probe学習 | CPU | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/04_probe_training.ipynb) |
| 05a | 概念ペア選定・06への引継ぎ | CPU | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/05a_concept_handoff.ipynb) |
| 06 | Cue生成・エクスポート | CPU+API | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/06_cue_generation_export.ipynb) |
| 07 | Cue選定 | CPU（AI審査は任意） | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/07_cue_selection.ipynb) |
| 05b | 独立確認・BH補正・正式採択 | GPU+API+人手監査 | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/05b_concept_confirmation.ipynb) |
| 08 | 本実験Hidden State | **GPU・長時間** | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/08_main_hidden_states.ipynb) |
| 09 | Probe / Logit Lens | **GPU・長時間** | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/09_probe_logit_lens.ipynb) |
| 10 | 回答生成 | **GPU・長時間** | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/10_response_generation.ipynb) |
| 11 | 回答評価 | CPU+API | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/11_response_evaluation.ipynb) |
| 12 | 統計解析（図・表をGitHubへ保存） | CPU | [Colabで開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/11ab4889b6fe9568b7eb1166b9fdf8b8233e3aba/main_experiment/notebooks/reproducible_colab/12_statistical_analysis.ipynb) |

- **リンクはコミット固定**（`11ab488`）です。ノートブックを直したら、このリンクも新しいコミットに更新します。Colabのキャッシュや古いコピーを開かないための固定です。
- 各ノートブックの最初のセルは設定フォーム（チェックボックス・プルダウン・入力欄）です。有料API・GPU・GitHub保存のスイッチは初期値OFFです。
- 前のノートブックが出力したrun IDなどを次の設定フォームに貼ります。受け渡す値の一覧は [ノートブックREADME](main_experiment/notebooks/reproducible_colab/README.md) にあります。
- Colabの「シークレット」に `GITHUB_RESULTS_TOKEN`（このリポジトリへの書込み権限）と、API工程では `OPENAI_API_KEY` を登録します。
- 長時間のGPU工程（03・08・09・10）は、他の工程と分けたままにしてあります。
- GitHub APIは1時間あたり500回までの枠（通常は450回）を台帳で管理し、保存はまとめて（1コミットに複数ファイル）行います。
