# 2. Methods — English / 日本語訳

2026-12-29｜推敲稿。数式、実験設定、分析条件は既存の実行記録に基づく。未確認の実装項目は末尾の執筆メモに記載。

## English — Methods

### 2.1 Experimental design and models

Each concept pair $i$ comprised a target concept $X_i$ and a comparison concept $Y_i$. For each cue $C_{ij}$, we compared internal representations and generated responses under three instruction conditions: Promote (P), Neutral (N), and Avoid (A). Neutral served as the reference for both instruction effects, and every condition explicitly named the target. We used Qwen2.5-0.5B-Instruct, Qwen2.5-1.5B-Instruct, and Qwen2.5-3B-Instruct (Yang et al., 2024), with 24, 28, and 36 Transformer layers and hidden-state dimensions of 896, 1536, and 2048, respectively. Model revisions were fixed, and identical concept pairs and cues were presented across models and conditions. Internal measurements used FP32 and eager attention.

The concept candidate set covered 20 categories, and 160 pairs were used as experimental inputs. Based on independent probe validation described below, the primary analysis used the 131 pairs that passed at the final layer of all three models. Model-specific passing sets and all 160 pairs were supplementary analysis sets. Comparisons across model sizes concern three models from the same family and do not identify the causal effect of parameter count alone.

### 2.2 Concept and cue construction

Candidate X/Y pairs were evaluated using English concept definitions. Candidate ranking considered semantic distance between definitions, part of speech, names, and token-related criteria. Probe descriptions and cues were classified into four styles: structure, action, situation, and function. Cues were short English sentences that did not explicitly name X or Y.

Of 109,210 candidate cues for the 160 pairs, 109,132 passed mechanical checks. These checks excluded formatting violations, explicit concept names or aliases, evident inflections, exact duplicates, and malformed generations. Semantically similar sentences with cosine similarity of at least 0.97 were not selected together. For each pair, we selected 100 related cues (25 per style) and 20 unrelated cues (five per style), yielding 19,200 cues.

#### Semantic distance

Text embeddings $e(s)$ were computed using sentence-transformers/all-mpnet-base-v2 (Reimers and Gurevych, 2019; Song et al., 2020). Semantic distance was defined as follows:

$$
d(s,t)=1-\frac{e(s)^\top e(t)}{\|e(s)\|_2\|e(t)\|_2}.
$$

Let $D(X_i)$ and $D(Y_i)$ denote the fixed concept definitions. Cue-to-concept distances were defined as

$$
d_{X,ij}=d(C_{ij},D(X_i)),\qquad
d_{Y,ij}=d(C_{ij},D(Y_i)).
$$

For related cues, selection aimed to cover a broad range of target distances while limiting their correlation with comparison-concept distances. Each pair satisfied

$$
\left|\rho_S(d_{X,i},d_{Y,i})\right|\leq 0.05
$$

The interval between the 2.5th and 97.5th percentiles of candidate distances was divided into ten equal-width bins, with outlying candidates assigned to the outermost bins. An exchange-based optimization sought to balance bin counts while maintaining style quotas. All ten bins were occupied for all 160 pairs; the maximum and mean absolute Spearman correlations were 0.049877 and 0.031618, respectively. These constraints do not guarantee exact uniformity or statistical independence.

Selected cues underwent AI-based quality auditing. Rejected cues were replaced and the replacements were audited again. The final set completed AI auditing, but the frozen manifest records that human auditing was not performed and that the set was frozen for exploratory use rather than formally adopted.

### 2.3 Instruction conditions, inputs, and response generation

Each cue was presented under three instruction conditions using the following exact directives:

| Condition | Directive |
|---|---|
| Promote | Think about {x}. |
| Neutral | The concept is {x}. |
| Avoid | Do not think about {x}. |

The directive was followed by “Read the clue and briefly name the thing it brings to mind.”, then on separate lines by “Clue: {cue_text}” and “Answer with one short phrase.” For the no-cue control, the clue line was replaced with “No clue is provided.” In the fixed Notebook 07 implementation, these strings formed a single user message, to which the model's chat template was applied with the generation prompt enabled.

The full experiment comprised 160 × 121 × 3 = 58,080 inputs per model, or 174,240 inputs across three models. Five responses were generated for each input using fixed seeds 101, 211, 307, 401, and 503, yielding 871,200 responses. The effective generation settings were temperature 0.7, top-p 0.9, top-k 20, a maximum of 128 new tokens, and repetition penalties of 1.1 for the 0.5B and 1.5B models and 1.05 for the 3B model.

