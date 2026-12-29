# 3. Results — English / 日本語訳

2026-12-29｜二本柱に沿った本文草稿。数値は[統計結果台帳](../main_experiment/reports/2026-12-28/statistics_reference.md)の報告値。原CSVとの最終照合は未完了。

## English

### 3.1 Semantic distance constrains concept-control effects

We first examined how the effects of Promote and Avoid varied with cue–target semantic distance relative to Neutral. Suppression effects generally increased with distance. Across the 0.5B, 1.5B, and 3B models, pooled Spearman correlations between distance and suppression were .161, .238, and .245 for Probe_z; .136, .245, and .357 for the logit lens; and .018, .102, and .202 for response–target distance. The corresponding 95% confidence intervals excluded zero except for the 0.5B output correlation. Adjustment for cue–comparison-concept distance yielded similar patterns, and pair-fixed-effects estimates were positive in all nine model–measure combinations. Promotion effects also tended to increase with distance, although the complete effect–distance statistics for promotion remain to be checked against the original outputs.

The effects were preferentially directed toward the target concept: for generated-response distances, target-minus-comparison mean effects and adjusted slope differences were positive and significant for both instructions in all three models. This does not imply the comparison concept was unaffected.

Close cues particularly limited suppression in the 3B model. For the nearest within-pair quintile, mean Probe_z suppression was .0013 (95% CI [−.0318, .0336], adjusted p = .468), whereas the farthest quintile had a mean of .2739. The near–far contrast itself was not directly tested. Suppression remained detectable in the logit lens and response distance even in the nearest quintile. None of the 99 testable distance intervals showed significant mean reversal. Thus, reduced suppression should not be equated with systematic ironic activation.

### 3.2 Promotion and suppression asymmetrically modulate distance dependence

We next distinguished the distance dependence of instruction effects from the distance dependence of the measurements themselves. Within each concept pair, we aligned the signs of the condition-specific Spearman correlations so that larger values represented stronger associations in the expected direction. Promotion-related weakening was defined as W = r_N − r_P, suppression-related strengthening as S = r_A − r_N, and asymmetry as D = S − W.

Promotion significantly weakened the association in eight of nine model–measure combinations, whereas suppression significantly strengthened it in all nine. The direct paired contrast D was positive and significant in seven of nine combinations after BH correction across the 45 modulation tests. The two exceptions were the 0.5B internal measures.

In the 3B model, D was .114 for Probe_z (95% CI [.093, .134]), .243 for the logit lens ([.211, .276]), and .203 for response distance ([.165, .242]). For the logit lens, W was .034 and S was .278. These findings show that the two instructions do not simply induce equal and opposite changes in rank association. They do not imply that correlation changes are identical to changes in regression slope.

A complementary contrast examined mean effect magnitudes rather than changes in correlations. Suppression exceeded promotion in eight of nine model–measure combinations, with the 0.5B probe again an exception. The two asymmetry measures address different estimands and should not be conflated.

### 3.3 Model size as a modifier of semantic constraints

Paired comparisons indicated stronger suppression-related distance dependence in the larger models. Eight of nine direct comparisons of pooled suppression–distance correlations were significant; the exception was the 3B versus 1.5B probe comparison (adjusted p = .725). The 3B model also exhibited greater correlation-modulation asymmetry than both smaller models for all three measures. Promotion-related weakening itself was not monotonic in model size. These results concern variation in distance dependence and asymmetry, not a universal increase in suppression ability.

### 3.4 Layer-wise emergence of suppression-related distance dependence

The mean within-pair correlation between cue–target distance and suppression was generally small in earlier layers and became more positive later. For the 3B model, the mean across layers below 75% relative depth versus layers at or above 75% was .032 versus .302 for the probe and .021 versus .317 for the logit lens. Similar patterns appeared in the smaller models and in probe-validation sensitivity analyses. The depth division was descriptive and post hoc. No direct early–late contrast or causal intervention was performed. Mean suppression sometimes peaked before the final layer, which further cautions against treating final-layer measurements as a complete account of layer-wise dynamics.

## 日本語訳

### 3.1 意味的距離は概念制御効果を制約する

