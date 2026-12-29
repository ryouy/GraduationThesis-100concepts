# 4. Discussion — English / 日本語訳

2026-12-29｜二本柱の解釈を中心とした草稿。機構仮説と実証結果を区別する。

## English

### 4.1 Semantic constraints on concept control

The first principal finding is that the efficacy of concept-control instructions varies with the semantic relationship between the target and the cue. Ramnauth and Scassellati (2026) showed that a concept can remain recoverable from internal representations even when its explicit mention is avoided. Our results address a complementary question: when the target is named in all instruction conditions, how does the semantic context constrain the resulting changes in concept-related signals?

One possible interpretation is that semantically related cues provide additional support for target-related representations, making suppression more difficult. The near-zero mean probe effect for the nearest quintile in the 3B model is consistent with this account, but the logit lens and output distance still indicated suppression in that interval. For promotion, stronger baseline activation for close cues may leave less room for additional increases. These interpretations are compatible with the observed patterns, but neither a specific competition mechanism nor a ceiling effect was directly tested. Semantic distance is an embedding-based measure, not a direct measure of the causal strength of semantic associations.

The absence of significant systematic reversal in the tested intervals further distinguishes attenuation of suppression from ironic enhancement. It does not demonstrate that individual reversals never occur or that mean reversal is impossible under other tasks.

### 4.2 Promotion and suppression are not symmetric inverse operations

The second principal finding concerns the way instructions alter distance–readout associations. Promotion generally attenuated these associations, whereas suppression strengthened them. The paired asymmetry contrast showed that the strengthening under suppression exceeded the weakening under promotion in most tested combinations, particularly in the 3B model.

A descriptive account starts from the neutral baseline: promotion may increase target-related signals more for distant cues, reducing the disparity between close and distant contexts, whereas suppression may lower those signals more for distant cues, accentuating that disparity. This account illustrates how both instruction effects can increase with distance while their effects on distance dependence point in opposite directions. It is not a mathematical equivalence between effect–distance correlations and changes in Spearman correlation.

Importantly, the asymmetry is an empirical property of the tested instructions and readouts. Positive and negative directives differ in wording, and our findings alone do not establish distinct neural mechanisms for promotion and suppression.

### 4.3 Variation across models and layers

Model comparisons and layer-wise analyses help delimit the conditions under which the two central findings are most pronounced. The stronger suppression-related distance dependence and modulation asymmetry in the 3B model suggest that increasing model size within this family is accompanied by a change in sensitivity to semantic context. Since the three models also differ in architecture details and training outcomes, parameter count cannot be isolated as the cause.

The concentration of suppression-related distance dependence in later layers suggests a processing-stage dependence of the measured phenomenon. Rana (2026) similarly identified late-layer differences between successful and failed lexical suppression, but used baseline token probability rather than cue–target distance. The two observations are related without implying an identical mechanism. Layer-wise readouts do not identify where a causal mechanism originates. The effects of probe calibration, decoding geometry, and the relation between intermediate representations and final outputs require further investigation.

### 4.4 Relationship to prior studies and machine psychology

Psychology-inspired controlled experiments offer a means of characterizing language-model behavior without assuming that models possess human-like thoughts. Human white-bear experiments motivate questions about suppression, but our results do not establish the same psychological mechanism or a post-suppression rebound. Lindsey (2025) and Gurnee et al. (2026) motivate examining concept-related internal signals under natural-language directives. Gurnee et al.'s results on prompt sensitivity also suggest that the observed asymmetry should be tested with alternative formulations of suppression and promotion. The Yale study addresses persistent concept recoverability, while the present study emphasizes continuous cue–target semantic distance and a direct comparison of promotion and suppression. Other work on contextual interference and baseline token probability provides complementary accounts of why negative constraints may fail. A full novelty assessment requires checking the exact designs and analyses of those studies.

### 4.5 Limitations and future work

The analysis is exploratory and restricted to one instruction-tuned model family, English cues, selected concept pairs, and a short-response task. The common 131-pair set was selected using final-layer probe validation; incomplete human auditing and the use of AI-generated cues may introduce selection or measurement biases. Probe scores and logit-lens margins are operational readouts, and embedding distance does not fully characterize semantic content. Similar internal and output-level patterns do not establish causal mediation. Statistical uncertainty may also be affected by shared concepts and category-level dependencies between pairs.

Future work should replicate the two central findings across model families, alternative instruction wording and embedding methods, and independently curated stimuli. Causal interventions could test whether particular representations or layers contribute to the observed asymmetry. A concept-absent baseline and a direct mention-avoidance task would help connect these results more closely to the persistent-recoverability findings of Ramnauth and Scassellati.

## 日本語訳

### 4.1 概念制御の意味的制約

第一の主要な発見は、概念制御指示の効果が対象概念とCueとの意味的関係に応じて変化することである。Ramnauth and Scassellati（2026）は、対象概念への明示的言及を回避できても、その情報が内部表現から読み出し可能な場合があることを示した。本研究はこれを補完し、対象概念名を全指示条件で提示した場合に、意味的文脈が概念関連指標の変化をどのように制約するかを問う。