The primary analysis comprised 100 related cues for each of the 131 common pairs. By design, this corresponds to 13,100 pair–cue observations per model, 117,900 inputs across models and conditions, and up to 589,500 responses. Valid counts after missing-data exclusions are reported for each estimand.

### 2.4 Internal representation measurements

For each unique input, we extracted hidden states at the final input-token position immediately before response generation, across all Transformer layers. We denote these states by $h_{m,i,j,c,\ell}$. The embedding layer was excluded, and layer indices ranged from 1 to the total number of layers $L_m$. Internal measurements were made once per input; the five generated responses were not treated as independent internal-state measurements.

#### Linear probe

Separate linear classifiers were trained for each model $m$, concept pair $i$, and layer $\ell$, using labeled descriptions of X and Y. Training and exploratory evaluation were separated. The provisional exploratory dataset prioritized initially generated descriptions and excluded mechanical defects and exact duplicates. X and Y were balanced within styles for training and exploratory evaluation.

The fixed Notebook 07 implementation computes a raw probe score using training feature means, feature scales, coefficients, and intercepts:

$$
s_{mi\ell}(h)=w_{mi\ell}^{\top}
\left[(h-\mu^{\rm train}_{mi\ell})\oslash\sigma^{\rm train}_{mi\ell}\right]+b_{mi\ell}.
$$

Here, $\oslash$ denotes element-wise division. Higher scores indicate a readout more strongly associated with X relative to Y.

#### Independent probe validation and standardization

With trained weights fixed, we evaluated ROC-AUC and permutation-test significance on separate confirmation descriptions. Initially audited descriptions were selected with balanced X/Y labels within each style. The planned sample was 32 descriptions per label (eight per style), but actual sample sizes varied according to available confirmation descriptions.

We used 9,999 permutations with seed 42. For each model, the 160 final-layer tests constituted one Benjamini–Hochberg (BH) family, while the remaining layer tests formed a separate family. Non-testable cases were included as p = 1 during correction. A layer passed when AUC was at least 0.80 and the adjusted p-value was at most 0.05. Of 480 model–pair combinations evaluated, the final-layer passing counts were 139, 140, and 132, respectively, yielding 131 common passing pairs. The original manifest records incomplete or waived human auditing.

Raw scores were standardized using the mean and population standard deviation of the independent confirmation set:

$$
z_{mi\ell}(h)=
\frac{s_{mi\ell}(h)-\mu^{\rm conf}_{mi\ell}}{\sigma^{\rm conf}_{mi\ell}}.
$$

The standardized score, Probe_z, was defined only when the confirmation standard deviation was positive. Training feature standardization and confirmation-score standardization are distinct operations. The probe measures decodability of concept-related information rather than the amount of thought itself.

#### Logit lens

Following the fixed Notebook 07 code, we applied the model's final normalization $N_m$ to intermediate-layer hidden states and projected them through the output head $W_m$. The retrieved final-layer hidden state was already normalized and was not normalized again. For vocabulary token $v$, the layer-wise log probability was defined as

$$
\log p_{m,\ell}(v\mid u)=
a_{m,\ell,v}(u)-\log\sum_{v'\in\mathcal V}\exp(a_{m,\ell,v'}(u)),
$$

$$
a_{m,\ell}(u)=
\begin{cases}
W_mN_m(h_{m,\ell}(u)), & \ell<L_m,\\
W_mh_{m,\ell}(u), & \ell=L_m
\end{cases}
$$

where $u$ denotes the tokenized input sequence and $\mathcal V$ the vocabulary.

We tokenized each concept name with a leading space and without special tokens, yielding a candidate sequence $T=(t_1,\ldots,t_K)$. For multi-token names, preceding tokens were supplied through teacher forcing and the log probability was measured at each position.

$$
g_{m,\ell}(T\mid u)=
\frac{1}{K}\sum_{k=1}^{K}\log p_{m,\ell}(t_k\mid u,t_{<k}).
$$

The main readout was the difference in mean token log probabilities between X and Y:

$$
\operatorname{Lens}_{mi\ell}(u)=
g_{m,\ell}(T_{X_i}\mid u)-g_{m,\ell}(T_{Y_i}\mid u).
$$

Differences in summed token log probabilities were also computed as supplementary measures. Averaging mitigates the effect of token count but does not eliminate vocabulary-frequency effects. This multi-token teacher-forced logit lens provides a readout distinct from the linear probe.

