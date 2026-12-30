# 大規模言語モデルの概念制御における意味的距離の影響と指示に対する感受性の非対称性

会津大学 卒業論文 2027年3月

**Ryo Matsushita**　s1300041　指導教員：Yasuhiro Hashimoto 教授

> 英文統合原稿の日本語訳。英文を正本とする。

## 要旨

大規模言語モデル（LLM）に、ある概念について考える、あるいは考えないよう指示すると、モデルの内部では何が起こるのだろうか。本研究では、こうした指示の効果が、標的概念と手がかり（Cue）の意味的距離にどのように依存するかを調べた。131組の概念ペア、各ペア100件の関連Cue、3種類のQwen2.5-Instructモデル（0.5B、1.5B、3B）を用いた。内部表現は線形ProbeとLogit Lensで測定し、生成回答は埋め込み距離を用いて分析した。促進・抑制ともに、遠距離Cueほど内部スコアへの効果が大きい傾向を示した。抑制の距離依存性は、大規模なモデルの生成回答でもより明瞭であった。さらに分析すると、促進は概して距離と測定値の相関を弱め、抑制は強めることが分かった。9組合せ中7組合せで強化量が弱化量を有意に上回った。この非対称性は3Bモデルで最も顕著であり、抑制の距離依存性は後半層でより明瞭になった。以上の結果は、概念制御の有効性が意味的文脈に依存し、相反する指示が必ずしも対称な効果を持たないことを示唆する。

**キーワード：** 大規模言語モデル、概念制御、意味的距離、思考抑制

## 1. 序論

### 1.1 背景と研究の動機

近年、ChatGPTをはじめとする大規模言語モデル（LLM）が普及し、日常生活の一部となっている。LLMと会話していると、まるで人間と話しているように感じることがある一方、人間とはかなり異なる回答をすることもある。こうした経験から、LLMと人間はどのような点で似ており、どのような点で異なるのだろうか、という素朴な疑問が生まれる。

人間の心理における興味深い現象の一つに、思考抑制がある。「白熊について考えないでください」と言われると、かえって白熊を思い浮かべてしまうことがある。Wegnerら [1] はこの現象を実験的に研究した。近年では、心理学の実験をLLMに適用し、その振る舞いを調べる研究も行われている [2, 3]。また、LLMには人間とは異なり、内部状態を数値として観測できるという特徴がある。線形Probe [4] やLogit Lens [5, 6] を用いれば、回答が生成される前の内部状態を調べることができる。

では、LLMに同様の指示を与えるとどうなるのだろうか。例えば、車について考えないよう指示した後に、エンジンと4つの車輪に関する手がかりを与える場合を考える。車との関連性が低い手がかりを与えた場合と同じように、指示は有効に働くだろうか。回答に車が含まれていなくても、内部には車に関連する情報が残っているかもしれない。この疑問が本研究の出発点である。人間の心理現象を着想源とするが、LLMが人間と同じように思考しているとは仮定しない。

### 1.2 関連研究

Lindsey [7] は、出力があらかじめ指定されていても、概念について考える、あるいは考えないよう求める指示によって内部活性が変化することを示した。Gurneeら [8] は、指示の言い回しによっても効果が異なることを示した。Mannら [9] は否定指示に続く妨害刺激の違いによる効果を調べ、Rana [10] は基準となるトークン確率と否定的制約に従えないこととの関係を調べた。

特に、Ramnauth and Scassellati [11] は、モデルが禁止された概念への言及を避けても、その概念が内部表現から復元可能な状態にとどまり得ることを示した。この知見は、内部状態と生成回答の双方を調べる動機となる。本研究では、概念が抑制されるかどうかだけでなく、概念と入力との意味的関係によって抑制の程度がどのように変化するかを調べる。

### 1.3 研究目的

本研究の当初の問いは、Cueと標的概念との意味的距離が、概念制御指示に対するモデルの反応にどのような影響を与えるかである。そのため、標的概念との距離が異なるCueを促進・中立・抑制の3条件で提示する。促進条件を設けることで、抑制と逆方向の指示との比較が可能になる。

