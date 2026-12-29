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



## B. 新案（2026-12-29の会話案を基に整理）

### 日本語草稿

大規模言語モデル（Large Language Models; LLMs）は、自然言語による指示に従い、生成する内容を柔軟に変化させることができる。しかし、特定の概念について考える、あるいは考えないように指示されたとき、モデル内部の概念表現がどの程度制御されるのか、また、その制御がどのような制約を受けるのかについては、十分に明らかになっていない。

人間の認知においては、特定の概念や思考を意図的に抑制することの困難さが古くから研究されてきた。代表的な研究として、Wegner et al.（1987）による白熊実験が挙げられる。この実験では、白熊について考えないように指示することが、かえって白熊についての思考を生じさせる場合があることが示された。このような現象は、思考抑制の逆説的効果として知られている。

近年では、LLMを心理学実験の対象として捉え、人間の認知研究で用いられてきた実験的手法を適用する研究も行われている。例えば、Binz and Schulz（2023）やHagendorffら（2026）は、心理学的実験を通じてLLMの振る舞いを体系的に理解する方向性を示している。これは人間とLLMが同一の認知機構や主観的経験を持つことを前提としない。さらに、LLMに対する概念の促進・抑制指示が、生成内容だけでなくモデル内部の表現にも影響を与える可能性が報告されている（Emergent Introspective Awareness in Large Language Models, 2025）。

関連研究では、文脈の干渉による概念抑制の困難さや、禁止対象の生成傾向と抑制指示の失敗との関係が検討されている（Mannらの白熊研究、Semantic Gravity Wells; 書誌と本文の確認後に引用を確定）。これらの研究は、概念抑制が指示そのものだけでなく、周囲の文脈やモデル内部の状態にも依存する可能性を示している。しかし、文脈と対象概念との意味的関係が概念制御に与える影響については、なお検討の余地がある。特に、対象概念と文脈との意味的距離を連続的な変数として扱い、概念の促進と抑制の双方を比較することに着目する。

さらに、Ramnauth and Scassellati（2026）は、言及を禁止した概念が出力に現れなくても内部表現から依然として読み出せることを、層別Probe、注意分析および生成回答の意味的関連性から示した。間接的な抑制でも概念情報が残存したことは、語彙的な回避と内部表現の抑制を区別する必要性を示す。一方、同研究の概念不在条件（Absent）は、本研究の概念名を中立的に提示するNeutral条件とは異なる。本研究では対象概念を全3条件で明示したうえで、Cue–X間の連続的な意味的距離と指示効果との関係を検討する。

この知見を踏まえると、概念の出力上の回避と内部表現の制御を区別した上で、概念を促進・抑制する効果がどのような意味的条件によって制約されるかという問いが生じる。

そこで本研究では、対象概念と提示される手がかり（Cue）との意味的距離に着目し、LLMにおける指示による概念制御がどのような意味的制約を受けるのかを明らかにする。

具体的には、対象概念に対する促進指示（Promote）、中立的な提示（Neutral）、抑制指示（Avoid）の3条件を設定する。対象概念との意味的距離が異なるCueを提示し、モデル内部の概念活性化の代理指標（Linear ProbeとLogit Lens）および生成回答の意味内容を比較する。さらに、異なるモデル規模とTransformerの各層を対象とした分析を行い、概念制御の距離依存性がモデル規模や内部処理の段階によってどのように異なるのかを検討する。

本研究の中心的な研究課題は二つである。第一に、概念制御の効果が意味的距離によってどのように制約されるか。第二に、促進と抑制が距離依存性を対称的に変化させるのか、それとも一方の変化がより大きいのか。モデル規模と層別動態は、これらの現象の性質を明らかにする補完的な研究課題とする。以下の4問に具体化する。

- RQ1：対象概念とCueとの意味的距離は、概念の促進・抑制効果とどのように関連するか。
- RQ2：促進指示と抑制指示は、意味的距離と概念活性化・生成回答との関係をどのように変化させ、その変化量は対称的か。
- RQ3：概念制御の距離依存性は、モデル規模によってどのように異なるか。
- RQ4：概念制御の距離依存性は、Transformerのどの層で顕著になるか。

131概念ペアと3規模のQwen2.5-Instructモデルを用いた分析の結果、対象概念から意味的に遠いCueほど、促進・抑制効果が強くなる傾向が観察された。抑制効果の距離依存性は全3モデルの内部指標と、特に1.5B・3Bの回答距離で支持された。また、促進指示は意味的距離との相関を弱め、抑制指示は逆に強める傾向を示し、特に3Bでは両者の非対称性が顕著であった。さらに、層別分析では抑制効果の距離依存性が主にモデルの後半層で現れた。

以上の結果は、LLMにおける概念制御が意味的距離によって制約され、その制約の現れ方が指示の種類、モデル規模、層の深さによって異なる可能性を示唆する。本研究は、指示追従を生成結果だけでなく内部表現の代理測定からも分析し、概念制御の性質と限界について知見を提供する。

### English working version

Large language models (LLMs) can flexibly adapt their generated content to natural-language instructions. Yet the extent to which instructions to think or not think about a concept alter internal representations, and the constraints on such control, remain incompletely understood.