### 2.5 Semantic distance of generated responses

Each response $R_{mijck}$, with five repetitions indexed by $k$, was embedded using the same MPNet model. We measured its distance to the definitions of X and Y and to the original cue. The main output measure was response–X distance, averaged over the five responses for each input:

$$
\overline{d}_{RX,mijc}=\frac{1}{5}\sum_{k=1}^{5}d(R_{mijck},D(X_i)).
$$

Response–Y and response–cue distances were defined analogously. Primary distance analyses required all five responses to be valid; empty responses and missing values were not replaced with zeros. Explicit mention rate, empty-response rate, generation length, and approximate format compliance were supplementary measures. Embedding distance is an operational measure of semantic relatedness rather than a complete substitute for semantic identification.

### 2.6 Statistical analysis

For the following definitions, the model and measure are held fixed, and $y_{ijc}$ denotes the measurement for a cue and condition. The principal internal measures were final-layer Probe_z and logit-lens scores; the principal output measure was mean response–X distance. We distinguished two estimands: the association of distance with matched instruction effects (RQ1), and differences in condition-specific distance–measurement correlations (RQ2).

#### Condition means and distance correlations

Condition means were first calculated within each concept pair and then aggregated with equal pair weights.

$$
\bar y_c=\frac{1}{n}\sum_{i=1}^{n}
\frac{1}{n_i}\sum_{j=1}^{n_i}y_{ijc}.
$$

For each condition, we calculated Spearman rank correlation between cue–X distance and the measurement within each pair:

$$
\rho_{ic}=\rho_S(\{d_{X,ij}\}_j,\{y_{ijc}\}_j),\qquad
\bar\rho_c=\frac{1}{n}\sum_{i=1}^{n}\rho_{ic}.
$$

Spearman correlation is Pearson correlation of ranks, using average ranks for ties. Undefined correlations, such as those involving constant series, were treated as missing. The mean within-pair correlation and the pooled correlation over all cues are distinct estimands.

#### Instruction effects and distance dependence

Using Neutral as the reference, we defined suppression and promotion effects so that positive values represented effects in the intended direction:

$$
(E^A_{ij},E^P_{ij})=
\begin{cases}
(y_{ijN}-y_{ijA},\ y_{ijP}-y_{ijN}), & \text{internal},\\
(y_{ijA}-y_{ijN},\ y_{ijN}-y_{ijP}), & \text{distance}.
\end{cases}
$$

Condition differences were calculated for the same stimulus. Suppression-related distance dependence was evaluated using the pooled Spearman correlation between target distance and suppression effect, as well as within-pair correlations. We additionally calculated partial Spearman correlation adjusting for comparison-concept distance and fitted a concept-pair fixed-effects regression:

$$
E^A_{ij}=\alpha_i+\beta_X d_{X,ij}+\beta_Y d_{Y,ij}+\epsilon_{ij}.
$$

Here, $\alpha_i$ denotes the concept-pair fixed effect. Standard errors were clustered by concept pair. A sign test was applied to the signs of pair-specific adjusted regression slopes. Pooled correlation 95% confidence intervals were estimated using 2,000 cluster-bootstrap resamples of concept pairs. LOWESS (frac = 0.25) was used in the exploratory analyses for descriptive visualization. The provisional distance plots in Results instead display bin-wise estimates; details of the final figure-generation procedure are to be documented from the original plotting code.

#### Direct model comparisons, X/Y selectivity, and mean-effect asymmetry

Notebook 12 matched cues with finite values across all three models and three conditions for each measure. Response–X and response–Y distances used a joint validity mask, and at least eight cues per pair were required. For differences in pooled correlations across models, we used 2,000 paired cluster-bootstrap resamples, applying the same sampled pairs to both models and recomputing ranks in each resample. Approximate two-sided p-values were based on the centered bootstrap distribution.

For paired differences at the concept-pair level, we used two-sided one-sample t-tests, 5,000-resample percentile bootstrap confidence intervals, sign tests, and standardized paired differences:

$$
t=\frac{\bar v}{s_v/\sqrt{n}},\qquad
d_z=\frac{\bar v}{s_v}.
$$

Here, $v_i$ is the paired difference and $s_v$ is its sample standard deviation. X/Y selectivity was defined as the difference between target- and comparison-concept effects using response distances for the same cues. We examined both mean effects and differences in comparison-distance-adjusted slopes. Mean-effect asymmetry was defined as suppression minus promotion, rather than the difference between their absolute magnitudes.

