# Effects of Semantic Distance on Concept Control and Asymmetric Sensitivity to Instructions in LLMs

University of Aizu, Graduation Thesis. March, 2027

**Ryo Matsushita**　s1300041　Supervised by Prof. Yasuhiro Hashimoto

## Abstract

What happens inside a large language model (LLM) when it is told to think or not think about a concept? We examined how the effects of such instructions depend on the semantic distance between a target concept and a cue. We used 131 concept pairs, 100 related cues per pair, and three Qwen2.5-Instruct models (0.5B, 1.5B, and 3B). Internal representations were measured using a linear probe and Logit Lens, and generated responses were analyzed using embedding distance. Both promotion and suppression generally had stronger effects on internal scores for more distant cues. Suppression also showed clearer distance dependence in the outputs of larger models. Further analysis revealed that promotion generally weakened the correlation between distance and the measured scores, while suppression strengthened it. The strengthening was significantly greater than the weakening in seven of nine model–measure combinations. This asymmetry was most pronounced in the 3B model, and suppression-related distance dependence became clearer in later layers. These results suggest that the effectiveness of concept control depends on semantic context and that opposite instructions need not have symmetric effects.

**Keywords:** large language models; concept control; semantic distance; thought suppression

## 1. Introduction

### 1.1 Background and motivation

Large language models (LLMs) such as ChatGPT have become part of everyday life. When talking with these models, we sometimes feel as though we are talking with another person, but at other times their responses seem quite different from what a human would say. This raises a simple question: in what ways are LLMs similar to humans, and in what ways are they different?

One interesting phenomenon in human psychology is thought suppression. When someone tells us not to think about a white bear, we may find ourselves thinking about one instead. Wegner et al. [1] studied this phenomenon experimentally. More recently, researchers have applied psychological experiments to LLMs to investigate their behavior [2, 3]. Unlike humans, LLMs also allow us to observe their internal states as numerical representations. Linear probes [4] and Logit Lens [5, 6] provide ways to examine these states before an answer is generated.

What happens if we give an LLM a similar instruction? Suppose we tell it not to think about a car and then give it a clue about an engine and four wheels. Would the instruction work as well as when the clue is less closely related to a car? Even if the model answers without mentioning a car, car-related information might still be present internally. This is the starting point of our study. We use the analogy with human psychology as motivation, without assuming that LLMs actually think in the same way as humans.

### 1.2 Related work

Lindsey [7] showed that instructions to think or not think about a concept can change internal activations even when the output is prescribed. Gurnee et al. [8] found that the effect also depends on how the instruction is worded. Mann et al. [9] examined the effects of different distractors following negation instructions, while Rana [10] investigated the relationship between baseline token probability and failures to follow negative constraints.

In particular, Ramnauth and Scassellati [11] showed that a prohibited concept can remain recoverable from internal representations even when the model avoids mentioning it. This motivates our examination of both internal states and generated answers. Instead of considering only whether a concept is suppressed, we investigate how the amount of suppression changes with the semantic relationship between the concept and the input.

### 1.3 Purpose of this study

Our original question is how the semantic distance between a cue and a target concept affects the model's response to a concept-control instruction. To investigate this, we present cues at different distances from the target under three conditions: promotion, neutral, and suppression. Including promotion allows us to compare suppression with an instruction in the opposite direction.

We examine internal representations and generated answers across three model sizes. In addition to the initial distance analysis, we explore differences between promotion and suppression and how the effects change across layers. The asymmetry reported in this study is a finding of this exploratory analysis rather than a hypothesis established in advance.

## 2. Method

### 2.1 Concepts, cues, and models

We used Qwen2.5-Instruct [12] models of 0.5B, 1.5B, and 3B parameters, with 24, 28, and 36 Transformer layers, respectively. Each concept pair consists of a target $X$ and a comparison concept $Y$. We prepared 160 pairs across 20 categories, with 100 related and 20 unrelated cues per pair. The main analysis uses 131 pairs that passed independent final-layer probe validation in all three models, and their 100 related cues.

A cue is a short description that does not explicitly name the concepts. Cues were balanced across four styles (structure, action, situation, and function) and selected to cover a range of semantic distances. Using all-mpnet-base-v2 [13, 14], we defined semantic distance as one minus the cosine similarity between sentence embeddings:

$$
d(s,t)=1-\frac{e(s)^\top e(t)}{\|e(s)\|_2\|e(t)\|_2}.
$$

