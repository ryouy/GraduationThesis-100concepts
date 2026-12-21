# 未決定仕様：X–Y選定における意味的距離の考慮

- 記録日: 2026-12-21
- 状態: **未決定・未実装**
- 対象: 工程01のX候補ごとのY候補選定・順位付け

## 将来の変更方針

XのペアとなるYを選定するとき、XとYの**意味的距離**を評価・選定に加える。研究上の仕様（距離の定義、埋め込みモデル、距離を重視する方向・閾値、既存指標との重み付け、同率時の扱い、再現性および既存runとの互換性）は、研究者が後日決定する。

## 今回の扱い

今回のNotebook分離では意味的距離による選定基準は**変更しない**。既存プロンプト、X/Y候補生成、順位付け、監査、実験設定および保存済みrunの内容も変更しない。仕様確定後、工程01の選定ロジック・設定・検証に反映し、既存runに無断適用しない。

## 関連Notebook

- `main_experiment/notebooks/reproducible_colab/01.ipynb` : 工程01（X/Y候補）
- `main_experiment/notebooks/reproducible_colab/01_02_probe_texts.ipynb` : 工程02（説明文生成・監査）
- `main_experiment/notebooks/reproducible_colab/02.ipynb` : 旧工程03・04（既存ファイルを維持）

## データ保全

既存runにGitHub未同期のローカルSQLiteや結果不明のAPI送信がある場合、旧ランタイムを削除しない。Notebook分離は未同期データの同期成功や再開可能性を保証しない。