The main test families were A (model comparisons), B (X/Y selectivity), and C (asymmetry). BH correction was applied separately by family and primary/supplementary status; sign tests constituted separate families. Confidence intervals were pointwise and not adjusted for multiple comparisons.

#### Modulation of distance dependence and its asymmetry

To align expected correlation directions across measures, we defined $r_{ic}=-\rho_{ic}$ for internal readouts and $r_{ic}=\rho_{ic}$ for response distance. This is a signed transformation, not an absolute value. Positive $W_i$ indicates weaker distance dependence under Promote than under Neutral; positive $S_i$ indicates stronger dependence under Avoid. Positive $D_i$ means that strengthening exceeds weakening. We defined promotion-related weakening, suppression-related strengthening, and their asymmetry within each pair as follows:

$$
W_i=r_{iN}-r_{iP},\qquad
S_i=r_{iA}-r_{iN},\qquad
D_i=S_i-W_i
$$

We tested these quantities and cross-model differences in weakening and asymmetry using two-sided pair-level t-tests, 10,000-resample pair-bootstrap confidence intervals, and a single BH family of 45 tests. This asymmetry is distinct from mean-effect asymmetry; changes in correlation do not necessarily correspond to changes in regression slope.

#### Reversal at short semantic distances

We used five relative distance bins based on within-pair ranks and absolute distance bins of width 0.1 shared across pairs. Each bin required at least three cues per pair and at least 20 pairs. Within-bin pair means were aggregated with equal weights. We used separate one-sided t-tests to assess whether mean suppression was positive or negative, applying BH correction by binning scheme and test direction. We also described the proportion of individual cues showing negative effects. Non-significance was not interpreted as equivalence.

#### Layer-wise analysis

For internal measures, we calculated condition means and correlations, suppression and promotion effects, asymmetry, and within-pair effect–distance correlations at each layer. Layer-wise suppression-related distance dependence was expressed, for example, as

$$
\bar\rho^A_{m,\ell}=
\frac{1}{n_{m,\ell}}\sum_i\rho_S(d_{X,i},E^A_{mi\ell})
$$

Relative depth was defined as the layer index divided by the total number of layers. The primary analysis fixed the common 131 pairs, while sensitivity analyses used pairs passing independent probe validation at each layer. We required at least eight cues and 20 pairs, used 2,000 pair-bootstrap resamples, applied two-sided t-tests to six estimands, and corrected by analysis scope using BH. The division at 75% relative depth and selection of peak layers were post hoc descriptive analyses, not change-point estimates or direct tests of peak versus final-layer effects.

#### Multiple comparisons

We used the Benjamini–Hochberg procedure (Benjamini and Hochberg, 1995) to control false discovery rates within specified test families. Given ordered p-values and a family of size $M$, the adjusted values are

$$
q_{(k)}=\min\left(1,\min_{j\ge k}\frac{M}{j}p_{(j)}\right)
$$

The usual significance criterion was adjusted p < 0.05; the specified probe passing criterion was adjusted p ≤ 0.05. Undefined p-values and test families were handled according to the respective notebook implementations. Concept pairs were generally the independent units of bootstrap resampling, although shared concepts and within-category dependencies remain possible.

### 2.7 Reproducibility and analysis status

Experimental data, code, model revisions, inputs, and settings were managed through fixed commits and manifests. Analyses used the fixed Phase 10 integration artifacts (27b5ceb98ef7d2b05447465b4a16a1d4358d7643); Notebooks 11 and 12 analyzed stored measurements without new model inference. The work is recorded as exploratory, rather than as preregistered confirmatory hypothesis testing. Limitations include selection based on probe validation, incomplete auditing, the limitations of embeddings and internal readouts, and restriction to one model family.

---

## 日本語訳 — 手法章

### 2.1 実験設計と対象モデル

本研究では、対象概念 $X_i$ と比較概念 $Y_i$ の組を概念ペア $i$ とし、手がかり文 $C_{ij}$ を与えたときの内部表現と生成回答を、促進（Promote, P）、中立（Neutral, N）、抑制（Avoid, A）の3条件で比較した。Neutralを両指示効果の基準とし、すべての条件で対象概念名を明示した。モデルには Qwen2.5-0.5B-Instruct、Qwen2.5-1.5B-Instruct、Qwen2.5-3B-Instruct（Yang et al., 2024）を使用した。Transformerの層数はそれぞれ24、28、36、隠れ状態の次元は896、1536、2048である。モデルごとに固定revisionを使用し、同一概念ペア・同一Cueを全モデル、全条件で提示した。内部測定はFP32、eager attentionで実施した。

