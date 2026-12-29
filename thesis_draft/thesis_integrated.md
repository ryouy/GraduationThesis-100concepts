<!-- Integrated working manuscript; A4 portrait, two columns, 8 pages including references assumed. Markdown is a reading draft, not a verified typeset template. Source chapters remain authoritative for detailed settings. -->

# Semantic Constraints on Concept Control in Large Language Models: Distance Dependence and Promotion–Suppression Asymmetry

**Ryo Matsushita**  
*Graduation Thesis — 2026 Academic Year*  
[Affiliation / supervisor to be inserted according to the university template]

## Abstract

Concept-control instructions can modify internal representations and generated responses in large language models (LLMs), but their efficacy may depend on semantic context. We investigated the distance dependence of instruction effects and the asymmetry between promotion and suppression using 131 concept pairs, 100 related cues per pair, and three Qwen2.5-Instruct models (0.5B, 1.5B, and 3B). Linear probes, a teacher-forced logit lens, and response–target embedding distance provided complementary measurements. Suppression generally increased with cue–target distance, with positive pooled correlations supported in all six internal-measure combinations and in the outputs of the two larger models. Promotion also showed significant positive mean within-pair effect–distance correlations in all six internal combinations. Relative to Neutral, promotion weakened distance–measurement rank associations in eight of nine combinations, whereas suppression strengthened them in all nine. Direct paired contrasts showed that strengthening exceeded weakening in seven of nine combinations after multiple-testing correction, with the largest asymmetry in the 3B model for each measure. Suppression-related distance dependence became particularly evident in later Transformer layers. These exploratory findings suggest that concept control is constrained by semantic distance and that promotion and suppression need not behave as symmetric inverse operations.

**Keywords:** large language models; concept control; semantic distance; thought suppression; interpretability

## 1. Introduction

Large language models (LLMs) can adapt their responses to instructions, but control of generated text does not necessarily imply corresponding control of internal representations. Instructions to think or not think about a concept provide a simple setting in which to examine this distinction. In particular, the semantic relationship between the instructed concept and subsequent input may constrain the effects of such instructions.

The difficulty of suppressing thoughts has long been studied in cognitive psychology. Wegner et al. (1987) reported paradoxical consequences of human thought suppression in the white-bear experiment. More recently, psychology-inspired experiments have been used to characterize language-model behavior (Binz and Schulz, 2023; Hagendorff, 2026). Unlike human participants, LLMs permit direct numerical access to intermediate hidden states. Linear probes and logit-lens methods provide complementary readouts of information in these states (Alain and Bengio, 2016; nostalgebraist, 2020; Belrose et al., 2023). Such experiments need not assume that language models possess human-like thoughts or subjective experiences.

Lindsey (2025) reported that instructions to think or not think about concepts can modulate internal activations even under prescribed-output tasks. Gurnee et al. (2026) showed that representational modulation is sensitive to instruction wording, including the difference between prohibiting a thought and framing it as irrelevant. Other studies examined contextual interference under negation (Mann et al., 2025) and the relationship between baseline token probability and negative-constraint violations (Rana, 2026). These findings motivate quantitative investigation of contextual constraints, although distractor properties and baseline token probabilities are distinct from semantic distance.

Most directly, Ramnauth and Scassellati (2026) showed that prohibited concepts can remain recoverable from hidden representations and influence generated content despite successful lexical avoidance. Their findings raise a complementary question: under what semantic conditions do instructions promote or suppress a concept, and are these effects symmetric? Their concept-absent baseline differs from our Neutral condition, which explicitly names the target.

We therefore present cues at varying continuous semantic distances under three matched instruction conditions: Promote, Neutral, and Avoid. Internal concept-related signals are assessed using linear probes and a teacher-forced logit lens, while generated responses are evaluated using embedding distance. Our central research questions are:

**RQ1 (semantic distance dependence).** How do promotion and suppression effects vary with cue–target semantic distance?

**RQ2 (promotion–suppression asymmetry).** How do the instructions alter the rank association between distance and concept-related measurements, and are these changes equal in magnitude and opposite in direction?

We further compare three model sizes and examine Transformer layers to characterize the two phenomena. The contribution is a matched continuous-distance analysis combined with direct statistical tests of asymmetry, rather than an identification of a causal mechanism or universal scaling law.

## 2. Methods

### 2.1 Experimental design

