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