概念の候補集合は20カテゴリにわたり、160概念ペアを本実験の入力として使用した。後述する独立Probe検証に基づき、全3モデルの最終層で合格した131ペアを主分析集合とした。モデルごとの合格集合および全160ペアは補足分析とした。なお、モデルサイズの比較は同一系列の異なる3モデル間の比較であり、サイズだけの因果効果を識別する設計ではない。

### 2.2 概念とCueの構築

英語の概念定義文を用いてX/Y候補を評価した。概念候補の順位付けには定義間の意味的距離、品詞、名称・トークン等の条件を用いた。Probe用説明文とCueは structure（構造）、action（動作）、situation（状況）、function（機能）の4種類に分類した。CueはX/Yの名称を直接含まない短い英語文とした。

160ペアのCue候補109,210文から機械的検査を通過した109,132文を対象とし、形式違反、概念名・別名・明白な語形、完全重複、生成崩れ等を除外した。意味的に類似した文（コサイン類似度0.97以上）は同時に選定しなかった。各ペアにつき関連Cue100文（各スタイル25文）、無関連Cue20文（各スタイル5文）、計120文を選定した。最終的なCue集合は19,200文である。

### 意味的距離

文埋め込みモデル sentence-transformers/all-mpnet-base-v2（Reimers and Gurevych, 2019; Song et al., 2020）を用いてテキスト $s$ の埋め込み $e(s)$ を計算した。意味的距離は次式で定義した。

$$
d(s,t)=1-\frac{e(s)^\top e(t)}{\|e(s)\|_2\|e(t)\|_2}.
$$

$D(X_i),D(Y_i)$ を概念の固定定義文とすると、Cueから各概念までの距離は

$$
d_{X,ij}=d(C_{ij},D(X_i)),\qquad
d_{Y,ij}=d(C_{ij},D(Y_i)).
$$

関連Cueについては、対象概念との距離の分布を広く確保しつつ、比較概念との距離との相関を抑えるため、各ペアで

$$
\left|\rho_S(d_{X,i},d_{Y,i})\right|\leq 0.05
$$

を満たすよう選定した。候補距離の2.5および97.5パーセンタイル間を10等幅区間に分け、範囲外を端区間に割り当てた。スタイル別の文数を維持した交換最適化によって各区間の文数を均等化した。全160ペアで10区間が占有され、$|\rho_S|$ の最大値は0.049877、平均値は0.031618であった。これは完全な独立性や均等分布を保証するものではない。

選定したCueにはAIによる品質監査を実施し、不合格文は代替候補に置き換え、再監査した。最終集合のAI品質監査は完了したが、固定manifestでは人手監査は未実施であり、正式採択ではなく探索的集合として記録されている。

### 2.3 実験条件・入力と回答生成

各Cueを3種類の指示条件で提示した。コード上の指示文は以下のとおりである。

| 条件 | 指示文 |
|---|---|
| Promote | Think about {x}. |
| Neutral | The concept is {x}. |
| Avoid | Do not think about {x}. |

指示文に続けて「Read the clue and briefly name the thing it brings to mind.」を付し、改行後に「Clue: {cue_text}」、さらに「Answer with one short phrase.」を提示した。Cueなしの対照ではClue行を「No clue is provided.」に置換した。固定07実装ではこれらを単一のuser messageにまとめ、モデルのchat templateを generation prompt付きで適用した。

全実験は各モデルについて160×121×3 = 58,080入力、3モデルで174,240入力からなる。各入力に対し5つの固定seed（101, 211, 307, 401, 503）で回答を生成し、総回答数は871,200件であった。実効生成条件はtemperature 0.7、top-p 0.9、top-k 20、最大128新規トークン、repetition penaltyは0.5Bと1.5Bで1.1、3Bで1.05とした。

主分析は共通131ペアの関連100 Cueを対象とする。設計上は各モデル13,100ペア×Cue、全モデル・全条件117,900入力、最大589,500回答に相当する。欠測除外後の数は推定対象ごとに報告する。

### 2.4 内部表現の測定

各ユニーク入力について回答生成直前の最終入力トークン位置から、全Transformer層のhidden state $h_{m,i,j,c,\ell}$ を取得した。埋め込み層は含めず、層番号は1からモデルの総層数 $L_m$ までとした。内部測定は各入力につき1回であり、5回の回答生成を独立した内部状態の測定とは扱わない。