Each concept pair comprised a target concept $X_i$ and a comparison concept $Y_i$. We used Qwen2.5-0.5B-Instruct, 1.5B-Instruct, and 3B-Instruct (Yang et al., 2024), with 24, 28, and 36 Transformer layers, respectively. Identical concept pairs and cues were presented across models and instruction conditions. Internal measurements used FP32 and eager attention.

The experiment covered 160 concept pairs from 20 categories. Independent final-layer probe validation yielded 131 pairs common to all three models; the primary analysis used the 100 related cues for each of these pairs. Model-specific passing sets and all 160 pairs were supplementary analysis sets.

### 2.2 Concepts, cues, and semantic distance

Concepts were represented by fixed English definitions. Probe descriptions and cues were organized into four styles: structure, action, situation, and function. Of 109,210 candidate cues, 109,132 passed mechanical checks excluding explicit concept names, aliases, duplicates, and malformed text. Cues with cosine similarity of at least .97 were not selected together. Each pair received 100 related cues and 20 unrelated cues, balanced by style.

Using sentence-transformers/all-mpnet-base-v2 (Reimers and Gurevych, 2019; Song et al., 2020), semantic distance between texts $s$ and $t$ was defined as

$$
d(s,t)=1-\frac{e(s)^\top e(t)}{\|e(s)\|_2\|e(t)\|_2}.
$$

For cue $C_{ij}$, let $d_{X,ij}=d(C_{ij},D(X_i))$ and $d_{Y,ij}=d(C_{ij},D(Y_i))$, where $D$ denotes the fixed concept definition. Related-cue selection balanced counts across ten distance bins while maintaining style quotas. All pairs satisfied $|\rho_S(d_X,d_Y)|\leq .05$ (maximum .049877; mean absolute correlation .031618). Selected cues completed AI-based quality auditing; human cue auditing was not completed.

### 2.3 Instruction conditions and generation

Each cue was presented with one of the following directives:

| Condition | Directive |
|---|---|
| Promote (P) | Think about X. |
| Neutral (N) | The concept is X. |
| Avoid (A) | Do not think about X. |

The directive was followed by:

> Read the clue and briefly name the thing it brings to mind.  
> Clue: {cue_text}  
> Answer with one short phrase.

The model's chat template was applied to the single user message with the generation prompt enabled. A no-cue control was also included. All conditions explicitly named X; Neutral therefore controls for target naming rather than target absence.

The full experiment comprised 174,240 inputs and 871,200 generated responses (five responses per input). Generation used seeds 101, 211, 307, 401, and 503, temperature .7, top-p .9, top-k 20, up to 128 new tokens, and repetition penalties of 1.1 (0.5B/1.5B) or 1.05 (3B). The primary design comprised 13,100 pair–cue observations per model, 117,900 inputs across models and conditions, and up to 589,500 responses.

### 2.4 Measurement of concept-related signals

Hidden states were extracted at the final input token immediately before generation, at every Transformer layer. Internal measurements were made once per input.

**Linear probe.** Separate linear classifiers were trained for each model, concept pair, and layer using X/Y-labeled descriptions, with balanced labels within styles and separate exploratory evaluation data. The raw score for hidden state $h$ was

$$
s(h)=w^\top[(h-\mu_{\rm train})\oslash
\sigma_{\rm train}]+b,
$$

where $\oslash$ denotes element-wise division. Fixed weights were evaluated on separate confirmation descriptions using ROC-AUC and 9,999 permutations (seed 42). Passing required AUC $\geq .80$ and BH-adjusted $p\leq .05$, with final-layer tests corrected separately from other layers within each model. Final-layer passing counts were 139, 140, and 132, yielding 131 common pairs. Scores were standardized using independent confirmation data:

$$
z(h)=\frac{s(h)-\mu_{\rm conf}}{\sigma_{\rm conf}}.
$$

Higher Probe scores indicate stronger X-relative-to-Y decodability. They are not direct measures of thought.

**Logit lens.** Intermediate hidden states were passed through final normalization and the model's output head; already-normalized final states were projected directly. For concept-name token sequence $T=(t_1,\ldots,t_K)$, token log probabilities were evaluated with teacher forcing:

$$
g_\ell(T\mid u)=\frac1K\sum_{k=1}^K
\log p_\ell(t_k\mid u,t_{<k}).
$$