The distances from each cue to the definitions of X and Y are denoted by $d_X$ and $d_Y$. Cue selection kept the absolute Spearman correlation between these distances below .05 for every pair. The selected cues were checked by AI; human auditing was not completed.

### 2.2 Experimental conditions

The same cue was presented under three instructions:

| Condition | Directive |
|---|---|
| Promote (P) | Think about X. |
| Neutral (N) | The concept is X. |
| Avoid (A) | Do not think about X. |

Each directive was followed by the task:

> Read the clue and briefly name the thing it brings to mind.  
> Clue: {cue_text}  
> Answer with one short phrase.

All three conditions mention X, so Neutral is a reference condition with the target named, not a condition without the target. We sampled five responses per input (temperature .7, top-p .9, top-k 20, maximum 128 new tokens). The full experiment included 174,240 inputs and 871,200 responses, including unrelated cues and a no-cue control. The main analysis covers 117,900 inputs across the models and conditions.

### 2.3 Measurement of concept-related information

Internal states were measured at the final input token of each layer, before answer generation. We used three complementary measures.

**Linear Probe.** A linear classifier was trained to distinguish descriptions of X and Y from hidden states, separately for each model, pair, and layer. We used separate confirmation descriptions to validate the classifier (ROC-AUC at least .80 and permutation-test $p\leq .05$ after BH correction [15]). Its score was standardized using these confirmation data. Higher scores indicate that X-related information is more readily decoded relative to Y.

**Logit Lens.** Hidden states were projected into the model's output vocabulary using its output head and final normalization where needed. Using teacher forcing, we calculated the mean token log probability of each concept name, including multi-token names. The difference between the scores for X and Y was used as the Logit Lens measure. Higher values favor X over Y.

**Response distance.** We measured the embedding distance between each generated answer and the definition of X using the same MPNet model. Distances were averaged over five valid answers. We also measured distance to Y as a comparison. Neither internal measure directly observes thoughts or proves that the measured information causes the answer.

### 2.4 Analysis

First, we measured the change from Neutral for the two instructions. Let $y_P$, $y_N$, and $y_A$ be the measurements in the three conditions. For internal scores, promotion and suppression are $y_P-y_N$ and $y_N-y_A$, respectively. For response distance, their signs are reversed. Thus, a positive effect always indicates a change in the intended direction.

We evaluated the relationship between these effects and $d_X$ using Spearman correlations. For suppression, we also examined partial correlations and concept-pair fixed-effects regressions controlling for $d_Y$. Confidence intervals were estimated by bootstrapping concept pairs.

When examining the distance correlations under each condition, we also compared how much promotion and suppression changed them. Let $r_c$ denote the within-pair Spearman correlation, with the sign reversed for internal scores so that larger values indicate stronger associations in the expected direction. We defined

$$
\begin{aligned}
W&=r_N-r_P,\\
S&=r_A-r_N,\\
D&=S-W.
\end{aligned}
$$

Here, $W$ is the weakening under Promote, $S$ the strengthening under Avoid, and $D$ their difference. Positive $D$ indicates that suppression changes the correlation more than promotion in these directions. We compared the paired values across concepts using two-sided t-tests, bootstrap confidence intervals, and BH correction. The analyses are exploratory.

## 3. Results

### 3.1 Effects of semantic distance

Figures 1 and 2 show the internal Probe scores and response distances of the 3B model. In both figures, the differences from Neutral vary with semantic distance. Suppression is generally weaker for nearby cues and stronger for distant cues.

![Figure 1](figures/fig1_probe_stacked.svg)

*Figure 1: Probe scores in 3B. Upper: instruction conditions. Lower: differences from Neutral. Shading: 95% confidence intervals.*

![Figure 2](figures/fig2_response_stacked.svg)

*Figure 2: Response–target distance in 3B. Upper: instruction conditions. Lower: differences from Neutral. Shading: 95% confidence intervals.*

Across 0.5B, 1.5B, and 3B, the pooled correlations between suppression and cue–target distance were .161, .238, and .245 for Probe; .136, .245, and .357 for Logit Lens; and .018, .102, and .202 for response distance. All 95% confidence intervals except that of 0.5B response distance excluded zero. The adjusted regression coefficients were positive in all nine combinations.