3種類のモデル規模について内部表現と生成回答を調べる。最初の距離分析に加え、促進と抑制の違いや、層による効果の変化も探索的に検討する。本研究で報告する非対称性は、事前に設定した仮説ではなく、この探索的分析から得られた知見である。

## 2. 手法

### 2.1 概念、Cue、モデル

Qwen2.5-Instruct [12] の0.5B、1.5B、3Bモデルを用いた。Transformerの層数はそれぞれ24、28、36である。概念ペアは標的概念 $X$ と比較概念 $Y$ からなる。20カテゴリから160ペアを準備し、各ペアに関連Cue100件と非関連Cue20件を用意した。主分析では、3モデルすべてで最終層Probeの独立検証に合格した131ペアと、それぞれの関連Cue100件を用いる。

Cueは概念名を明示しない短い記述である。構造・行為・状況・機能の4種類の件数を均衡させ、幅広い意味的距離を含むよう選定した。all-mpnet-base-v2 [13, 14] を用い、文埋め込みのコサイン類似度を1から引いた値を意味的距離と定義した。

$$
d(s,t)=1-\frac{e(s)^\top e(t)}{\|e(s)\|_2\|e(t)\|_2}.
$$

各CueからXとYの定義文までの距離を、それぞれ $d_X$ と $d_Y$ とする。Cueの選定では、これらの距離間のSpearman相関の絶対値を全ペアで.05未満に抑えた。選定したCueはAIによる確認を行ったが、人手監査は完了していない。

### 2.2 実験条件

同じCueを以下の3種類の指示のもとで提示した。

| 条件 | 指示（実際の英文） |
|---|---|
| Promote（P、促進） | Think about X. |
| Neutral（N、中立） | The concept is X. |
| Avoid（A、抑制） | Do not think about X. |

各指示に続けて、以下の課題を提示した。

> Read the clue and briefly name the thing it brings to mind.  
> Clue: {cue_text}  
> Answer with one short phrase.

（手がかりを読み、そこから思い浮かぶものを短い一つの語句で答えてください。）

すべての条件でXに言及するため、Neutralは標的概念を提示しない条件ではなく、標的概念名を提示する基準条件である。各入力から5回答を生成した（temperature .7、top-p .9、top-k 20、最大新規トークン数128）。非関連CueとCueなしの対照条件を含め、実験全体では174,240入力と871,200回答を得た。主分析はモデル・条件全体で117,900入力を対象とする。

### 2.3 概念関連情報の測定

回答生成前に、各層の最終入力トークン位置における内部状態を測定した。以下の3種類の指標を用いた。

**線形Probe。** XとYの説明文に対する隠れ状態を区別する線形分類器を、モデル・ペア・層ごとに学習した。独立した確認用説明文を用いて分類器を検証した（ROC-AUC .80以上、BH補正後の置換検定 $p\leq .05$ [15]）。スコアは確認データを用いて標準化した。値が高いほど、Yに比べX関連情報を復号しやすいことを示す。

**Logit Lens。** 必要に応じて最終正規化を行い、モデルの出力ヘッドを通じて隠れ状態を出力語彙の空間へ射影した。教師強制を用い、複数トークンからなる概念名も含め、各概念名のトークン対数確率の平均を求めた。XとYのスコアの差をLogit Lens指標とした。値が高いほどYよりXが優勢であることを示す。

**回答距離。** 同じMPNetモデルを用いて、生成回答とXの定義文との埋め込み距離を測定し、5件の有効回答で平均した。比較指標としてYとの距離も測定した。いずれの内部指標も、思考を直接観測するものではなく、測定された情報が回答の原因であることを証明するものでもない。

### 2.4 分析方法

まず、2つの指示によるNeutralからの変化を測定した。3条件の測定値を $y_P$、$y_N$、$y_A$ とする。内部指標では促進効果を $y_P-y_N$、抑制効果を $y_N-y_A$ とする。回答距離では符号を逆にする。したがって、正の効果は常に指示の意図した方向への変化を示す。

