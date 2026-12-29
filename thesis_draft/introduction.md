# Introduction — 比較・統合用草稿

2026-12-29。旧稿は原文を保持し、新案と併記する。旧稿の計画値は現在の実験結果ではない。最終稿は英語を想定し、日本語訳を推敲用に残す。

## A. 旧稿（2026-12-21教員メモ反映済み・原文）

## 1. Introduction

In recent years, large language models (LLMs) such as ChatGPT have become widely used, and interacting with AI has become part of everyday life. When conversing with an LLM, we sometimes feel as though we are talking to another person, while at other times its responses seem to reflect a way of thinking quite different from our own. Such experiences raise a simple question: in what ways are LLMs similar to humans, and in what ways are they different?

Recent studies have applied psychological experiments originally designed for humans to investigate the behavior and characteristics of LLMs. For example, Binz and Schulz [1] applied cognitive psychology experiments to GPT-3 to examine its similarities to and differences from human behavior. Hagendorff et al. [2] articulate a *machine psychology* approach in which LLMs are studied through controlled, psychology-inspired behavioral experiments rather than performance scores alone. Such experiments can treat a model as an experimental participant in a methodological sense, without assuming that its cognitive mechanisms or subjective experiences are the same as those of humans. This perspective motivates the use of carefully varied instructions and stimuli to characterize systematic patterns in model behavior.

LLMs have another particularly interesting feature: their internal states during information processing can be directly obtained as numerical representations. Methods such as linear probes [3] and the logit lens [4, 5] allow researchers to examine different aspects of the information represented across model layers. By combining these methods with psychology-inspired experiments, we may be able to investigate similarities and differences between LLMs and humans not only through their observable responses, but also through the internal states of LLMs before a response is generated.

In this study, we focus on thought suppression, an intriguing phenomenon in human psychology. For example, when told not to think about a white bear, we may find ourselves thinking about one instead. This phenomenon has been studied experimentally by Wegner et al. [6].

What, then, happens inside an LLM when it is given a similar instruction? If the model is subsequently presented with information related to the concept it has been instructed to avoid, how does the strength of that relationship affect its internal representations?

To investigate these questions, we instruct an LLM not to think about a particular concept and then present cues at varying semantic distances from that concept. Using concept probes and the logit lens, we examine internal representations across layers and investigate the relationships between semantic distance, internal measurements, and the generated output. Through this study, we aim to deepen our understanding of information processing in LLMs, taking a phenomenon in human psychology as a starting point.

### 日本語訳

近年、ChatGPTをはじめとする大規模言語モデル（LLM）が普及し、私たちの日常生活の中でもAIと会話する機会が増えている。LLMと会話していると、まるで人間と話しているかのように感じることがある一方で、人間とは異なる考え方をしているように感じる場面もある。このような経験から、LLMと人間はどのような点で似ており、どのような点で異なるのか、という疑問が生まれる。

実際に、近年では人間を対象としてきた心理学的な実験をLLMに適用し、その振る舞いや特性を調べる研究が行われている。Binz and Schulz [1] は、認知心理学の実験をGPT-3に適用し、人間との共通点や相違点を調べた。さらに、Hagendorffら [2] は、単にベンチマークの性能を測るだけでなく、心理学に着想を得た統制された行動実験によってLLMの特徴を調べる「機械心理学（Machine Psychology）」という方向性を示している。この考え方では、方法論上LLMを実験参加者に相当する研究対象として扱うことができるが、そのことは人間とLLMが同じ認知機構や主観的経験を持つと仮定するものではない。指示や刺激を体系的に変え、その条件に応じたモデルの振る舞いを調べる点が重要である。

一方で、LLMには、人間とは異なる興味深い特徴がある。それは、情報処理の途中にある内部状態を数値として取得できることである。近年では、Linear Probe [3] やLogit Lens [4, 5] などの手法を用いることで、モデルの各層にどのような情報が表現されているのかを分析できるようになっている。これらの手法を心理学的な実験と組み合わせることで、最終的な回答だけでなく、その回答が生成される前の内部状態からも、LLMと人間の違いについて考えることができるのではないだろうか。