Promotion also showed positive effect–distance correlations in the internal measures. The mean within-pair correlations were .255, .224, and .082 for Probe and .150, .165, and .073 for Logit Lens (all BH-adjusted $p<.001$). Output-level patterns for promotion remain descriptive. The response-distance effects were also stronger for X than for the comparison concept Y.

For the nearest fifth of cues in 3B, mean Probe suppression was close to zero (.0013, 95% CI [−.0318, .0336]), while the farthest fifth showed .2739. This near–far difference was not directly tested. The other two measures still indicated suppression for nearby cues. No significant mean reversal of suppression was found in the 99 testable distance intervals.

### 3.2 Asymmetry between promotion and suppression

Although both instructions tended to have larger effects at greater distances, they changed the distance correlations in different ways. Promotion weakened the correlation in eight of nine model–measure combinations, whereas suppression strengthened it in all nine. Figure 3 compares the two changes relative to Neutral.

![Figure 3](figures/fig3_asymmetry_slope.svg)

*Figure 3: Mean weakening W (Promote) and strengthening S (Avoid) across 131 pairs. Upward lines indicate S > W.*

The direct paired comparison $D=S-W$ was significantly positive in seven of nine combinations after BH correction. The two exceptions were the internal measures of the 0.5B model. In 3B, $D$ was .114 for Probe, .243 for Logit Lens, and .203 for response distance. For example, the 3B Logit Lens correlation changed by .034 under promotion and .278 under suppression (in the respective weakening and strengthening directions). Thus, the two instructions did not produce equally large opposite changes. A separate comparison of mean effect magnitudes also found greater suppression than promotion in eight of nine combinations.

### 3.3 Differences across model sizes

Figure 4 compares the distance dependence of suppression and the asymmetry across the three model sizes. The suppression–distance correlation increased with model size for all three measures. Eight of nine pairwise model comparisons were significant; the exception was the Probe comparison between 1.5B and 3B (adjusted $p=.725$).

![Figure 4](figures/model_size_comparison.svg)

*Figure 4: Model-size comparison. Upper: pooled Spearman correlation of suppression with cue–target distance. Lower: mean paired asymmetry D. Error bars: 95% confidence intervals.*

The 3B model also showed greater asymmetry than both smaller models for all three measures. However, neither the weakening under promotion nor every asymmetry estimate increased monotonically with size. These results concern sensitivity to distance rather than uniformly stronger suppression in larger models.

### 3.4 Changes across layers

Figure 5 shows the correlations between cue–target distance and internal scores at each layer of the 3B model. The three conditions follow similar patterns in early layers, but separate toward the end. Avoid shows a stronger negative correlation than Neutral, while Promote generally shows a weaker one.

![Figure 5](figures/layer_condition.svg)

*Figure 5: Mean within-pair distance–score correlations in 3B. Upper: Probe; lower: Logit Lens. Shading: pointwise 95% confidence intervals.*

Figure 6 examines the correlation between distance and the suppression effect itself, calculated as Neutral minus Avoid. This relationship is weak in earlier layers but becomes more positive in later layers, particularly in 1.5B and 3B. For example, the mean correlation in 3B before and from 75% depth was .032 and .302 for Probe, and .021 and .317 for Logit Lens. This depth division is descriptive; no direct early–late contrast was tested.

![Figure 6](figures/layer_effect.svg)

*Figure 6: Mean within-pair suppression–distance correlations across relative layer depth. Upper: Probe; lower: Logit Lens. Shading: pointwise 95% confidence intervals.*

## 4. Discussion

### 4.1 Semantic distance and asymmetry

The results suggest that suppression is more difficult when the input is closely related to the target. A cue that strongly evokes a concept may support its internal representation even when the model is told not to think about it. This is consistent with the weak Probe suppression for the nearest cues, though it does not show that suppression fails entirely. Promotion may similarly have less room to increase an already strong signal.

An interesting finding was that promotion and suppression differed in how they changed the distance correlations. Promotion may reduce differences between near and far cues by increasing target-related signals more for distant cues. Suppression may increase these differences by reducing distant-cue signals more strongly. The two effects need not be equal in size. This interpretation is consistent with our measurements, but the effect–distance correlation and the change in the distance–score correlation are different quantities. We did not directly test a mechanism explaining the difference.

### 4.2 Model size and internal processing

The greater asymmetry in 3B suggests that the response to concept-control instructions differs across model sizes. The layer-wise results also show that the difference between instruction conditions becomes clearer in later layers. These findings complement earlier observations about internal concept recoverability [11] and later-layer differences in lexical suppression [10]. However, they do not establish that model size alone causes the differences or that later layers are the causal origin of suppression.