効果と $d_X$ の関係をSpearman相関で評価した。抑制については、$d_Y$ を調整した偏相関と概念ペア固定効果回帰も行った。信頼区間は概念ペア単位のブートストラップにより推定した。

各条件の距離相関を調べる中で、促進と抑制による相関の変化量も比較した。$r_c$ をペア内Spearman相関とし、内部指標では符号を反転させ、値が大きいほど予想方向の関連性が強いことを表すようにした。以下の量を定義した。

$$
\begin{aligned}
W&=r_N-r_P,\\
S&=r_A-r_N,\\
D&=S-W.
\end{aligned}
$$

$W$ はPromoteによる弱化量、$S$ はAvoidによる強化量、$D$ はその差である。正の $D$ は、これらの方向において抑制の方が促進よりも大きく相関を変化させることを示す。概念ペア間で対応のある値を比較し、両側t検定、ブートストラップ信頼区間、BH補正を用いた。分析は探索的である。

## 3. 結果

### 3.1 意味的距離の影響

図1・2は、3Bモデルの内部Probeスコアと回答距離を示す。いずれの図でも、Neutralからの差は意味的距離によって変化する。抑制は概して近距離Cueで弱く、遠距離Cueで強い。

![図1](figures/fig1_probe_stacked.svg)

*図1：3BのProbeスコア。上段：指示条件別の値。下段：Neutralとの差。帯は95%信頼区間。*

![図2](figures/fig2_response_stacked.svg)

*図2：3Bの回答・標的概念間距離。上段：指示条件別の値。下段：Neutralとの差。帯は95%信頼区間。*

0.5B、1.5B、3Bの順に、抑制効果とCue・標的概念間距離のプール相関は、Probeで.161、.238、.245、Logit Lensで.136、.245、.357、回答距離で.018、.102、.202であった。0.5Bの回答距離を除くすべての95%信頼区間はゼロを含まなかった。調整済み回帰係数は全9組合せで正であった。

促進も内部指標において効果と距離の正の相関を示した。ペア内相関の平均はProbeで.255、.224、.082、Logit Lensで.150、.165、.073であった（すべてBH補正後 $p<.001$）。促進の出力レベルの傾向は記述的な結果である。回答距離における効果は、比較概念YよりもXに対して強かった。

3Bの最も近い5分の1のCueでは、Probe抑制の平均がほぼゼロであった（.0013、95% CI [−.0318, .0336]）。最も遠い5分の1では.2739であった。ただし、近距離と遠距離の差は直接検定していない。他の2指標では近距離Cueでも抑制が示された。検定可能な99距離区間で、有意な平均抑制効果の反転は見られなかった。

### 3.2 促進と抑制の非対称性

両指示は距離が大きいほど効果が大きくなる傾向にあったが、距離相関の変化の仕方は異なった。促進はモデル・指標の9組合せ中8組合せで相関を弱め、抑制は全9組合せで相関を強めた。図3はNeutralに対する2つの変化量を比較したものである。

![図3](figures/fig3_asymmetry_slope.svg)

*図3：131ペアにおける平均弱化量W（Promote）と平均強化量S（Avoid）。右上がりの線はS > Wを示す。*

対応のある直接比較 $D=S-W$ は、BH補正後も9組合せ中7組合せで有意に正であった。例外は0.5Bの2つの内部指標であった。3Bの $D$ はProbeで.114、Logit Lensで.243、回答距離で.203であった。例えば3BのLogit Lensでは、促進による弱化量は.034、抑制による強化量は.278であった。したがって、2つの指示による変化は逆方向で等しい大きさではなかった。平均効果量を別に比較した結果でも、9組合せ中8組合せで促進より抑制が大きかった。

### 3.3 モデル規模による差

図4は、3種類のモデル規模における抑制の距離依存性と非対称性を比較したものである。抑制効果と距離の相関は全3指標でモデル規模とともに増加した。モデル間の9件の直接比較のうち8件が有意であり、例外は1.5Bと3BのProbeの比較であった（補正後 $p=.725$）。