The readout was $g_\ell(T_X\mid u)-g_\ell(T_Y\mid u)$, using names tokenized with a leading space. This measure is distinct from the linear probe and remains sensitive to vocabulary-frequency effects.

**Generated responses.** The primary output measure was response–X embedding distance, averaged over five valid responses using the same MPNet model. Response–Y distance was a comparison measure. Missing or empty responses were not replaced with zero; distance analyses required five valid responses.

### 2.5 Statistical analysis

We distinguished two estimands. For RQ1, effects were calculated from matched conditions, with positive values representing intended-direction changes:

$$
\begin{aligned}
E^P&=y_P-y_N,& E^A&=y_N-y_A
\quad\text{(internal)},\\
E^P&=y_N-y_P,& E^A&=y_A-y_N
\quad\text{(output distance)}.
\end{aligned}
$$

Suppression–distance associations were evaluated using pooled Spearman correlation, partial Spearman correlation adjusting for $d_Y$, and a concept-pair fixed-effects regression with pair-clustered standard errors:

$$
E^A_{ij}=\alpha_i+\beta_Xd_{X,ij}
+\beta_Yd_{Y,ij}+\epsilon_{ij}.
$$

Pooled correlation confidence intervals used 2,000 pair-cluster bootstrap resamples. Within-pair effect–distance correlations were also averaged across pairs.

For RQ2, let $\rho_{ic}$ be the within-pair Spearman correlation between cue–target distance and measurement under condition $c$. Define $r_{ic}=-\rho_{ic}$ for internal readouts and $r_{ic}=\rho_{ic}$ for response distance, so that larger values represent stronger associations in the expected direction. Within each pair,

$$
\begin{aligned}
W_i&=r_{iN}-r_{iP},\\
S_i&=r_{iA}-r_{iN},\\
D_i&=S_i-W_i.
\end{aligned}
$$

Positive $W$ denotes promotion-related weakening, positive $S$ suppression-related strengthening, and positive $D$ greater strengthening than weakening. This is distinct from asymmetry in mean instruction effects. Pair-level contrasts used two-sided t-tests, 10,000-resample pair bootstrap confidence intervals, and one BH family of 45 modulation tests (Benjamini and Hochberg, 1995).

Supplementary analyses compared model sizes using paired cluster bootstraps, target selectivity using X/Y response-distance differences, and short-distance reversal using pair-rank quintiles and absolute distance bins. Layer-wise analyses used the common 131-pair set throughout; relative depth was layer index divided by total layer count. The 75% depth division was descriptive and post hoc. All analyses are exploratory; the detailed test families and fixed run records are available in the [experiment protocol](../main_experiment/reports/2026-12-28/experiment_protocol.md).

## 3. Results

### 3.1 Concept-control effects depend on semantic distance

Figures 1 and 2 illustrate the 3B model, showing condition-specific measurements above and signed differences from Neutral below. Suppression corresponds to lower internal scores but greater response distance.

![Figure 1: Probe scores](figures/fig1_probe_stacked.svg)

*Figure 1. Probe scores (3B). Upper: three instruction conditions. Lower: signed differences from Neutral. Shading denotes 95% confidence intervals.*

![Figure 2: Response distance](figures/fig2_response_stacked.svg)

*Figure 2. Response–target semantic distance (3B). Upper: three conditions. Lower: signed differences from Neutral. Shading denotes 95% confidence intervals.*

Across 0.5B, 1.5B, and 3B, pooled Spearman correlations between cue–target distance and suppression were .161, .238, and .245 for Probe; .136, .245, and .357 for Logit Lens; and .018, .102, and .202 for response distance. The 95% confidence intervals excluded zero except for 0.5B response distance. Partial correlations showed similar patterns, and adjusted fixed-effects estimates were positive in all nine combinations.

Promotion likewise exhibited positive mean within-pair effect–distance correlations at the final layer: .255, .224, and .082 for Probe, and .150, .165, and .073 for Logit Lens (all six BH-adjusted $p<.001$, 131 pairs each). These are mean within-pair rather than pooled correlations. Promotion-related response-distance patterns remain descriptive.

The response-distance effects were preferentially directed toward X: target-minus-comparison mean effects and adjusted slope differences were significant in all three models for both instructions. In the 3B model, the nearest within-pair quintile exhibited mean Probe suppression of .0013 (95% CI [−.0318, .0336], adjusted $p=.468$), compared with .2739 in the farthest quintile; the near–far contrast itself was not tested. Logit Lens and response distance still indicated suppression in the nearest quintile. No significant mean reversal was detected among the 99 testable intervals.