まず、Neutralを基準とした促進・抑制効果がCue–X間の意味的距離によってどのように変化するかを検討した。抑制効果は概して距離とともに増大した。0.5B、1.5B、3Bの順に、距離と抑制効果とのプールSpearman相関はProbe_zで.161、.238、.245、Logit Lensで.136、.245、.357、回答–X距離で.018、.102、.202であった。95%信頼区間は0.5Bの回答距離を除きゼロを含まなかった。Cue–Y間距離を調整しても同様の傾向が見られ、概念ペア固定効果回帰の係数は全9組で正であった。促進効果にも距離に伴う増大傾向が見られたが、促進効果そのものと距離との相関の全数値は原出力との照合を要する。

回答距離に基づく対象概念Xと比較概念Yの効果差については、平均効果と調整済み傾きの双方で、全3モデル・両指示においてX方向の効果が有意に大きかった。ただし、Yに影響がないことを意味しない。

意味的に近いCueでは、特に3Bモデルで抑制効果の制約が顕著であった。各ペア内で最も近い20%のCueにおけるProbe_zの平均抑制効果は.0013（95% CI [−.0318, .0336]、補正後p=.468）であり、最も遠い20%では.2739であった。ただし近遠差の直接検定は行っていない。近距離でもLogit Lensと回答距離では抑制効果が検出された。検定可能な99距離区間のいずれでも有意な平均抑制の逆転は確認されなかった。したがって、抑制効果の減弱と系統的な逆説的活性化は区別すべきである。

### 3.2 促進と抑制は距離依存性を非対称に変調する

次に、指示効果そのものの距離依存性と、測定指標そのものの距離依存性を区別した。各概念ペア内の条件別Spearman相関について、期待方向の関連が強いほど大きな値になるよう符号を統一した。促進による相関弱化量をW = r_N − r_P、抑制による相関増強量をS = r_A − r_N、非対称性をD = S − Wとした。

促進指示は9組中8組で距離との相関を有意に弱め、抑制指示は全9組で有意に強めた。45検定一括のBH補正後、対応差Dは9組中7組で有意に正であった。例外は0.5Bの内部2指標である。

3BモデルのDはProbe_zで.114（95% CI [.093, .134]）、Logit Lensで.243（[.211, .276]）、回答距離で.203（[.165, .242]）であった。Logit Lensの弱化量Wは.034、増強量Sは.278であった。これは促進と抑制が順位相関に等しい大きさで逆方向の変化を生じさせる操作ではないことを示す。ただし、相関変化と回帰傾きの変化は同一ではない。

別の補完的分析では、相関変化ではなく平均効果の大きさを直接比較した。9組中8組で抑制効果が促進効果を有意に上回り、0.5BのProbeが例外であった。平均効果の非対称性と相関変調の非対称性は異なる推定対象である。

### 3.3 意味的制約のモデル規模による違い

対応付きモデル間比較では、大きなモデルほど抑制効果の距離依存性が強い傾向が示された。プール相関の直接比較9件中8件が有意であり、例外は3Bと1.5BのProbeの差（補正後p=.725）であった。相関変調の非対称性Dも、全3指標で3Bが両小規模モデルを上回った。一方、促進による相関弱化量自体はモデル規模に対して単調ではなかった。これは距離依存性・非対称性のモデル間差であり、抑制能力が一律に高まることを示すものではない。

### 3.4 抑制効果の距離依存性の層別動態

Cue–X距離と抑制効果のペア内相関の平均は、前半の層では概して小さく、後半層で正の値が顕著になった。3Bモデルでは相対深度75%未満と75%以上の層間平均は、Probeで.032と.302、Logit Lensで.021と.317であった。小規模モデルおよび層別Probe合格集合による感度分析でも同様の傾向が見られた。75%区分は事後的な記述分析であり、前後区間差の直接検定や因果介入は行っていない。平均抑制効果が最終層より前で最大になる場合もあり、最終層だけでは層別動態を十分に記述できない。

## 図の配置・原稿管理メモ（本文外）

- 図1：内部指標の3条件とNeutral差分、図2：回答距離の3条件とNeutral差分。第一の柱。
- 図3：WとSの対応比較（等値線）。第二の柱。Dの直接検定を併記する。
- 図4：モデル間差、図5：層別動態。中心的現象の特徴づけとして配置する。
- 元の[結果報告](../main_experiment/reports/2026-12-28/README.md)と[詳細統計](../main_experiment/reports/2026-12-28/statistical_details.md)を参照。最終版では図ファイル、数値、欠測数、CIと補正pを原CSVで照合する。