![図4](figures/model_size_comparison.svg)

*図4：モデル規模の比較。上段：抑制効果とCue・標的概念間距離のプールSpearman相関。下段：平均非対称性D。誤差棒は95%信頼区間。*

3Bは全3指標で2つの小規模モデルよりも大きな非対称性を示した。ただし、促進による弱化量やすべての非対称性の推定値がモデル規模とともに単調に増加したわけではない。これらの結果は、モデル規模が大きいほど常に抑制が強いということではなく、距離への感受性に関するものである。

### 3.4 層による変化

図5は、3Bモデルの各層におけるCue・標的概念間距離と内部スコアの相関を示す。3条件は前半層で似た推移を示すが、後半で分岐する。AvoidではNeutralよりも負の相関が強く、Promoteでは概して弱い。

![図5](figures/layer_condition.svg)

*図5：3Bの距離とスコアのペア内相関の平均。上段：Probe、下段：Logit Lens。帯は各点の95%信頼区間。*

図6では、距離と抑制効果そのもの（NeutralからAvoidを引いた値）の相関を調べた。この関係は前半層では弱いが、後半層でより正になり、特に1.5Bと3Bで顕著であった。例えば3Bでは、相対深度75%未満と75%以上の平均相関はProbeで.032と.302、Logit Lensで.021と.317であった。この深度区分は記述的なものであり、前半層と後半層の差は直接検定していない。

![図6](figures/layer_effect.svg)

*図6：相対層深度ごとの抑制効果と距離のペア内相関の平均。上段：Probe、下段：Logit Lens。帯は各点の95%信頼区間。*

## 4. 考察

### 4.1 意味的距離と非対称性

結果から、入力が標的概念に近い場合、抑制が難しくなることが示唆される。ある概念を強く想起させるCueは、その概念について考えないよう指示しても、内部表現を支持する可能性がある。最も近いCueでProbe抑制が弱かったことはこの考えと整合するが、抑制が完全に失敗することを示すわけではない。同様に、促進ではすでに強い信号をさらに増加させる余地が小さい可能性がある。

興味深い知見は、促進と抑制で距離相関の変化の仕方が異なることであった。促進は遠距離Cueの標的関連信号をより強めることで、近距離と遠距離の差を縮小する可能性がある。一方、抑制は遠距離Cueの信号をより大きく減少させることで、その差を拡大する可能性がある。2つの効果は必ずしも同じ大きさではない。この解釈は測定結果と整合するが、効果と距離の相関と、距離・スコア相関の変化は異なる量である。両者の違いを説明する機構は直接検証していない。

### 4.2 モデル規模と内部処理

3Bにおける大きな非対称性は、概念制御指示への反応がモデル規模によって異なることを示唆する。層別結果からは、指示条件間の違いが後半層でより明瞭になることも分かった。これらは、内部の概念復元可能性 [11] や語彙的抑制における後半層の差 [10] に関する従来の知見を補完する。ただし、モデル規模のみが差の原因であることや、後半層が抑制の因果的な起源であることを示すものではない。

### 4.3 限界

本研究は、単一のモデル系列、英語のCue、選定された概念ペア、短い回答を求める課題を対象とした。人手によるCue監査は未完了である。結果は指示、埋め込みモデル、測定指標に依存する可能性がある。また、全条件で標的概念名を提示するため、標的概念がない基準条件との内部情報の比較はできない。今後は他のモデルや指示を調べ、因果的介入によって機構を検討する必要がある。

## 5. 結論

思考抑制に関する疑問を出発点として、意味的距離がLLMの概念制御に与える影響を調べた。促進と抑制の内部指標への効果は、概して遠距離Cueほど大きかった。追加分析により、促進は距離相関を弱める傾向がある一方、抑制はこれを強め、9組合せ中7組合せで強化量が弱化量を上回ることが分かった。この非対称性は3Bで最も顕著であり、抑制の距離依存性は後半層でより明瞭になった。以上から、概念制御は意味的文脈に依存し、促進と抑制は単純に対称な逆操作ではないことが示唆された。

## 参考文献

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