本研究では、人間の心理における興味深い現象の一つである思考抑制に着目した。例えば、「白クマについて考えないでください」と言われると、かえって白クマを思い浮かべてしまうことがある。このような現象は、Wegnerら [6] によって心理学的に研究されてきた。

では、LLMに対して同じような指示を与えた場合、その内部では何が起こるのだろうか。また、抑制しようとする対象に関連する情報を与えた場合、その関連性の強さによって内部表現はどのように変化するのだろうか。

そこで本研究では、LLMに対して特定の概念について考えないよう指示した上で、その概念との意味的距離が異なる手がかりを与える実験を行う。Concept ProbeとLogit Lensを用いて各層の内部表現を分析し、意味的距離と内部表現、さらに最終的な出力との関係を調べる。これを通じて、人間の心理現象を一つの着想源としながら、LLMにおける情報処理の特性について理解を深めることを目指す。



## B. 現行推敲稿（2026-12-29）

### English

Large language models (LLMs) can adapt their responses to instructions, but successful control of generated text does not necessarily imply corresponding control of internal representations. Instructions to think or not think about a concept provide a simple setting in which to examine this distinction. In particular, the semantic relationship between the instructed concept and subsequent input may constrain the effects of such instructions.

A related question has long been studied in cognitive psychology. Wegner et al. (1987) investigated the difficulty of suppressing thoughts about a white bear and documented paradoxical consequences of thought suppression. Psychology-inspired experiments have subsequently been used to characterize the behavior of LLMs (Binz and Schulz, 2023; Hagendorff, 2026). Unlike human participants, LLMs allow direct numerical access to intermediate hidden states. Linear probes and logit-lens methods provide complementary ways to examine concept-related information in these states (Alain and Bengio, 2016; nostalgebraist, 2020; Belrose et al., 2023). This perspective motivates controlled experiments without assuming that language models and humans share cognitive mechanisms or subjective experiences.

Several recent studies have examined instruction-based control of internal representations. Lindsey (2025) reported that instructions to think or not think about a concept can modulate concept-related activations even in a task with prescribed output. Gurnee et al. (2026) used a Jacobian lens to investigate verbalizable representations and found that modulation depends on instruction wording: explicitly forbidding a thought can be less effective than framing the concept as irrelevant. Their comparison with a mere-mention condition is particularly relevant to the neutral baseline used here.

Other work has investigated contextual interference and negative constraints. Mann et al. (2025) varied distractor type and length following negation instructions and reported greater rebound with semantic or longer distractors. Rana (2026) quantified the baseline probability of producing a prohibited word and related it to constraint violations, identifying a late-layer divergence between successful and failed suppression. These findings motivate a quantitative analysis of contextual constraints on concept control. Baseline token probability, distractor type and length, and cue–concept embedding distance are nevertheless distinct explanatory variables.

Most directly, Ramnauth and Scassellati (2026) showed that prohibited concepts remain recoverable from hidden representations and can influence the semantic content of generated text despite successful lexical avoidance. Their results demonstrate why behavioral avoidance and representational attenuation must be distinguished. This raises a complementary question: under what semantic conditions do instructions succeed in promoting or suppressing a concept, and are the two effects symmetric? Their concept-absent condition differs from our Neutral condition, in which the target is explicitly named. Our aim is not to establish whether target information survives relative to an absent baseline, but to quantify changes relative to a shared target-naming baseline.

We therefore present cues at varying continuous semantic distances from a target concept under three instruction conditions: Promote, Neutral, and Avoid. The target is named in every condition, and the same cue is presented across conditions. We assess target-related internal signals using linear probes and a teacher-forced logit lens and measure the semantic distance between generated responses and the target. A comparison concept provides a control for target selectivity.

Our analysis is organized around two principal research questions:

1. **Semantic distance dependence:** How do promotion and suppression effects vary with cue–target semantic distance?
2. **Promotion–suppression asymmetry:** How do the two instructions change the rank association between distance and concept-related measurements, and do these changes have equal magnitudes in opposite directions?

