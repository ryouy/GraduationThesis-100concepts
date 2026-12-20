# GraduationThesis-100concepts

Colab再現ノートブック（01〜12）と、それが使う実験コード一式。
研究プロトコル [v1.1](docs/main_experiment_protocol_v1_0.md) の実験を、**20カテゴリ×各5ペア採択（最大100ペア）** で再現・実行するための独立リポジトリです。

- 元の実験（38ペア）のリポジトリ: [ryouy/GraduationThesis](https://github.com/ryouy/GraduationThesis)。**そのリポジトリは変更していません。**
- ノートブック: [main_experiment/notebooks/reproducible_colab/](main_experiment/notebooks/reproducible_colab/)
- 結果の保存先: このリポジトリの `main_experiment/runs/<RUN_ID>/`（各ノートブックの設定フォームで指定）

## Colabで開く（上から順に実行）

| 順 | 工程 | Colab |
|---|---|---|
| 01・02 | X候補・Probe説明文（各カテゴリ10候補を準備） | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/01_02.ipynb) |
| 03・04 | Hidden State取得とProbe学習 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/03_04.ipynb) |
| 05前半 | 概念ペア探索・06への引継ぎ | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/05_%E5%89%8D%E5%8D%8A.ipynb) |
| 06・07 | Cue生成と選定 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/06_07.ipynb) |
| 05後半 | 独立確認・BH補正・正式採択 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/05_%E5%BE%8C%E5%8D%8A.ipynb) |
| 08・09 | 本実験Hidden State・Logit Lens | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/08_09.ipynb) |
| 10・11 | 回答生成・意味評価 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/10_11.ipynb) |
| 12 | 統計解析 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/12.ipynb) |

**20カテゴリ × 各5ペア採択が目標**です。各カテゴリに10件のX候補を準備し、5件分の追加探索余地を設けます。X候補は計200件、正式採択は最大100ペアです。条件を満たさない候補は採択しません。

旧5カテゴリrunは保全し、20カテゴリ版の新規runと混在させません。実行の詳細は[ノートブックREADME](main_experiment/notebooks/reproducible_colab/README.md)を参照してください。

- 各ノートブックの最初のセルは設定フォーム（チェックボックス・プルダウン・入力欄）です。有料API・GPU・GitHub保存のスイッチは初期値OFFです。
- 前のノートブックが出力したrun IDなどを次の設定フォームに貼ります。受け渡す値の一覧は [ノートブックREADME](main_experiment/notebooks/reproducible_colab/README.md) にあります。
- Colabの「シークレット」に `GITHUB_RESULTS_TOKEN`（このリポジトリへの書込み権限）と、API工程では `OPENAI_API_KEY` を登録します。
- 長時間のGPU工程（03・08・09・10）は、統合ノートブック内でも工程単位で実行します。
- GitHub APIは1時間あたり500回までの枠（通常は450回）を台帳で管理し、保存はまとめて（1コミットに複数ファイル）行います。
