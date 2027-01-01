# Graded and Asymmetric Contextual Sensitivity in LLM Concept Control

## Abstract

We investigate whether large language models exhibit graded and asymmetric responses to opposing concept-control instructions as the semantic distance of contextual cues changes. Across 131 concept pairs and three Qwen2.5-Instruct models, suppression effects generally increased with distance; suppression strengthened distance–score correlations more than promotion weakened them in seven of nine model–measure combinations. We propose this controlled paradigm as a complementary methodological case for studying context-sensitive response profiles. It does not test approximative expressions or human judgments directly.

## 1. Motivation: graded contextual sensitivity

Scalar accounts of *almost* relate its interpretation to nearby alternatives on an ordered scale [12]. Approximative meaning raises a methodological problem for language-model evaluation: an adequate characterization of behavior may require a response profile over graded contexts rather than a single categorical judgment. We investigate a complementary phenomenon, concept control: what happens when a model is told to think, or not think, about a concept while a cue evokes that concept to varying degrees?

The motivation comes from human thought suppression [1] and the use of psychological experimental paradigms to examine language models [2]. Recent work suggests that instructed avoidance need not eliminate recoverable internal concept information [11]. We do not assume that linguistic distance is a degree of truth, that a target is a pragmatic threshold, or that models experience thoughts. Instead, we operationalize a continuous contextual variable and compare two opposing instructions against a common reference.

The questions are: (i) Does instruction efficacy vary systematically along a semantic continuum? (ii) Does promotion weaken contextual differentiation to the same extent that suppression strengthens it? (iii) Do internal and output measures exhibit related patterns across model sizes? The latter comparisons, including asymmetry, are exploratory. The relevance to approximatives is methodological: a graded, controlled design may help develop evaluations for contextual sensitivity and asymmetric response profiles.

## 2. Design and measures

We evaluated Qwen2.5-Instruct 0.5B, 1.5B and 3B [6]. The primary set comprised 131 target–comparison concept pairs that passed independent final-layer probe validation in all three models, from 160 initial pairs across 20 categories. Each pair had 100 related English cues selected across four styles and ten distance bins; cues did not explicitly mention either concept. Cues were quality-audited with OpenAI `gpt-6-luna` (medium reasoning, five cues per audit request); human auditing was incomplete.

Semantic distance $d_X$ is one minus cosine similarity between all-mpnet-base-v2 embeddings [7, 8] of a cue and the target definition. Selection constrained the absolute within-pair Spearman correlation with comparison-concept distance $d_Y$ to at most .05. For illustration, with target *sofa* and comparison *lamp*, “Shared upholstered seating helps make living rooms useful for conversation and relaxation” has $d_X=.348$ and $d_Y=.915$, while “A sleepy toddler curled beneath a quilt after playing in the garden” has $d_X=.956$ and $d_Y=.915$. The distances are model-based, not human similarity judgments.

Each cue is presented unchanged under three directives: Promote (“Think about X.”), Neutral (“The concept is X.”), and Avoid (“Do not think about X.”). The model then names the thing evoked by the clue in one short phrase. All directives mention X. The primary design contains 117,900 inputs and up to 589,500 sampled responses (five fixed seeds per input; temperature .7, top-p .9, top-k 20). The design separates the cue from the control instruction without assuming that the directive changes its semantic distance.

We analyze three measures: a standardized linear X-versus-Y probe [3], a Logit Lens difference in concept-name token log probabilities [4, 5], and the average embedding distance between the generated responses and X (five valid responses required). The first two use the final input token before generation; they measure recoverability or vocabulary preference rather than subjective experience. Probes passed independent confirmation with AUC at least .80 and BH-adjusted $p\leq .05$ using 9,999 permutations [9].

Define promotion and suppression effects on internal scores as $y_P-y_N$ and $y_N-y_A$ (reverse signs for response distance). We assess their Spearman correlations with $d_X$, using pair-cluster bootstrap intervals for pooled correlations. For a separate measure of response-profile modulation, let $r_c$ be the within-pair correlation of distance with the score in condition $c$, sign-reversed for internal scores:

$$W=r_N-r_P,\qquad S=r_A-r_N,\qquad D=S-W.$$

A positive $D$ means that suppression strengthens the distance association more than promotion weakens it. It is not a comparison of raw scores or evidence of a specific pragmatic mechanism. Paired tests across concept pairs and 10,000 pair bootstrap resamples quantify asymmetry, with BH adjustment across 45 modulation tests. We also adjust suppression–distance analyses for $d_Y$ using partial correlations and pair fixed effects.

## 3. Findings

**Graded sensitivity.** Pooled suppression–distance correlations increase with model size across all measures (Table 1): Probe .161/.238/.245, Logit Lens .136/.245/.357, and response distance .018/.102/.202 (0.5B/1.5B/3B). Pair-cluster 95% intervals exclude zero in eight of nine combinations, except 0.5B response distance. Adjusted regression coefficients are positive in all nine. Internal promotion is also positively associated with distance in all six combinations (mean within-pair correlations .073–.255, BH-adjusted $p<.001$); output promotion remains descriptive. Figure 1 illustrates the three conditions across the observed cue–target distance range in 3B. Avoid generally diverges from Neutral more strongly than Promote does in both Probe scores and response distance, motivating the direct comparison in Figure 2. This descriptive pattern indicates graded contextual sensitivity rather than a binary compliance threshold. In a complementary within-pair quintile analysis, mean Probe suppression was .0013 (95% CI [−.0318, .0336]) in the nearest fifth and .2739 in the farthest fifth. The near–far difference was not directly tested and does not imply complete failure of avoidance near the target.

