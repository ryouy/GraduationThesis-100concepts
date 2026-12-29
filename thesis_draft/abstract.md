# Abstract — 英文・和訳

2026-12-29｜実測結果に基づく作業稿。提出時に字数制限・原CSVとの照合を行う。

## English

Instructions to promote or suppress a concept can alter the behavior and internal representations of large language models (LLMs), but the semantic constraints on such control remain incompletely understood. We investigate how the semantic distance between a target concept and a cue relates to instruction effects under Promote, Neutral, and Avoid conditions. Our exploratory analysis uses 131 concept pairs, 100 related cues per pair, and three Qwen2.5-Instruct models (0.5B, 1.5B, and 3B), with linear probes, a teacher-forced logit lens, and response–target embedding distance as complementary measures. Our findings have two principal contributions. First, suppression effects generally increase with cue–target distance, with consistent evidence across internal measures and clearer output-level evidence in the two larger models. Promotion effects also tend to increase with distance. Second, promotion and suppression asymmetrically modulate distance dependence: promotion generally weakens distance–readout associations, whereas suppression strengthens them. Direct paired tests show that suppression-related strengthening exceeds promotion-related weakening in seven of nine model–measure combinations, particularly in the 3B model. Layer-wise analyses indicate that suppression-related distance dependence becomes prominent primarily in later Transformer layers. Although suppression can become weak for semantically close cues, we find no statistically significant systematic reversal in the tested distance intervals. These results characterize semantic constraints on instruction-based concept control within the investigated models and stimuli, without establishing a causal mechanism linking internal representations to generated responses.

## 日本語訳

特定の概念を促進・抑制する指示は、大規模言語モデル（LLM）の振る舞いや内部表現を変化させるが、その制御が受ける意味的制約については十分に明らかになっていない。本研究では、促進（Promote）、中立（Neutral）、抑制（Avoid）の3条件において、対象概念と手がかり（Cue）との意味的距離が指示効果とどのように関連するかを検討した。131概念ペア、各ペア100関連Cue、3規模のQwen2.5-Instruct（0.5B、1.5B、3B）を対象とする探索的分析を行い、Linear Probe、Teacher Forcingを用いたLogit Lens、生成回答と対象概念との埋め込み距離を相補的な指標として用いた。中心的な発見は二つである。第一に、抑制効果は概してCueと対象概念との距離が大きいほど増大し、内部指標では一貫した支持が得られ、出力では規模の大きい2モデルでより明瞭な支持が得られた。促進効果にも距離に伴う増大傾向が見られた。第二に、促進と抑制は距離依存性を非対称に変調した。促進指示は距離と測定指標との相関を概して弱める一方、抑制指示は強めた。対応差の直接検定では9組中7組で抑制による相関増強が促進による弱化を上回り、特に3Bモデルで顕著であった。層別分析では、抑制効果の距離依存性が主にTransformerの後半層で顕著になることが示された。意味的に近いCueでは抑制効果が弱まる場合があったが、検定した距離区間において統計的に有意な系統的逆転は確認されなかった。以上の結果は、対象としたモデルと刺激における指示による概念制御の意味的制約を特徴づけるものであり、内部表現から生成回答への因果的機構を確立するものではない。

## Keywords / キーワード

Large language models; concept control; semantic distance; thought suppression; interpretability; linear probes; logit lens

大規模言語モデル、概念制御、意味的距離、思考抑制、解釈可能性、Linear Probe、Logit Lens

## 執筆メモ（本文外）

- [統計結果台帳](../main_experiment/reports/2026-12-28/statistics_reference.md) と [実験プロトコル](../main_experiment/reports/2026-12-28/experiment_protocol.md) を根拠とする。
- 旧Abstractは [旧稿全文](archive/thesis_draft_legacy.md) に保全。旧計画の25概念・2条件を新稿に混入させない。
- 促進効果の距離依存性は傾向として記述し、すべての指標・モデルで有意とは主張しない。
