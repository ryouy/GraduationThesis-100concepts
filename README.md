# GraduationThesis-100concepts

Colab再現ノートブック（01〜08）と、それが使う実験コード一式。
研究プロトコル [v1.1](docs/main_experiment_protocol_v1_0.md) の実験を、**20カテゴリ×各5ペア採択（最大100ペア）** で再現・実行するための独立リポジトリです。

- 元の実験（38ペア）のリポジトリ: [ryouy/GraduationThesis](https://github.com/ryouy/GraduationThesis)。**そのリポジトリは変更していません。**
- ノートブック: [main_experiment/notebooks/reproducible_colab/](main_experiment/notebooks/reproducible_colab/)
- 結果の保存先: このリポジトリの `main_experiment/runs/<RUN_ID>/`（各ノートブックの設定フォームで指定）

## Colabで開く（01〜08を順に実行）

| ノートブック | 内容 | Colab |
|---|---|---|
| 01 | 概念候補・Probe説明文 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/01.ipynb) |
| 02 | Probe Hidden State・学習 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/02.ipynb) |
| 03 | 概念引継ぎ | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/03.ipynb) |
| 04 | Cue生成・選定 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/04.ipynb) |
| 05 | 独立確認・正式採択 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/05.ipynb) |
| 06 | 本実験Hidden State・Logit Lens | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/06.ipynb) |
| 07 | 回答生成・評価 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/07.ipynb) |
| 08 | 統計解析 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/08.ipynb) |

番号はノートブックの実行順です。旧工程の番号は内部の実験識別子として維持しています。01では旧01・02を順番に実行し、工程選択は不要です。内部コードの長いセルは初期状態で折りたたんであります。

20カテゴリ × 各5ペア（最大100ペア）を目標とし、各カテゴリ10個のX候補を用意します。詳しくは[ノートブックガイド](main_experiment/notebooks/reproducible_colab/README.md)を参照してください。

- 各ノートブックの最初のセルは設定フォーム（チェックボックス・プルダウン・入力欄）です。有料API・GPU・GitHub保存のスイッチは初期値OFFです。
- 前のノートブックが出力したrun IDなどを次の設定フォームに貼ります。受け渡す値の一覧は [ノートブックREADME](main_experiment/notebooks/reproducible_colab/README.md) にあります。
- Colabの「シークレット」に `GITHUB_RESULTS_TOKEN`（このリポジトリへの書込み権限）と、API工程では `OPENAI_API_KEY` を登録します。
- 長時間のGPU工程（03・08・09・10）は、統合ノートブック内でも工程単位で実行します。
- GitHub APIは1時間あたり500回までの枠（通常は450回）を台帳で管理し、保存はまとめて（1コミットに複数ファイル）行います。
