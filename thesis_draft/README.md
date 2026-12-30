# 卒業論文ドラフト

## 最新統合原稿（6ページ・5図・Sofa / Lamp）

- [英文統合原稿（正本）](thesis_integrated.md)
- [日本語訳](thesis_integrated_ja.md)
- [採用図・出所](figures/README.md)

旧稿・章別草稿は比較用に保管。最新統合稿は身近な研究動機、探索的な非対称性の発見、実例 Sofa / Lamp、再現性の追記、参考文献15件の短縮形式、5図とモデル規模比較表を含む。PDF・LaTeX一式はローカル成果物（未アップロード）。

## 以前の記録（参考）

# 卒論下書き

> [!IMPORTANT]
> **確定した執筆方針（2026-12-29）：意味的距離依存性と促進・抑制の非対称性を二本柱とする。**
>
> 第一の柱：Cue–X間の距離が指示効果を制約する。第二の柱：促進は距離相関を弱め、抑制は強め、その変化量は多くの組合せで非対称（Fの直接検定7/9）。モデル規模・層別動態は両現象の性質を特徴づける補完的分析。平均効果の非対称性Cと相関変調Fは区別する。因果機構や普遍的スケーリング則は断定しない。
>
> English working claim: Concept control is constrained by cue–target semantic distance, and promotion and suppression asymmetrically modulate distance dependence in the investigated models.

2026-12-29。新実験に対応する執筆作業用ディレクトリ。旧稿は改変せず保存し、現行の実験方法と区別する。全章で英文と日本語訳を併記する。

| 資料 | 内容 |
|---|---|
| [abstract.md](abstract.md) | 実測結果に基づく英文要旨・日本語訳 |
| [introduction.md](introduction.md) | 旧イントロ原文を保全し、現行推敲稿（英文・和訳）を併記 |
| [methods.md](methods.md) | 実行済み実験の英文手法章・日本語訳・数式・統計分析 |
| [results.md](results.md) | 二本柱を中心とした章別旧稿の結果章・英文和訳（主要図4枚） |
| [figures/](figures/) | 採用図6枚・原図・出所一覧 |
| [discussion.md](discussion.md) | 先行研究との接続・解釈・限界・英文和訳 |
| [conclusion.md](conclusion.md) | 二本柱の結論・英文和訳 |
| [references.md](references.md) | 正式書誌・引用候補（旧稿番号対応を保全） |
| [旧稿全文](archive/thesis_draft_legacy.md) | 旧repo docs/thesis_draft.md の原文コピー |
| [指導教員メモ](archive/thesis_intro_teacher_memo_20261221.md) | 機械心理学についての原文・執筆メモ |

## 旧8ページ版の編集方針（参考）

[統計照合・8ページ構成メモ](submission_plan.md)：促進・抑制双方の内部指標の距離依存性が原CSVで支持された。非対称性の直接検定7/9も確認済み。旧8ページ版では本文5図。旧版の図は保管。ページ配分は参考文献込み8ページを暫定想定。

## 最新版の統合原稿（6ページ版）

**[thesis_integrated_ja.md（日本語訳）](thesis_integrated_ja.md)** — 最新の英文統合稿に対応する全文和訳。章・節番号、数式、主要統計値、採用6図、参考文献15件を維持。英文原稿を正本とする。

**[thesis_integrated.md](thesis_integrated.md)** — 題名・Abstract・Introduction・Methods・Results（採用6図）・Discussion・Conclusion・Referencesを英語の単一論文として統合・簡潔化した最新版。A4縦2段組を想定。2026-12-30の最新版は会津大学の書式を再現した仮組版（20.74ptの2行タイトル、全6ページ）で確認済み。正式テンプレートへの最終移行は未実施。章別の英文・日本語訳は下記資料に保持。

## 執筆時の参照資料

- [実験プロトコル](../main_experiment/reports/2026-12-28/experiment_protocol.md)
- [統計結果台帳](../main_experiment/reports/2026-12-28/statistics_reference.md)
- [結果と図](../main_experiment/reports/2026-12-28/README.md)
- [詳細統計](../main_experiment/reports/2026-12-28/statistical_details.md)

## 次の執筆作業

2026-12-29：全章の推敲稿を更新。二本柱、用語、結果の解釈、英文と和訳の対応、図の参照、主要関連5文献の記述を整理した。原CSV全行・未確認の学習設定・最終図の作図条件・参考文献の完全な書誌および投稿先の字数制限は引き続き照合する。旧稿の計画値を引き継がない。Methodsの未確認項目と文献の書誌・本文を確認してから英語最終稿へ統合する。旧稿の相対リンクは原文保全のため変更していないので、必要時は[旧リポジトリ](https://github.com/ryouy/GraduationThesis/tree/main/docs)を参照する。

採用題目: *Effects of Semantic Distance on Concept Control and Asymmetric Sensitivity to Instructions in LLMs*.

和題：大規模言語モデルの概念制御における意味的距離の影響と指示に対する感受性の非対称性

## 採用タイトル・候補の記録

[title_candidates.md](title_candidates.md) — 案1を採用。案4・6は今後の学会投稿等の候補として保管。


2026-12-30：6ページ版の英文・日本語統合稿に更新。序論は旧稿の身近な動機を中心にし、非対称性は事前仮説ではなく追加探索分析の知見として位置づける。モデル規模比較専用図をFigure 4に追加し、層別図をFigure 5・6に繰り下げた。以前の8ページ版は[更新前のコミット](https://github.com/ryouy/GraduationThesis-100concepts/tree/4e7b94e0415cb5192044c9dc4c1fbcde68da5bce/thesis_draft)に保存。章別草稿も変更していない。PDFファイルはチャットの添付版を参照。
