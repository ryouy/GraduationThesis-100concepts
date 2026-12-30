# 最新統合稿の採用図（6ページ版）

| 図 | ファイル | 内容 |
|---|---|---|
| 1 | [fig1_probe_conditions.svg](fig1_probe_conditions.svg) | 3B Probe 条件別曲線のみ |
| 2 | [fig2_response_conditions.svg](fig2_response_conditions.svg) | 3B 回答距離 条件別曲線のみ |
| 3 | [fig3_asymmetry_slope.svg](fig3_asymmetry_slope.svg) | 非対称性 W/S |
| 4 | [model_suppression_logit.svg](model_suppression_logit.svg) | 元のモデル比較PNGのLogit Lens部分 |
| 5 | [layer_condition_logit.svg](layer_condition_logit.svg) | 3B Logit Lens 条件別層相関 |
| 6 | [layer_effect_logit.svg](layer_effect_logit.svg) | 全3モデル Logit Lens 抑制効果・距離相関 |

図1・2・4は既存実測画像の切り出し、図5・6は既存原CSV由来SVGのLogit Lens部分を使用。曲線の数値・CIは変更していない。Web用SVGはローカルPDFの図と同じデータだが、描画・切り出しは異なる。旧図は保持。

## 旧版の記録

# 暫定図 — Report1228.pdf (2026-12-28)

> **最新版（2026-12-30）の統合原稿は採用6図。** 旧図は保管する。

報告PDFに埋め込まれたグラフ12枚をPNGとして抽出。再作図・数値変更なし。英語版・日本語版の[Results](../results.md)で同じ画像を参照する。Figure 3は原CSVから英語ベクター図へ差し替え済み。Figure 1・2は元画像の実測グラフ部分を抽出して英語軸ラベル付きの上下2パネルに再配置した。Figure 4は層別原CSVからベクター再作図した。全図は幅85mmの1段幅想定。

| ファイル | PDFページ | Git blob SHA-1 | 卒論8ページ版 |
|---|---:|---|---|
| [fig1_internal_0.5B.png](fig1_internal_0.5B.png) | 2 | `2520a72a38fd84a23d03e19952db9a3e2fb4627c` | 保管・補助資料 |
| [fig1_internal_1.5B.png](fig1_internal_1.5B.png) | 9 | `6470dbda8c8ad84da615aa5c2fa0627d1dd7893a` | 保管・補助資料 |
| [fig1_internal_3B.png](fig1_internal_3B.png) | 9 | `38d95c1f4371fc8f621da8acd161d151dc7d9f6c` | 保管・補助資料（旧Figure 1） |
| [fig1_probe_stacked.svg](fig1_probe_stacked.svg) | 元図のProbe部分を上下配置 | — | **【卒論採用】 Figure 1** |
| [fig2_response_0.5B.png](fig2_response_0.5B.png) | 3 | `f4af4e64481f27f99d355f6e8bd9f8a9030492d0` | 保管・補助資料 |
| [fig2_response_1.5B.png](fig2_response_1.5B.png) | 3 | `30e9a003bec126b5867df75e42b3007b8e398b8b` | 保管・補助資料 |
| [fig2_response_3B.png](fig2_response_3B.png) | 4 | `7fb1ef8cc6bedf23ea2e42b874c28364d059b2a5` | 保管・補助資料（旧Figure 2） |
| [fig2_response_stacked.svg](fig2_response_stacked.svg) | 元図を上下配置 | — | **【卒論採用】 Figure 2** |
| [fig3_asymmetry.png](fig3_asymmetry.png) | 5 | `22a2be4c565a2d9bea257e25991483bc37fdb60f` | 保管・補助資料（旧Figure 3） |
| [fig3_asymmetry_slope.svg](fig3_asymmetry_slope.svg) | 原CSVから再作図 | — | **【卒論採用】 Figure 3** |
| [fig4_model_comparison.png](fig4_model_comparison.png) | 6 | `fb24ab2b897fa99df5a7fcccd5007d179f45fe36` | 保管・補助資料 |
| [fig5a_layer_0.5B.png](fig5a_layer_0.5B.png) | 10 | `55d19df0a782a35f446c1ca7f5c568413b0993b5` | 保管・補助資料 |
| [fig5a_layer_1.5B.png](fig5a_layer_1.5B.png) | 10 | `546de72f065e4b5a3ea543f3ce6a4209a7f1d22e` | 保管・補助資料 |
| [fig5a_layer_3B.png](fig5a_layer_3B.png) | 7 | `cb2fc2aa4f9ae1c61aec304b5e891f9c6539d5a2` | 保管・補助資料 |
| [fig5b_layer_dynamics.png](fig5b_layer_dynamics.png) | 8 | `aa2f600cc82deb260e309f066f338f17c96b7595` | 保管・補助資料（旧Figure 4） |
| [fig4_layer_stacked.svg](fig4_layer_stacked.svg) | 原CSVから再作図 | — | 保管（旧Figure 4） |

図1・2は第一の柱、図3は第二の柱、図4・5・6は補完的分析。新Figure 3は案Aの傾き図（幅85mm、高さ53mm、3パネル共通縦軸）。[作図元CSV](fig3_source.csv)のF1/F2（各131ペア）を使用し、F3の直接検定を本文に記載。見やすさのため図中のCIは省略。旧PNGの数値・画像は変更していない。

Figure 1・2：幅85mm、高さ97.5mm。元PNGの曲線・信頼区間・凡例を保持し、Probeのみ（Fig.1）および回答距離（Fig.2）を上下に配置。ビン別CSV未取得のためプロット部分はラスター画像を内包するSVGであり、数値を画像から推定して再描画していない。Figure 4：幅85mm、高さ71mm。common131、suppression_rho、全176層×指標・モデルの原CSV値（[作図元CSV](fig4_source.csv)）を用い、上下パネルの軸範囲・凡例を共有。帯は原CSVの95% CI。

## 2026-12-30：6ページ統合稿の採用図

| 図 | ファイル | 作図元 |
|---|---|---|
| 1 | [fig1_probe_stacked.svg](fig1_probe_stacked.svg) | 既存採用図 |
| 2 | [fig2_response_stacked.svg](fig2_response_stacked.svg) | 既存採用図 |
| 3 | [fig3_asymmetry_slope.svg](fig3_asymmetry_slope.svg) | 既存採用図 |
| 4 | [model_size_comparison.svg](model_size_comparison.svg) | [数値・95% CI 18行](model_size_source.csv)：P19報告表・F3原CSV |
| 5 | [layer_condition.svg](layer_condition.svg) | [原CSV抽出216行](layer_condition_source.csv)、common131、3B、3条件 |
| 6 | [layer_effect.svg](layer_effect.svg) | [原CSV抽出176行](layer_effect_source.csv)、common131、3モデル |

図5・6は最新版PDFと同一の原CSV行・平均・点ごとの95% CIを使用したWeb閲覧用SVG。PDFの組版用図そのものではなく、同じデータを同じ2パネル構成・配色で再描画したもの。数値の変更はしていない。


Figure 4：モデル規模比較の専用図。上段は抑制効果とCue–X距離のプールSpearman相関（P19の報告表を使用。原出力CSVではなく報告値）、下段はF3の平均非対称性 D=S−W（12_F_modulation_tests.csvの9行）。どちらも点別95% CIを誤差棒で表示する。PDFとWeb用SVGは同じ18点・信頼区間・配色・2パネル構成を使用するが、描画実装が異なる。モデル間の有意差は本文の対応比較に基づく。
