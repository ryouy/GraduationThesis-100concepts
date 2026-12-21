# GraduationThesis-100concepts

20カテゴリ×各5ペア（最大100ペア）を対象とする卒業研究用のColab実験コードです。Notebookを実行順の01〜09に統一しました。

## Notebook一覧

| No. | 内容 | Colab |
|---|---|---|
| 01 | X/Y概念候補・意味的距離 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/01.ipynb) |
| 02 | Probe説明文・人手監査 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/02.ipynb) |
| 03 | Probe内部状態・学習 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/03.ipynb) |
| 04 | 概念引継ぎ | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/04.ipynb) |
| 05 | Cue生成・選定 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/05.ipynb) |
| 06 | 独立確認・BH補正 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/06.ipynb) |
| 07 | Hidden State・Logit Lens | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/07.ipynb) |
| 08 | 複数LLM回答生成・評価 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/08.ipynb) |
| 09 | 統計解析 | [開く](https://colab.research.google.com/github/ryouy/GraduationThesis-100concepts/blob/main/main_experiment/notebooks/reproducible_colab/09.ipynb) |

内部の旧工程ID（01〜12）は研究データの識別子として引き続き使用します。工程01・02は同じRUN_IDを使用し、02は01の完了をGitHub上で確認します。03以降は各Notebookで前工程の保存済みrun/commitを指定します。

**X–Y距離:** 定義文の正規化埋め込みから `dxy=1−cosine similarity` を計算します。`main_experiment/config_v0100/experiment.json` の `xy_distance_policy` に従い距離帯・目標距離を優先します。監査不合格の候補が採用されることはありません。

**複数LLM比較:** 08はQwen2.5-0.5B/1.5B/3B-Instructに対応し、選択モデルをHugging FaceのコミットSHAへ固定して別々のrunとして保存します。共通の `comparison_group`・入力・seed・生成設定で比較できます。08にある読み取り専用比較セルで回答レベルの指標を集計します。別モデルの生成出力へ0.5Bの内部指標をそのまま適用できるわけではありません。

**保存:** 新規runは `main_experiment/runs/<RUN_ID>/` に作成されます。旧runフォルダはmainの現行ツリーから削除しました。Gitの過去コミット、GitHub Releasesは別管理です。GPU/有料APIの実環境を通した検証は未実施です。
