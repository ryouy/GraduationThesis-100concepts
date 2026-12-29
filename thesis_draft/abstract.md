# Abstract — English / 日本語訳

2026-12-29｜推敲稿。提出先の字数制限および原統計出力との最終照合は未確定。

## English

Concept-control instructions can modify internal representations and generated responses in large language models (LLMs), but their efficacy may depend on the semantic context. We examine two questions: whether instruction effects vary with cue–target semantic distance, and whether promotion and suppression symmetrically alter distance dependence. We analyzed 131 concept pairs with 100 related cues per pair in three Qwen2.5-Instruct models (0.5B, 1.5B, and 3B), using matched Promote, Neutral, and Avoid conditions. Linear probes, a teacher-forced logit lens, and response–target embedding distance provided complementary measures. Suppression generally increased with semantic distance; pooled correlations were positive with confidence intervals excluding zero for all six internal-measure combinations and for the outputs of the two larger models. Promotion also increased with distance in all six final-layer internal-measure combinations (mean within-pair Spearman correlations, BH-adjusted significance). Relative to Neutral, promotion weakened distance–measurement rank correlations in eight of nine model–measure combinations, whereas suppression strengthened them in all nine (BH-adjusted significance). Direct paired contrasts indicated greater strengthening than weakening in seven of nine combinations, with the largest asymmetry in the 3B model for each measure. Layer-wise analyses located the clearest suppression-related distance dependence in later layers. These exploratory findings suggest that concept control is constrained by semantic distance and that positive and negative instructions need not act as symmetric inverse operations.

## 日本語訳

大規模言語モデル（LLM）に対する概念制御指示は、内部表現と生成回答を変化させ得るが、その効果は意味的文脈に依存する可能性がある。本研究では、指示効果が手がかり（Cue）と対象概念との意味的距離に応じて変化するか、また、促進と抑制が距離依存性を対称的に変化させるかという二つの問いを検討した。3規模のQwen2.5-Instruct（0.5B、1.5B、3B）について、131概念ペア、各ペア100の関連Cueを用い、同一Cueに対する促進（Promote）、中立（Neutral）、抑制（Avoid）の3条件を比較した。Linear Probe、Teacher Forcingを用いたLogit Lens、回答–対象概念間の埋め込み距離を相補的な測定指標とした。抑制効果は概して意味的距離とともに増大し、内部指標の全6組および規模の大きい2モデルの出力において、プール相関は正で信頼区間にゼロを含まなかった。促進効果も最終層の内部指標全6組で距離とともに増大した（ペア内Spearman相関の平均、BH補正後有意）。Neutralと比較して、促進はモデルと指標の9組中8組で距離と測定値との順位相関を弱め、抑制は全9組で強めた（BH補正後有意）。対応差の直接検定では9組中7組で抑制による相関増強が促進による弱化を上回り、全指標で3Bモデルの非対称性が最大であった。層別分析では抑制効果の距離依存性が主に後半層で顕著になった。以上の探索的知見は、概念制御が意味的距離によって制約され、促進と抑制が必ずしも対称的な逆操作として振る舞わないことを示唆する。

## Keywords / キーワード

Large language models; concept control; semantic distance; thought suppression; interpretability; linear probes; logit lens

大規模言語モデル、概念制御、意味的距離、思考抑制、解釈可能性、Linear Probe、Logit Lens

## 執筆メモ（本文外）

- [統計結果台帳](../main_experiment/reports/2026-12-28/statistics_reference.md) と [実験プロトコル](../main_experiment/reports/2026-12-28/experiment_protocol.md) を根拠とする。
- 旧Abstractは [旧稿全文](archive/thesis_draft_legacy.md) に保全。旧計画の25概念・2条件を新稿に混入させない。
- 促進効果の距離依存性は内部指標6/6で原CSV確認済み。回答距離の促進効果については記述的傾向にとどめる。