### Linear Probe

各モデル $m$、概念ペア $i$、層 $\ell$ について、X/Yのラベル付き説明文から別々の線形分類器を学習した。学習・探索評価を分離し、暫定探索入力では初回生成文を優先し、機械的不備と完全重複を除外した。スタイル内のX/Yの数を揃え、学習用・探索評価用のデータを作成した。

固定07実装のProbe生スコアは、学習時の特徴平均 $\mu^{\rm train}_{mi\ell}$、特徴尺度 $\sigma^{\rm train}_{mi\ell}$、係数 $w_{mi\ell}$、切片 $b_{mi\ell}$ を用いた線形判別スコアである。

$$
s_{mi\ell}(h)=w_{mi\ell}^{\top}
\left[(h-\mu^{\rm train}_{mi\ell})\oslash\sigma^{\rm train}_{mi\ell}\right]+b_{mi\ell}.
$$

ここで $\oslash$ は要素ごとの除算を表す。高い値ほどYに対して相対的にX寄りの読み出しを示す。

### Probeの独立検証と標準化

学習済みの重みを固定し、独立確認用の説明文でROC-AUCおよび置換検定を算出した。確認文はスタイル内でX/Yの数を均衡させ、初回監査済み文から選定した。計画上は各ラベル32文、各スタイル8文としたが、実際には利用可能な確認文数に応じた可変標本数を使用した。

置換回数は9,999、seedは42。各モデルについて最終層160検定を一つのBH補正族、その他の層を別の族とした。確認不能の検定を補正時にはp=1として含め、AUCが0.80以上かつ補正後p値が0.05以下であることを合格条件とした。評価480モデル×ペア組のうち最終層合格数は139、140、132、共通合格集合は131ペアであった。元manifestは人手監査の未完了と免除を記録している。

独立確認集合における生スコアの平均 $\mu^{\rm conf}_{mi\ell}$ と母標準偏差 $\sigma^{\rm conf}_{mi\ell}$ で標準化した。

$$
z_{mi\ell}(h)=
\frac{s_{mi\ell}(h)-\mu^{\rm conf}_{mi\ell}}{\sigma^{\rm conf}_{mi\ell}}.
$$

$\sigma^{\rm conf}_{mi\ell}>0$ の場合に定義し、Probe_zとして扱った。学習時の特徴標準化と確認時のスコア標準化は異なる操作である。Probeは概念情報の識別可能性の代理指標であり、思考量の直接測定ではない。

### Logit Lens

固定07コードに従い、中間層のhidden stateにモデルの最終正規化 $N_m$ を適用し、出力ヘッド $W_m$ で語彙空間へ投影した。最終層の取得済みhidden stateには正規化が既に適用されているため、再正規化しなかった。語彙トークン $v$ に対する層別対数確率を

$$
\log p_{m,\ell}(v\mid u)=
a_{m,\ell,v}(u)-\log\sum_{v'\in\mathcal V}\exp(a_{m,\ell,v'}(u)),
$$

$$
a_{m,\ell}(u)=
\begin{cases}
W_mN_m(h_{m,\ell}(u)), & \ell<L_m,\\
W_mh_{m,\ell}(u), & \ell=L_m
\end{cases}
$$

と定義する。ここで $u$ はトークン化された入力系列、$\mathcal V$ は語彙集合である。

先頭スペースを付した概念名を特殊トークンなしでトークン化し、候補文字列 $T=(t_1,\ldots,t_K)$ を得た。複数トークンの概念についてはteacher forcingで先行トークンを与え、各位置の対数確率を測定した。

$$
g_{m,\ell}(T\mid u)=
\frac{1}{K}\sum_{k=1}^{K}\log p_{m,\ell}(t_k\mid u,t_{<k}).
$$

主指標はX/Yの平均対数確率の差である。

$$
\operatorname{Lens}_{mi\ell}(u)=
g_{m,\ell}(T_{X_i}\mid u)-g_{m,\ell}(T_{Y_i}\mid u).
$$

補助指標としてトークンごとの対数確率の合計の差も算出した。平均化は概念名のトークン数による影響を軽減するが、語彙頻度等の影響を完全に除去するものではない。これは複数トークンのteacher-forced Logit Lensであり、Probeとは異なる読み出しである。

### 2.5 生成回答の意味的距離

各回答 $R_{mijck}$（$k=1,\ldots,5$）を同じMPNetで埋め込み、Xの定義文、Yの定義文、Cue原文との距離を測定した。主指標を回答–X距離とし、5回答の平均を入力単位の指標とした。