一つの解釈として、意味的に近いCueが対象概念に関連する表現を支持するため、抑制が困難になる可能性がある。3Bの最も近い20%のCueにおいてProbeの平均抑制効果がほぼゼロとなったことはこの解釈と整合する。ただし、同じ区間でもLogit Lensと回答距離には抑制効果が見られた。促進については、近いCueでは基準となる活性化が強く、追加的に増大する余地が小さい可能性がある。これらは観察結果と整合する仮説であるが、具体的な競合機構や天井効果を直接検証したものではない。また、意味的距離は埋め込みに基づく測定値であり、意味的連合の因果的な強さを直接測定するものではない。

検定した区間で系統的な逆転が有意に確認されなかったことは、抑制の減弱と逆説的な活性化を区別する必要性を示す。個別の逆転が生じないことや、他の課題でも平均的な逆転が起こり得ないことを示すものではない。

### 4.2 促進と抑制は対称的な逆操作ではない

第二の主要な発見は、指示が距離と測定指標との関係をどのように変えるかに関わる。促進指示は概してこの相関を弱め、抑制指示は強めた。対応付き非対称性の直接検定では、多くのモデル・指標の組合せで抑制による増強が促進による弱化を上回り、特に3Bで顕著であった。

Neutralを基準に考えると、促進は遠いCueに対する対象概念関連指標をより大きく引き上げることで近いCueとの差を縮小し、抑制は遠いCueでより大きく低下させることでその差を拡大する可能性がある。これは、両指示の効果が距離とともに増大する一方、距離依存性の変調方向が対照的になり得ることを説明する記述的な見方である。効果と距離との相関と、Spearman相関の変化が数学的に同値であるという意味ではない。

重要なのは、この非対称性が実験で用いた指示と測定指標について得られた実証的性質である点である。肯定・否定指示の文言も異なるため、促進と抑制が別個の神経的機構を持つとは本研究のみから断定できない。

### 4.3 モデル規模と層による違い

モデル間比較と層別分析は、二つの中心的発見がどのような条件で顕著になるかを明らかにする。3Bで抑制効果の距離依存性と相関変調の非対称性が強くなったことは、このモデル系列では規模の増大に伴って意味的文脈への感受性が異なることを示唆する。ただし、モデルはアーキテクチャの詳細や学習の結果も異なるため、パラメータ数のみを原因として分離できない。

抑制効果の距離依存性が後半層で顕著になったことは、観察された現象が内部処理段階に依存することを示唆する。Rana（2026）も語彙的抑制の成否に関する後半層の差を報告したが、説明変数はCue–X間距離ではなく基準生成確率であった。両知見は関連するものの、同一機構を示すわけではない。層別読み出しから因果機構の発生箇所を特定することはできない。Probeの校正、読み出し空間の性質、中間表現と出力との関係についてさらに検討が必要である。

### 4.4 先行研究と機械心理学との関係

心理学に着想を得た統制実験は、LLMが人間のような思考を持つことを前提とせず、振る舞いの性質を分析する方法となる。人間の白熊実験は思考抑制に関する研究課題の着想源だが、本研究は同一の心理機構や抑制後の反跳を立証するものではない。Lindsey（2025）とGurneeら（2026）の研究は自然言語指示下での内部概念指標の分析を動機づける。特にGurneeらが報告した指示表現への依存性は、今回の非対称性を異なる促進・抑制指示でも検証する必要性を示唆する。Yaleの研究が概念情報の残存に着目したのに対し、本研究は連続的なCue–X間距離と促進・抑制の直接比較に重点を置く。文脈干渉や基準生成確率に関する研究も否定制約が失敗する理由について相補的な知見を提供する。最終的な新規性の評価には各論文の実験設計と分析の精査が必要である。

### 4.5 限界と今後の課題

本分析は探索的であり、単一の指示調整済みモデル系列、英語Cue、選定された概念ペア、短い回答を求める課題に限定される。共通131ペアは最終層Probe検証によって選定されており、人手監査の未完了とAI生成Cueの使用は選択・測定バイアスをもたらす可能性がある。ProbeやLogit Lensは操作的な読み出しであり、埋め込み距離も意味内容を完全には表さない。内部指標と出力指標の整合性は因果的媒介の証明ではない。概念共有やカテゴリ内の依存性が統計的不確実性に影響する可能性もある。

今後は異なるモデル系列、指示文言、埋め込み手法、独立に構築した刺激集合で二つの中心的発見を再検証することが望まれる。因果介入によって特定の表現や層が非対称性に寄与するかを検討できる。さらに、概念不在条件と明示的な言及回避課題を追加することで、Ramnauth and Scassellatiの概念情報残存の結果との接続をより直接的に調べられる。

## 執筆メモ（本文外）

関連研究の詳細は[introduction.md](introduction.md)・[references.md](references.md)を参照。文献の未確認事項は最終稿で解消する。解釈上の仮説を観察結果と混同しない。
