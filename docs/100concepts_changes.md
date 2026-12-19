# 旧38ペア実験からの変更点（100概念版）

旧実験: [ryouy/GraduationThesis](https://github.com/ryouy/GraduationThesis)（変更していません）。

## 設計上の変更

| 項目 | 旧（38ペア実験） | 100概念版 | 設定元 |
|---|---|---|---|
| 初期X（カテゴリあたり） | 10（計50） | 20（計100） | `config_v0100/experiment.json` `initial_x_per_category` |
| 予備X | 各10 | なし | `reserve_x_per_category` |
| 探索ペア上限（カテゴリあたり） | 8（→ 実績38ペア） | 20（最大100） | `pairs_per_category` |
| 正式選定の上限（カテゴリあたり） | 5 | 20 | `target_per_category` |
| 結果の保存先 | `ryouy/GraduationThesis` | `ryouy/GraduationThesis-100concepts` | `storage.repository` |

件数の読み出しは `common/validation.py` の `concept_scale()` に集約しています。設定キーが無い場合は旧実験の値（50・8・5）に戻ります。

## コードの変更

- `phase05_v0100.plan()` / `finalize()`：初期X・ペア上限・選定上限を設定から取得（旧: 10 / 8 / 5 を直書き）。
- `run_v0100_phase1.py`：`--max-items` の固定値50を、設定から導いた値との一致検査に変更（省略時は自動）。
- `tools/phase06_standalone.py`：「38ペア」「旧runのID・コミットとの一致」の検査を、上限100・形式検査に変更。
- テスト：まとめ保存（`save_batch`）とZIPメンバー参照に追随していなかったテスト用ダミーを更新。旧実験の履歴（旧run・旧ノートブック・削除済みコミット）を前提にしていたテストは除外。

## ノートブックの変更

- 設定セルをColab標準フォーム（チェックボックス・プルダウン・入力欄）に統一し、手書きで `True/False` を書き換えていた設定（03・04・07）もフォーム化。項目をグループ分けし、説明を付与。
- 08〜10の `execute` / `save` の初期値をOFFに変更（他の工程と同じ「初期値は実行しない」）。
- 旧実験のrun ID・コミットSHA・ハッシュ（入力欄の既定値）を空欄または新しい名前（`…-c100-…`）に変更。
- 件数の固定値（38ペア・912文・1,900入力・9,500回答）を、上流のmanifest・データから導出。
- 取得処理をトークン対応（非公開リポジトリでも動作）。
- 12は埋め込み出力（約3MB）を削除。

## 未検証

Colab上での実行（GPU計算・有料API・GitHub保存・01→12の通し）は未実施です。