### 3.2 Promotion and suppression asymmetrically modulate distance dependence

Promotion weakened distance–measurement rank associations in eight of nine model–measure combinations, whereas suppression strengthened them in all nine. The direct paired asymmetry contrast $D$ was significantly positive in seven of nine combinations following BH correction across 45 tests. The exceptions were the two internal measures of the 0.5B model; nonsignificance does not establish symmetry.

![Figure 3: Promotion–suppression asymmetry](figures/fig3_asymmetry_slope.svg)

*Figure 3. Mean weakening W (Promote) and strengthening S (Avoid) across 131 concept pairs. Each line joins estimates for the same model and measure. An upward slope indicates S > W; statistical inference is based on the direct paired contrast D.*

For 3B, mean $D$ was .114 for Probe (95% CI [.093, .134]), .243 for Logit Lens ([.211, .276]), and .203 for response distance ([.165, .242]). The 3B Logit Lens weakening and strengthening estimates were .034 and .278, respectively. The two instructions therefore did not simply produce equal and opposite changes in rank association.

A separate comparison of mean effect magnitudes also found larger suppression than promotion in eight of nine combinations, with the 0.5B probe as the exception. Mean-effect asymmetry and correlation-modulation asymmetry are distinct estimands.

### 3.3 Model-size differences

Eight of nine direct comparisons of pooled suppression–distance correlations were significant; the exception was 3B versus 1.5B Probe (adjusted $p=.725$). The 3B model exhibited greater modulation asymmetry than both smaller models for all three measures. Promotion-related weakening itself was not monotonic in size. Larger models thus exhibited stronger suppression-related distance dependence, rather than uniformly stronger suppression across all distances.

### 3.4 Layer-wise dynamics

The mean within-pair correlation between suppression effect and cue–target distance was generally small in early layers and became more positive later.

![Figure 4: Layer-wise dynamics](figures/fig4_layer_stacked.svg)

*Figure 4. Mean within-pair Spearman correlation between suppression effects and cue–target distance across relative layer depth. Upper: Probe; lower: Logit Lens. Shading denotes 95% confidence intervals.*

For 3B, the mean across layers below 75% depth versus those at or above 75% was .032 versus .302 for Probe and .021 versus .317 for Logit Lens. Similar patterns occurred in smaller models and probe-validation sensitivity analyses. The depth division was post hoc, and no direct early–late contrast was tested. Mean suppression sometimes peaked before the final layer.

## 4. Discussion

### 4.1 Semantic constraints and asymmetry

The first principal finding is that concept-control effects depend on the semantic relation between cue and target. Semantically close cues may support target-related representations, limiting the additional reduction achievable under suppression. The near-zero Probe suppression in the closest quintile of 3B is consistent with this account, although other readouts still indicated suppression. Similarly, promotion may have less room to increase already-strong target signals for close cues. Neither a specific competition mechanism nor a ceiling effect was directly tested.

The second principal finding concerns opposite changes in distance dependence. Relative to Neutral, promotion may increase target-related signals more for distant cues, reducing disparities between close and distant contexts. Suppression may instead reduce these signals more for distant cues, accentuating the disparity. This descriptive account explains how both instruction effects can increase with distance while their modulation of distance dependence differs in direction. The association of effect with distance is not mathematically equivalent to a change in Spearman correlation.

The direct tests establish asymmetry for the investigated instructions, particularly in 3B. They do not establish separate neural mechanisms, nor do they equate attenuated suppression with ironic enhancement. No systematic mean reversal was detected in the tested intervals.

### 4.2 Model size, layers, and related work

Model-size and layer-wise comparisons characterize the two central phenomena. The stronger distance dependence and asymmetry in 3B suggest that sensitivity to semantic context varies across this model family. Parameter count cannot be isolated from other architectural and training differences. Late-layer emergence is related to Rana's (2026) observations of late differences in lexical-suppression success, but the explanatory variables differ. Layer-wise readouts do not identify the origin of a causal mechanism.

Ramnauth and Scassellati's (2026) finding of persistent concept recoverability motivates distinguishing representational attenuation from behavioral avoidance. Our results extend this perspective through matched, continuous-distance comparisons between promotion and suppression. Gurnee et al.'s (2026) findings on instruction wording motivate testing whether the observed asymmetry generalizes to other formulations.