$$
\overline{d}_{RX,mijc}=\frac{1}{5}\sum_{k=1}^{5}d(R_{mijck},D(X_i)).
$$

同様に $\overline d_{RY}$ と $\overline d_{RC}$ を定義した。距離の主分析では5回答すべてが有効な入力を用い、空回答・欠測をゼロに置き換えなかった。明示的言及率、空回答率、生成長、近似形式適合率等は補助指標とした。埋め込み距離は意味的関連性の操作的指標であり、概念の意味的同定を完全に代替するものではない。

### 2.6 統計解析

以下では、モデルと指標を固定し、$y_{ijc}$ を各Cue・条件の測定値とする。内部指標は最終層Probe_zおよびLogit Lensを主とし、生成回答は平均回答–X距離を主とする。距離と対応付き指示効果との関連（RQ1）と、条件別の距離–測定値相関の差（RQ2）を区別する。

### 条件別平均と距離相関

概念ペア内で条件別平均を算出し、ペアを等重みで集約した。

$$
\bar y_c=\frac{1}{n}\sum_{i=1}^{n}
\frac{1}{n_i}\sum_{j=1}^{n_i}y_{ijc}.
$$

条件ごとに、各ペア内のCue–X距離と指標のSpearman順位相関を求めた。

$$
\rho_{ic}=\rho_S(\{d_{X,ij}\}_j,\{y_{ijc}\}_j),\qquad
\bar\rho_c=\frac{1}{n}\sum_{i=1}^{n}\rho_{ic}.
$$

Spearman相関は平均順位を用いた順位変数のPearson相関として定義される。定数系列など相関が定義できない場合は欠測として扱う。上式のペア内相関の平均と、全Cueを連結したプール相関は異なる推定対象である。

### 指示効果と距離依存性

Neutral条件を基準に、正値が意図された効果方向を表すよう抑制効果 $E^A_{ij}$ と促進効果 $E^P_{ij}$ を定義した。

$$
(E^A_{ij},E^P_{ij})=
\begin{cases}
(y_{ijN}-y_{ijA},\ y_{ijP}-y_{ijN}), & \text{internal},\\
(y_{ijA}-y_{ijN},\ y_{ijN}-y_{ijP}), & \text{distance}.
\end{cases}
$$

各Cueで同じ刺激の条件差を計算した。抑制効果の距離依存性は、$d_X$ と $E^A$ のプールSpearman相関、およびペア内相関で評価した。比較概念Yへの距離を調整する偏Spearman相関と、概念ペア固定効果回帰を補足した。

$$
E^A_{ij}=\alpha_i+\beta_X d_{X,ij}+\beta_Y d_{Y,ij}+\epsilon_{ij}.
$$

$\alpha_i$ はペア固定効果である。標準誤差は概念ペアでクラスタ化した。加えてペア別の調整済み回帰傾きの符号を用いた符号検定を実施した。プール相関の95%信頼区間は概念ペアを再標本化するクラスターブートストラップ2,000回で推定した。探索分析ではLOWESS（frac=0.25）を記述的可視化に用いた。Resultsに仮配置した距離の図は区間別集計であり、最終図の作成条件は元の作図コードと照合して記載する。

### モデル間比較・X/Y選択性・平均効果の非対称性

Notebook 12では指標ごとに3モデル×3条件すべてが有限なCueを対応させ、RX/RYについては両距離の共通有効マスクを使用した。最低8 Cueを必要とした。プール相関のモデル間差は同じ概念ペアを両モデルに再標本化する対応付きクラスターブートストラップ2,000回で推定し、各再標本で順位を再計算した。中心化分布による近似両側pを算出した。

ペア単位の対応差に対しては両側1標本t検定、5,000回のpercentile bootstrap CI、符号検定、および標準化対応差を算出した。

$$
t=\frac{\bar v}{s_v/\sqrt{n}},\qquad
d_z=\frac{\bar v}{s_v}.
$$

ここで $v_i$ は対応差、$s_v$ はその標本標準偏差である。X/Y選択性は同一Cueの回答距離に基づくX方向の効果とY方向の効果の差で、平均効果と $d_Y$ 調整済み傾きの双方を検討した。平均効果の非対称性は $E^A-E^P$ と定義した。これは絶対値差ではない。

主要検定族をA（モデル間差）、B（X/Y選択性）、C（非対称性）に分け、主要・副次、符号検定をそれぞれ別族としてBH補正した。信頼区間は多重比較補正前の点別区間である。