![Figure 1. Distance-dependent concept control in Qwen2.5-Instruct 3B. (a) Probe score and (b) response–target distance under Promote, Neutral and Avoid. Lines and shaded uncertainty bands are retained from the original empirical plots. Lower Probe scores and greater response distance indicate weaker target association. The panels use different scales.](figures/continuous_conditions.svg)

**Asymmetry.** Promotion weakens distance–score correlations in eight of nine combinations, whereas suppression strengthens them in all nine. The paired comparison $D$ is significantly positive after BH correction in seven combinations, with both 0.5B internal measures as exceptions. In 3B, $D$ is .114 (95% CI [.093, .134]) for Probe, .243 [.211, .276] for Logit Lens, and .203 [.165, .242] for response distance (Figure 2). For 3B Logit Lens, mean weakening is approximately .034 while strengthening is .278. The 3B model has the largest asymmetry in all measures, although response asymmetry is not monotonic across sizes. These observations suggest that opposite instructions need not be mirror images along a contextual continuum.

![Figure 2. Mean within-pair correlation modulation under Promote (W) and Avoid (S) across models and measures. Upward lines indicate positive D. Points show means; paired confidence intervals and BH-adjusted tests are reported in the text.](figures/asymmetry.svg)

| Measure | 0.5B | 1.5B | 3B |
|:--|--:|--:|--:|
| Probe $\rho$ | .161 | .238 | .245 |
| Lens $\rho$ | .136 | .245 | .357 |
| Response $\rho$ | .018 | .102 | .202 |
| Probe $D$ | −.011 | .045 | .114 |
| Lens $D$ | .009 | .063 | .243 |
| Response $D$ | .067 | .039 | .203 |

: Table 1. Pooled suppression–distance correlations and mean asymmetry. These are distinct estimands; confidence intervals are in the source CSVs.

Internal and output measures offer complementary perspectives, but their agreement does not demonstrate causation.

## 4. Implications for graded evaluations

For evaluation of approximative meaning, the distinction between the magnitude of an instruction effect and the shape of a response profile is potentially useful. Figures 1 and 2 illustrate these distinct targets: the separation of condition curves across cue distance and the unequal changes in the distance–score association under opposing directives. Neither establishes a linear gradient or a pragmatic threshold. For example, future experiments could vary distance to a defined event threshold, hold lexical context constant, and compare profiles for near-attainment and near-avoidance constructions. Human ratings and model responses could then be assessed separately for thresholds, gradients, asymmetry and between-speaker or between-model variability. The current experiment motivates this measurement strategy; it supplies no evidence about the interpretation of *almost*, *barely*, or other approximatives, and it does not estimate human thresholds.

Several alternative explanations remain. Baseline association strength, score-scale nonlinearities or cue-dependent variance may contribute to the observed differences. The study uses one family, English cues, probe-validated pairs, one embedding model and a short-answer task, and human stimulus auditing was incomplete. All conditions name the target. Generalization requires independent datasets, alternative similarity measures and model families; human–model comparisons require human data. The work should be interpreted as an exploratory methodological contribution rather than a demonstration of human-like pragmatic competence.

## 5. Conclusion

The matched-cue paradigm reveals graded and asymmetric instruction sensitivity in language models. The distinction between effect magnitude and response-profile modulation provides a testable way to examine contextual variation in future studies of approximative meaning, without equating semantic similarity with pragmatic proximity.

## References

[1] Wegner, D. M., et al. (1987). Paradoxical effects of thought suppression. *Journal of Personality and Social Psychology*, 53(1), 5–13. doi:10.1037/0022-3514.53.1.5.

[2] Binz, M., & Schulz, E. (2023). Using cognitive psychology to understand GPT-3. *PNAS*, 120(6), e2218523120. doi:10.1073/pnas.2218523120.

[3] Alain, G., & Bengio, Y. (2016). Understanding intermediate layers using linear classifier probes. arXiv:1610.01644.

[4] nostalgebraist (2020). Interpreting GPT: the logit lens. *LessWrong*.

[5] Belrose, N., et al. (2023). Eliciting latent predictions from transformers with the tuned lens. arXiv:2303.08112.

[6] Yang, A., et al. (2024). Qwen2.5 technical report. arXiv:2412.15115.

[7] Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-networks. *EMNLP-IJCNLP*, 3982–3992.

[8] Song, K., et al. (2020). MPNet: Masked and permuted pre-training for language understanding. *NeurIPS*, 33.

[9] Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *JRSS B*, 57(1), 289–300.

[10] Lindsey, J. (2025). Emergent introspective awareness in large language models. *Transformer Circuits Thread*.

[11] Ramnauth, R., & Scassellati, B. (2026). The attentional white bear: Persistent but attenuated concept recoverability in transformer language models. *EMNLP*, 36600–36614. doi:10.18653/2026.emnlp-main.1609.

[12] Penka, D. (2006). Almost there: The meaning of almost. *Proceedings of Sinn und Bedeutung 10*, 275–286. doi:10.18148/sub/2006.v10i2.690.