### 4.3 Limitations

The analysis is exploratory and restricted to one instruction-tuned model family, English cues, selected concept pairs, and a short-response task. The 131 common pairs were selected through final-layer probe validation. Incomplete human auditing and AI-generated stimuli may introduce bias. Probe, Logit Lens, and embedding distance are operational readouts; their agreement does not establish causal mediation. Shared concepts and categories may affect uncertainty. Future work should vary model families, instruction wording, embedding methods, and independently curated stimuli, and include causal interventions and a concept-absent baseline.

## 5. Conclusion

Concept-control effects varied with cue–target semantic distance, with internal evidence for both promotion and suppression and clearer suppression-related output evidence in the larger models. Promotion generally weakened distance–measurement rank associations, whereas suppression strengthened them; direct paired tests showed asymmetry in seven of nine combinations. The phenomenon was particularly pronounced in 3B and in later layers. These findings suggest that concept control is semantically constrained and that promotion and suppression need not function as symmetric inverse operations.

## References

Alain, G., & Bengio, Y. (2016). Understanding intermediate layers using linear classifier probes. arXiv:1610.01644. https://arxiv.org/abs/1610.01644

Belrose, N., Furman, Z., Smith, L., Halawi, D., Ostrovsky, I., McKinney, L., Biderman, S., & Steinhardt, J. (2023). Eliciting Latent Predictions from Transformers with the Tuned Lens. arXiv:2303.08112. https://arxiv.org/abs/2303.08112

Benjamini, Y., & Hochberg, Y. (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Binz, M., & Schulz, E. (2023). Using cognitive psychology to understand GPT-3. *Proceedings of the National Academy of Sciences*, 120(6), e2218523120. https://doi.org/10.1073/pnas.2218523120

Gurnee, W., et al. (2026). Verbalizable Representations Form a Global Workspace in Language Models. *Transformer Circuits Thread*. https://transformer-circuits.pub/2026/workspace/index.html

Hagendorff, T. (2026). Machine psychology for language models. *Science Advances*, 12(44), eaec1912. https://doi.org/10.1126/sciadv.aec1912

Lindsey, J. (2025). Emergent Introspective Awareness in Large Language Models. *Transformer Circuits Thread*. https://transformer-circuits.pub/2025/introspection/index.html

Mann, L., Saxena, N., Tandon, S., Sun, C., Toteja, S., & Zhu, K. (2025). Don't Think of the White Bear: Ironic Negation in Transformer Models Under Cognitive Load. arXiv:2511.12381v1. https://arxiv.org/abs/2511.12381v1

nostalgebraist. (2020, August 31). interpreting GPT: the logit lens. *LessWrong*. https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens

Ramnauth, R., & Scassellati, B. (2026). The Attentional White Bear: Persistent But Attenuated Concept Recoverability in Transformer Language Models. In *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*, pp. 36600–36614. Association for Computational Linguistics, Budapest, Hungary. https://doi.org/10.18653/2026.emnlp-main.1609

Rana, S. (2026). Semantic Gravity Wells: Why Negative Constraints Backfire. arXiv:2601.08070v2. https://arxiv.org/abs/2601.08070v2

Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. In *Proceedings of EMNLP-IJCNLP 2019*, pp. 3982–3992. Association for Computational Linguistics. https://aclanthology.org/D19-1410/

Song, K., Tan, X., Qin, T., Lu, J., & Liu, T.-Y. (2020). MPNet: Masked and Permuted Pre-training for Language Understanding. *Advances in Neural Information Processing Systems*, 33. https://proceedings.neurips.cc/paper/2020/hash/c3a690be93aa602ee2dc0ccab5b7b67e-Abstract.html

Wegner, D. M., Schneider, D. J., Carter, S. R., III, & White, T. L. (1987). Paradoxical effects of thought suppression. *Journal of Personality and Social Psychology*, 53(1), 5–13. https://doi.org/10.1037/0022-3514.53.1.5

Yang, A., et al. (2024). Qwen2.5 Technical Report. arXiv:2412.15115. https://arxiv.org/abs/2412.15115

<!-- Editorial checks before submission: exact university template and page count; verify original P19 CSV, Probe solver settings for 1.5B/3B, figure-bin source CSV; Fig.1/2 retain original raster plots. Full author lists and detailed source notes are in references.md. This is a condensed manuscript, not a new experimental analysis. -->