We additionally compare model sizes and Transformer layers to characterize these phenomena. Using 131 common concept pairs across three Qwen2.5-Instruct models, we find that suppression effects generally increase with cue–target distance, with consistent evidence from internal measures and clearer output-level evidence in the larger models. Promotion also shows significant positive mean within-pair effect–distance correlations for all six final-layer internal-measure combinations. Crucially, promotion generally weakens distance–measurement associations, whereas suppression strengthens them; the strengthening exceeds the weakening in seven of nine model–measure combinations. This asymmetry is most pronounced in the 3B model, and suppression-related distance dependence is particularly evident in later layers.

The contribution of this study is a matched, continuous-distance analysis of instruction-based concept control together with a direct statistical comparison of promotion and suppression. Model-size and layer-wise results characterize the two central findings rather than establish a universal scaling law or identify a causal internal mechanism. The analysis is exploratory, and its conclusions concern the models, stimuli, and measurements examined.

### 日本語訳

大規模言語モデル（LLM）は指示に応じて回答を変化させることができるが、生成内容を制御できることは、内部表現も同様に制御できることを必ずしも意味しない。特定の概念について考える、あるいは考えないように指示する課題は、この違いを検討するための単純な実験設定となる。特に、指示の対象概念とその後に提示される入力との意味的関係は、指示の効果を制約する可能性がある。

関連する問いは、認知心理学において古くから研究されてきた。Wegnerら（1987）は白熊についての思考を抑制することの困難さを調べ、思考抑制の逆説的な結果を報告した。近年では、心理学に着想を得た実験によってLLMの振る舞いを分析する研究が行われている（Binz and Schulz, 2023; Hagendorff, 2026）。人間を対象とする実験とは異なり、LLMでは中間層の隠れ状態を直接数値として取得できる。Linear ProbeとLogit Lensは、これらの状態に含まれる概念関連情報を相補的に調べる手法である（Alain and Bengio, 2016; nostalgebraist, 2020; Belrose et al., 2023）。この視点は、人間とLLMが同じ認知機構や主観的経験を持つことを前提とせず、統制実験を行う動機となる。

近年の研究では、指示による内部表現の制御が検討されている。Lindsey（2025）は、出力内容が指定された課題でも、特定概念について考える、あるいは考えないよう求める指示が概念関連の活性化を変化させ得ることを報告した。Gurneeら（2026）はJacobian Lensを用いて言語化可能な表現を調べ、その制御効果が指示の表現に依存することを示した。思考を明示的に禁止するよりも、対象を課題と無関係なものとして提示する方が抑制に有効な場合があった。概念名を単に提示する条件との比較は、本研究の中立条件と特に関連する。

また、文脈干渉や否定制約についても研究されている。Mannら（2025）は否定指示後の妨害刺激の種類と長さを操作し、意味的な妨害刺激や長い刺激で反跳が強まることを報告した。Rana（2026）は禁止単語の基準生成確率と制約違反との関連を定量化し、抑制の成否に伴う差が後半層で現れることを示した。これらの知見は、概念制御を制約する文脈の性質を定量的に調べる動機となる。ただし、基準生成確率、妨害刺激の種類・長さ、Cueと概念との埋め込み距離は異なる説明変数である。

本研究と特に関連するRamnauth and Scassellati（2026）は、禁止概念への明示的な言及を回避できた場合でも、その概念の情報は内部表現から読み出し可能であり、生成内容にも意味的な影響が残り得ることを示した。この結果は、出力上の回避と内部表現の減弱を区別する必要性を示している。ここから、概念の促進・抑制効果はどのような意味的条件によって制約されるのか、また両者の効果は対称的なのか、という問いが生じる。同研究の概念不在条件は、対象概念を明示する本研究のNeutral条件とは異なる。本研究の目的は、概念不在条件に比べて情報が残存するかを検証することではなく、対象概念を提示する共通の基準に対する変化を定量化することである。

そこで本研究では、対象概念との連続的な意味的距離が異なるCueを、促進（Promote）、中立（Neutral）、抑制（Avoid）の3条件で提示する。全条件で対象概念名を明示し、同一Cueを用いる。Linear ProbeとTeacher Forcingを用いたLogit Lensによって内部の概念関連指標を測定するとともに、生成回答と対象概念との意味的距離を測定する。比較概念を設け、対象概念への効果の選択性も調べる。