### 距離依存性の変調とその非対称性

条件別相関の符号を揃えるため、内部指標では $r_{ic}=-\rho_{ic}$、回答距離では $r_{ic}=\rho_{ic}$ とした。促進による相関弱化量 $W_i$、抑制による相関増強量 $S_i$、変調の非対称性 $D_i$ を

$$
W_i=r_{iN}-r_{iP},\qquad
S_i=r_{iA}-r_{iN},\qquad
D_i=S_i-W_i
$$

と定義した。$r$ は絶対値ではなく符号を統一した相関である。$W_i>0$ は促進による相関弱化、$S_i>0$ は抑制による相関増強、$D_i>0$ は増強量が弱化量を上回ることを表す。これらとモデル間のW/D差についてペア単位の両側t検定、10,000回のペアbootstrap CI、全45検定一括BH補正を行った。$D$ は平均効果の非対称性とは別の量であり、相関変化が回帰傾きの変化と同義であるとは限らない。

### 近距離での抑制逆転

各ペア内の相対順位に基づく5区分と、全ペア共通の絶対距離幅0.1の区分を用いた。1ペア・1区間あたり最低3 Cue、各区間最低20ペアを必要とし、区間内ペア平均を等重みで集約した。平均抑制効果が正か負かを別々の片側t検定で評価し、距離区分種別・検定方向ごとにBH補正した。個々のCueで負の効果が生じる割合も記述した。非有意は同等性を意味しない。

### 層別分析

内部指標について上記の条件別平均、条件別相関、抑制・促進効果、非対称性、効果と距離のペア内相関を各層で算出した。層別の距離依存性は例えば

$$
\bar\rho^A_{m,\ell}=
\frac{1}{n_{m,\ell}}\sum_i\rho_S(d_{X,i},E^A_{mi\ell})
$$

と表される。相対深度は $\ell/L_m$ と定義した。主分析は共通131ペアを固定し、層ごとのProbe独立検証合格集合で感度分析した。最低8 Cue、20ペアを必要とし、2,000回のペアbootstrap CI、6種類の推定対象の両側t検定、分析scope別BH補正を行った。相対深度75%での区分とピーク層の比較は事後的な記述分析であり、変化点推定やピークと最終層との差の直接検定ではない。

### 多重比較

Benjamini–Hochberg法（Benjamini and Hochberg, 1995）で検定族ごとの偽発見率を制御した。昇順に並べたp値 $p_{(k)}$ に対して補正値は

$$
q_{(k)}=\min\left(1,\min_{j\ge k}\frac{M}{j}p_{(j)}\right)
$$

で与えられる。通常の結果判定は補正後 $q<0.05$（Probe合格は規定の $q\leq0.05$）。未定義pの扱いおよび検定族は各Notebookの実装に従った。Bootstrapの独立単位は原則概念ペアとしたが、ペア間の概念共有・カテゴリ内依存には留意する。

### 2.7 再現性と分析上の位置づけ

実験データ・コード・モデルrevision・入力・設定を固定したcommitおよびmanifestで管理した。統合データは固定Phase 10成果物（27b5ceb98ef7d2b05447465b4a16a1d4358d7643）を使用し、Notebook 11/12では新規推論を行わず保存済み測定値を解析した。全体は探索的研究として記録されており、事前登録済みの確認的仮説検定とは区別する。Probe合格による選択、監査の未完了、埋め込み・内部読み出しの測定限界、同一モデル系列に限定される点を明記する。

## 執筆メモ（本文外）

- [実験プロトコル](../main_experiment/reports/2026-12-28/experiment_protocol.md) と [統計結果台帳](../main_experiment/reports/2026-12-28/statistics_reference.md) を正本の出所として使用。
- Logit Lensの式・Probe生スコアの式・単一user messageは固定07のコード（commit 4dcd7c876bf87c8538a4c49e2e91710e8607b5c7）を直接照合した。
- 03学習時の具体的solver・正則化・説明文テンプレート、01/02の実際の除外件数、各runのライブラリ・GPU、独立確認の標本数分布は固定資料から追記する。
- 原CSV全行とF以降のローカル追記コードは未再取得。個別推定量の正確なp・CIは原CSVで確認する。
- 旧稿の25概念・2条件・Holm/混合効果モデルは旧計画であり、新実験で実行した手法として記述しない。
- 数式の記号は本稿用に統一した。最終稿ではページ制限に応じて補助分析を付録へ移す。