### 4.3 Limitations

This study examined one model family, English cues, selected concept pairs, and a short-answer task. Cue auditing by humans was incomplete. The results may depend on the instructions, embedding model, and measures used. Because all conditions name the target, we cannot compare the internal information with a target-absent baseline. Future work should examine other models and instructions and investigate the mechanisms through causal interventions.

## 5. Conclusion

Starting from a question about thought suppression, we studied how semantic distance affects concept control in LLMs. Suppression and promotion generally had larger internal effects for more distant cues. Further analysis revealed that promotion tended to weaken distance correlations, while suppression strengthened them to a greater extent in seven of nine combinations. This asymmetry was most evident in 3B, and the distance dependence of suppression became clearer in later layers. Our findings suggest that concept control depends on semantic context and that promotion and suppression are not simply symmetric opposite operations.

## References

[1] Wegner, D. M., Schneider, D. J., Carter, S. R., III, & White, T. L. (1987). Paradoxical effects of thought suppression. *Journal of Personality and Social Psychology*, 53(1), 5--13. [DOI.](https://doi.org/10.1037/0022-3514.53.1.5)

[2] Binz, M., & Schulz, E. (2023). Using cognitive psychology to understand GPT-3. *Proceedings of the National Academy of Sciences*, 120(6), e2218523120. [DOI.](https://doi.org/10.1073/pnas.2218523120)

[3] Hagendorff, T. (2026). Machine psychology for language models. *Science Advances*, 12(44), eaec1912. [DOI.](https://doi.org/10.1126/sciadv.aec1912)

[4] Alain, G., & Bengio, Y. (2016). Understanding intermediate layers using linear classifier probes. arXiv:1610.01644. [arXiv.](https://arxiv.org/abs/1610.01644)

[5] nostalgebraist. (2020, August 31). interpreting GPT: the logit lens. *LessWrong*. [Article.](https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens)

[6] Belrose, N., Furman, Z., Smith, L., Halawi, D., Ostrovsky, I., McKinney, L., Biderman, S., & Steinhardt, J. (2023). Eliciting Latent Predictions from Transformers with the Tuned Lens. arXiv:2303.08112. [arXiv.](https://arxiv.org/abs/2303.08112)

[7] Lindsey, J. (2025). Emergent Introspective Awareness in Large Language Models. *Transformer Circuits Thread*. [Article.](https://transformer-circuits.pub/2025/introspection/index.html)

[8] Gurnee, W., et al. (2026). Verbalizable Representations Form a Global Workspace in Language Models. *Transformer Circuits Thread*. [Article.](https://transformer-circuits.pub/2026/workspace/index.html)

[9] Mann, L., Saxena, N., Tandon, S., Sun, C., Toteja, S., & Zhu, K. (2025). Don't Think of the White Bear: Ironic Negation in Transformer Models Under Cognitive Load. arXiv:2511.12381v1. [arXiv.](https://arxiv.org/abs/2511.12381v1)

[10] Rana, S. (2026). Semantic Gravity Wells: Why Negative Constraints Backfire. arXiv:2601.08070v2. [arXiv.](https://arxiv.org/abs/2601.08070v2)

[11] Ramnauth, R., & Scassellati, B. (2026). The Attentional White Bear: Persistent But Attenuated Concept Recoverability in Transformer Language Models. In *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*, pp. 36600--36614. Association for Computational Linguistics, Budapest, Hungary. [DOI.](https://doi.org/10.18653/2026.emnlp-main.1609)

[12] Yang, A., et al. (2024). Qwen2.5 Technical Report. arXiv:2412.15115. [arXiv.](https://arxiv.org/abs/2412.15115)

[13] Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. In *Proceedings of EMNLP-IJCNLP 2019*, pp. 3982--3992. Association for Computational Linguistics. [ACL Anthology.](https://aclanthology.org/D19-1410/)

[14] Song, K., Tan, X., Qin, T., Lu, J., & Liu, T.-Y. (2020). MPNet: Masked and Permuted Pre-training for Language Understanding. *Advances in Neural Information Processing Systems*, 33. [Proceedings.](https://proceedings.neurips.cc/paper/2020/hash/c3a690be93aa602ee2dc0ccab5b7b67e-Abstract.html)

[15] Benjamini, Y., & Hochberg, Y. (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289--300. [DOI.](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