本研究の中心的な研究課題は以下の二つである。

1. **意味的距離依存性：** 促進・抑制効果は、Cueと対象概念との意味的距離に応じてどのように変化するか。
2. **促進・抑制の非対称性：** 両指示は距離と概念関連指標との順位相関をどのように変化させるか。また、その変化は逆方向に等しい大きさを持つか。

さらに、モデル規模とTransformer層による違いを分析し、これらの現象の性質を明らかにする。3規模のQwen2.5-Instructに共通する131概念ペアを分析した結果、抑制効果は概してCue–対象概念間距離とともに増大し、内部指標では一貫した支持が得られ、出力では規模の大きいモデルでより明瞭な支持が得られた。促進効果についても最終層の内部指標全6組で、効果と距離とのペア内相関の平均が有意に正であった。重要な点として、促進は概して距離と測定値との相関を弱め、抑制は強めた。9組中7組で抑制による相関増強が促進による弱化を上回った。この非対称性は3Bモデルで最も顕著であり、抑制効果の距離依存性は特に後半層で顕著になった。

本研究の貢献は、同一Cueを対応させた連続的意味距離に基づく概念制御の分析と、促進・抑制の直接的な統計比較にある。モデル規模と層別の結果は二つの中心的発見を特徴づけるものであり、普遍的なスケーリング則や内部の因果機構を確立するものではない。本分析は探索的であり、結論は対象としたモデル、刺激、測定指標の範囲に限られる。

## C. 統合方針（本文外）

旧稿の人間との共通点・相違点への素朴な問い、機械心理学、内部表現を観測できるという流れは残す価値がある。新案の研究ギャップとRQ・実測成果を後半に接続する。新規性は文献精査後に確定し、世界初とは断定しない。促進の効果距離相関と条件別相関の弱化は別の推定対象。白熊実験の抑制中の侵入と抑制後の反跳を混同しない。

[旧稿全文](archive/thesis_draft_legacy.md) / [教員メモ](archive/thesis_intro_teacher_memo_20261221.md) / [参考文献候補](references.md)

## D. Yale関連研究との比較（2026-12-29追記・本文外）

Ramnauth, R., & Scassellati, B. (2026). *The Attentional White Bear: Persistent But Attenuated Concept Recoverability in Transformer Language Models*. EMNLP 2026, pp. 36600–36614. https://aclanthology.org/2026.emnlp-main.1609/ ([PDF](https://aclanthology.org/2026.emnlp-main.1609.pdf))。

原論文のTable 1・13、Appendix B/Cを確認。17概念・136文脈・680入力の5条件。Table 13のLlama-3-8BはAbsent .138、Indirect .553、Mention .772（mean pooling、全33 readout、embedding層を含む）。Mistral-7BおよびGemma-7B-ITでも同じ順序。これらは本研究の標準化Probeスコアとは尺度が異なる。直接比較不可。Figure 1の画像取得は失敗したため図の細部は未照合。

研究上の差：Yale研究の中心は言及回避下の概念情報の残存。本研究の中心は対象名を全条件に含めたときの促進・抑制効果の距離依存性、非対称性、モデル規模、層別推移。AbsentとNeutral、MentionとPromote、言及禁止と考えるな指示は同一ではない。Yale研究の出力側は語彙漏洩を除いた意味的類似性も検討するが、本研究の回答距離の主分析はそのような除外に基づくものではない。本研究単独では概念不在条件に対する残存や、注意による因果的機構は証明していない。Yale論文を重要な背景・Discussionの比較対象に位置づける。

## E. 確定した執筆方針（2026-12-29・本文外）

**二本柱：意味的距離依存性と促進・抑制の非対称性。** モデル規模と層別動態は中心的現象の性質を明らかにする補完的分析。非対称性はFの対応差D=S−Wを中核とし、Cの平均効果差は別の推定対象として補強に使う。結果の羅列ではなく、Yale研究の概念情報残存から制御の意味的条件を問う一貫した物語とする。