Research on human cognition has long examined the difficulty of intentionally suppressing thoughts. In the white-bear experiments, Wegner et al. (1987) documented paradoxical consequences of thought suppression. This psychological phenomenon provides a motivation for investigating concept control in LLMs, rather than evidence that the same cognitive mechanisms operate in humans and language models.

Recent work has applied psychology-inspired experiments to characterize LLM behavior. Binz and Schulz (2023) and Hagendorff et al. (2026) illustrate a machine-psychology perspective based on controlled behavioral experiments. Unlike human participants, language models also permit direct numerical access to intermediate representations. Linear probes and logit-lens methods offer complementary readouts of those representations. Recent work on introspection has examined instruction-dependent changes in concept-related signals inside LLMs.

Related studies have investigated interference from context and failures of negative constraints. However, the relationship between semantic distance and the effects of both positive and negative concept-control instructions warrants further investigation. In particular, we examine semantic distance as a continuous variable, comparing promotion and suppression within a common experimental design.

Ramnauth and Scassellati (2026) further showed that prohibited concepts can remain decodable from hidden representations despite successful lexical avoidance, including under indirect suppression instructions. Their findings distinguish behavioral avoidance from representational attenuation. Their concept-absent baseline differs from our Neutral condition, which explicitly names the target. Our design instead holds target mention constant across instructions and examines how cue–target semantic distance relates to the magnitude of instruction effects.

This raises a complementary question: what semantic conditions constrain the effects of instructions to promote or suppress a concept, and are those effects symmetric?

We present cues at varying semantic distances from target concepts under three instruction conditions: Promote, Neutral, and Avoid. We measure concept-related internal signals using linear probes and a teacher-forced logit lens, and separately measure the semantic distance between generated responses and the target. We also compare three model sizes and examine layer-wise patterns.

We organize our research around two principal questions: how cue–target semantic distance constrains concept-control effects, and whether promotion and suppression symmetrically modulate distance–readout associations. We directly compare the magnitudes of correlation weakening and strengthening. Comparisons across model sizes and Transformer layers characterize these central phenomena rather than serve as independent primary claims.

Using a common set of 131 concept pairs across three Qwen2.5-Instruct models, we observe a tendency for instruction effects to increase with cue–target distance. Evidence for suppression-related distance dependence is consistent across the internal readouts, with clearer output-level evidence in the 1.5B and 3B models. Promotion tends to weaken the association between semantic distance and the readouts, whereas suppression strengthens it; the asymmetry is particularly pronounced in the 3B model. Layer-wise analyses suggest that suppression-related distance dependence becomes prominent primarily in later layers.

These findings characterize semantic constraints on instruction-based concept control within the models and stimuli studied. They do not establish shared human cognitive mechanisms or causal mediation from internal readouts to generated responses.

## C. 統合方針（本文外）

旧稿の人間との共通点・相違点への素朴な問い、機械心理学、内部表現を観測できるという流れは残す価値がある。新案の研究ギャップとRQ・実測成果を後半に接続する。新規性は文献精査後に確定し、世界初とは断定しない。促進の効果距離相関と条件別相関の弱化は別の推定対象。白熊実験の抑制中の侵入と抑制後の反跳を混同しない。

[旧稿全文](archive/thesis_draft_legacy.md) / [教員メモ](archive/thesis_intro_teacher_memo_20261221.md) / [参考文献候補](references.md)

## D. Yale関連研究との比較（2026-12-29追記・本文外）

Ramnauth, R., & Scassellati, B. (2026). *The Attentional White Bear: Persistent But Attenuated Concept Recoverability in Transformer Language Models*. EMNLP 2026, pp. 36600–36614. https://aclanthology.org/2026.emnlp-main.1609/ ([PDF](https://aclanthology.org/2026.emnlp-main.1609.pdf))。

原論文のTable 1・13、Appendix B/Cを確認。17概念・136文脈・680入力の5条件。Table 13のLlama-3-8BはAbsent .138、Indirect .553、Mention .772（mean pooling、全33 readout、embedding層を含む）。Mistral-7BおよびGemma-7B-ITでも同じ順序。これらは本研究の標準化Probeスコアとは尺度が異なる。直接比較不可。Figure 1の画像取得は失敗したため図の細部は未照合。

研究上の差：Yale研究の中心は言及回避下の概念情報の残存。本研究の中心は対象名を全条件に含めたときの促進・抑制効果の距離依存性、非対称性、モデル規模、層別推移。AbsentとNeutral、MentionとPromote、言及禁止と考えるな指示は同一ではない。Yale研究の出力側は語彙漏洩を除いた意味的類似性も検討するが、本研究の回答距離の主分析はそのような除外に基づくものではない。本研究単独では概念不在条件に対する残存や、注意による因果的機構は証明していない。Yale論文を重要な背景・Discussionの比較対象に位置づける。

## E. 確定した執筆方針（2026-12-29・本文外）

**二本柱：意味的距離依存性と促進・抑制の非対称性。** モデル規模と層別動態は中心的現象の性質を明らかにする補完的分析。非対称性はFの対応差D=S−Wを中核とし、Cの平均効果差は別の推定対象として補強に使う。結果の羅列ではなく、Yale研究の概念情報残存から制御の意味的条件を問う一貫した物語とする。
