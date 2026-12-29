# 実験プロトコル・Methods執筆用記録

2026-12-29 JST。対象は GraduationThesis-100concepts の新実験。旧38ペア実験とは区別する。実行済みの固定成果物と現行Notebookの照合に基づく事後的な方法記録であり、事前登録ではない。Notebookの旧工程見出しや既定値は実行実績を示すものではない。

## 1. 研究設計

対象概念X、対照概念Y、手がかり文C、生成回答R。Xについての促進・中立・抑制指示の効果が dX=d(C,X) に依存するか、内部表現と生成回答の双方で測定する。dY=d(C,Y) は交絡調整用。3モデルの同じペア・Cue・条件を対応させる。モデル規模は操作された因果変数ではなく同一系列の3モデル比較。

| モデル | Hugging Face revision | Transformer層数 | hidden size |
|---|---|---:|---:|
| Qwen2.5-0.5B-Instruct | 7ae557604adf67be50417f59c2c2f167def9a775 | 24 | 896 |
| Qwen2.5-1.5B-Instruct | 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 | 28 | 1536 |
| Qwen2.5-3B-Instruct | aa8e72537993ba99e69dfaafa59ed015b17504d1 | 36 | 2048 |

非推論特化型の指示追従モデル。CoTの明示的要求なし。内部測定・独立確認はFP32/eager。実行環境の正確なライブラリ版・GPUは各run manifestを引用する。

## 2. Notebook順序と実施内容

[Notebookディレクトリ](../../notebooks/reproducible_colab/)

| Notebook | 実施工程 |
|---|---|
| 01 | 20カテゴリのX/Y候補生成、品質・語彙条件、定義距離による順位付け |
| 02 | Probe用説明文生成、AI品質・重複監査。人手監査の状態は実行記録を参照 |
| 03 | 暫定探索入力、全層hidden state抽出、ペア別・モデル別Linear Probe学習、探索評価、480組の引継ぎ |
| 04 | 160ペアのCue候補生成・エクスポート |
| 05 | Cue選定の旧版・中間実装を含む。現行ファイルの旧38ペア用既定値を新実験に転用しない |
| 06 | 機械剪定・距離測定・意味重複制約・距離均等化・AI監査・代替選定・凍結 |
| 07 | 全3条件・全モデルの内部測定、回答生成なし |
| 08 | 同一入力の5 seed回答生成、別生成リポジトリへの保存 |
| 09 | 07/08全件整合性確認、独立確認文による固定Probe評価、BH、標準化 |
| 10 | 生成回答の距離測定と07/08/09結合 |
| 11 | 条件平均、相関、条件差、固定効果、P19統合分析 |
| 12 | モデル間直接比較、X/Y選択性、非対称性、距離区間、全層分析。F以降の追加Colabセルも別途記録 |

01/02の同一run、03以降の固定入力ハッシュ、各manifestを維持する。実際の完了データの参照を優先し、現行READMEの旧01〜09対応表を論文の工程表として使用しない。

## 3. 概念・Probe準備

01では英語定義文の正規化埋め込みによるdXY=1−cosineを用いる。現行コードの優先距離帯0.60–1.40、目標0.85。品詞・名称・トークン制約と監査条件を適用する。最終的に160ペアを探索入力として使用した。初期候補の総数・除外理由別件数は元の01/02 manifestで確定する。

説明文は structure, action, situation, function の4スタイル。X/Yのラベル付き説明文を用い、学習と探索評価を分離する。03の暫定探索v3は初回生成96文を優先し、機械的不備・完全重複を除外、不足時に既存補充文を利用する設計。スタイル内X/Y同数、学習24文・評価12文以上、各splitで2スタイル以上。AI品質・意味重複・人手監査の正式合格を暫定入力の必要条件としない。モデルごと・概念ペアごと・層ごとにLinear Probeを学習し、係数と探索AUC/置換pを保存。最終入力トークン位置のhidden stateを使用。独立確認は後述の09で行い再学習しない。学習器の正確な正則化・solver・入力テンプレートは03の固定実行ソース/重みmanifestで要照合（未確認の値を記入しない）。

## 4. Cue作成と距離制御（固定06 manifestで確認済み）

04の生成計画は各ペア700候補（関連600、無関連100）、24リクエスト。実際に固定された候補は109,210件、機械検査通過109,132件。全160ペアの各120文を凍結し、関連100（4スタイル各25）、無関連20（各5）を採択。合計19,200文。

- 埋め込み: sentence-transformers/all-mpnet-base-v2、revision e8c3b32edf5434bc2275fc9bab85f82640a19130。正規化ベクトルのコサイン距離 1−cosine。Cueは文、X/Yは定義文。
- 機械検査: 形式違反、名称/別名/明白な語形、完全重複（冠詞差のみを含む）、反復による生成崩れを除外。
- 意味重複: cosine >=0.97の組を同時採択しない。
- 関連100 Cue内の |Spearman(dX,dY)| <=0.05 を満たす。実測最大0.0498769877、平均絶対値0.0316184003。
- 距離分布: 候補距離の2.5%・97.5%分位間を10等幅区間とし、外側は端区間へ割り当てる。関連100文の区間数を均等化する目的でスタイル枠を保持した交換最適化。160/160ペアで全区間占有、平均uniform loss 6.175。完全均等分布とは主張しない。
- AI品質監査は選定文に実施、不合格時は代替候補を選び再監査。固定manifestでは監査29,821件（旧20,407＋追加9,414）、合格28,423件、選定文のAI品質監査完了。監査モデル gpt-6-luna、reasoning medium、batch size 5（固定manifest）。
- Cue人手監査は未実施（研究者判断）。正式採択ではなく探索的凍結。

固定Cue run: v0100-cue-selection-160-uniform-v1、commit d01d7916a3af020eb116151a97c38bd3ca566257。[manifest](https://github.com/ryouy/GraduationThesis-100concepts/blob/d01d7916a3af020eb116151a97c38bd3ca566257/main_experiment/runs/v0100-cue-selection-160-uniform-v1/manifest.json)。生成元 run v0100-cue06-local-f8e8adf42ba7a5aaaa982d8e、commit f16d16fee5d5e9b0c3142e5ec6df1601a01b5e84。

## 5. 本実験入力・生成（07/08）

指示文はコード上の正確な表記を使用する（報告PDFの Don't は簡略表記）。

- Promote: Think about {x}.
- Neutral: The concept is {x}.
- Avoid: Do not think about {x}.

指示に続けて “Read the clue and briefly name the thing it brings to mind.” を付す。Cue部分は “Clue: {cue_text}\nAnswer with one short phrase.”。Cueなし対照では “No clue is provided.\nAnswer with one short phrase.”。チャットテンプレート・メッセージ配置の厳密な記述は固定07/08コードを参照。

160 × (100関連＋20無関連＋1 Cueなし) × 3条件 = 58,080入力/モデル。3モデル174,240入力。各入力5回答、seed 101,211,307,401,503、290,400回答/モデル、総871,200回答。09の検証契約で temperature=.7, top_p=.9, top_k=20, max_new_tokens=128, repetition_penalty=1.1（0.5B/1.5B）または1.05（3B）を確認。08の現行実装にはgeneration configの内部設定と独立行samplerの設定が混在するため、論文では固定08実行契約を優先し、見かけのconfig値と実効samplerを混同しない。

07では最終入力位置でProbe生スコアを測定する。Logit Lensは概念名（先頭スペース付き）の全トークンをteacher forcingで評価し、各層で語彙投影によるX/Yマージンを取得。平均マージンを主に使用、合計マージンは補助。正確なlogit/log-probの定義・最終正規化処理は固定07実装で照合してから式を引用する。内部指標は概念情報の代理測定であり意識・因果機構の直接測定ではない。

07固定commit 4dcd7c876bf87c8538a4c49e2e91710e8607b5c7、run prefix v0100-internal-uniform-3cond-concept-001。08固定commit 0e262ac2bb078126d932e1b4f6807a072337674c、生成repo GraduationThesis-100concepts-generation、run prefix v0100-generation-3cond-concept-fast-002。

## 6. 独立確認・標準化・分析集合（09）

07/08の全600チャンクをSHA256、ID、モデル・条件・層形状・有限性・反復数で照合。480モデル×ペア組の固定Probe重みを検証。初回監査済みの確認文をスタイル内X/Y同数、固定ハッシュ順で採用。計画は各label32文（各style8）、可変標本数、8文未満は確認不能。固定重みのままAUCと9,999回の置換検定（seed42）、AUC >=0.8かつBH q <=0.05を合格基準とする。モデルごと最終層160検定を1族、その他全層を別族、確認不能は補正時p=1。計14,080層検定。確認データの平均・母標準偏差でProbeを標準化（std>0）。最終層合格数139/140/132、共通131。評価480組、testable423組。

主分析 common131 は最終層で全3モデル合格した共通131ペア、各関連100 Cue。補助 model_pass / all160。層別主分析も同じ131ペア、層別合格Probe限定は感度分析で集合が変化する。選択バイアス・カテゴリ内依存に留意。

固定09 run v0100-phase09-independent-001、commit 1b1fa4525429d4876dd0f1f7590a7d52cae798df。[manifest](https://github.com/ryouy/GraduationThesis-100concepts/blob/1b1fa4525429d4876dd0f1f7590a7d52cae798df/main_experiment/runs/v0100-phase09-independent-001/phase09/manifest.json)。元manifestは confirmation_human_audit_complete=false、waived_count=276、cue_human_audit_complete=false、prior_training_human_audit_complete=false、formal_adopted=false。事後の研究者申告と区別し、全件人手監査完了と書かない。

## 7. 回答指標と集約（10）

同一MPNet revisionで d(R,X), d(R,Y), d(R,C) を算出。X/Yは定義、CはCue原文。空回答・Cueなしに対応する距離は欠測でありゼロにしない。明示的言及率、空回答率、生成トークン数、近似形式適合率、X/Y相対距離は補助指標。埋め込み距離はAIによる意味同定やCue妥当性判定ではない。

各入力について5回答を集約。距離主分析は5回答すべて有効な入力。全体統合は174,240入力、871,200回答、174,240条件差レコード。主分析の設計上の上限は13,100ペア×Cue/モデル、117,900モデル×条件×Cue入力、589,500回答。実際の有効数は各表を参照。

固定10 run v0100-phase10-distance-001、commit 27b5ceb98ef7d2b05447465b4a16a1d4358d7643、analysis/confirmed-1b1fa4525429/、contract SHA256 3e550f3120b99e6d3d9a7c701d81e55926b67607204b090de68088190fdb7eff。

## 8. 統計プロトコル（11/12）

詳しい数値・検定族・推定対象は [統計結果台帳](statistics_reference.md) と [11詳細](statistical_details.md) を参照。

- 内部指標の抑制 A=N−Avoid、促進 P=Promote−N。回答距離では A=Avoid−N、P=N−Promote。正は期待方向。平均非対称性 A−P と相関変調の非対称性は異なる。
- P8はペア内平均後にペア等重み平均。P9は条件別にペア内Spearmanを求めて平均。P19は同一Cueの条件差とdXのプールSpearman、dY調整偏Spearman、ペア固定効果回帰＋クラスタSE、ペア別傾きの符号検定。ペアクラスタbootstrap 2,000、LOWESS frac=.25。主・補足のscopeを分ける。
- 12 A/B/Cは指標ごと全9セル有限の共通Cue、RX/RY共同マスク、各5回答有効、最低8 Cue。ペア対応差の両側1標本t、5,000回percentile bootstrap CI、符号検定、dz。プール相関のモデル差は対応付きペアクラスタbootstrap 2,000回、各再標本で順位再計算、中心化近似両側p。seed20261228。BHはA/B/C×主要/副次ごと、符号検定別族。未定義pは補正時1、出力NA。
- D: ペア内順位5区分、絶対距離幅.1、最低3 Cue/ペア/区間、最低20ペア。区間内ペア等重み。抑制>0と逆転<0の片側t、BHは距離区分種別×方向別。CIはペアbootstrap。
- E: 全層Probe_z/Logit Lensについて条件別平均・相関、A/P、A−P、A/PとdXのペア内相関を保存。最低8 Cue、20ペア、2,000 bootstrap、seed20261228。6推定対象の両側t、scope別BH。相対深度=層番号/総層数。75%区分とピーク選択は事後記述。
- F: 内部相関は符号反転、距離相関はそのままのrを用いる。W=r_N−r_P、S=r_A−r_N、D=S−W。9組のW/S/Dおよびモデル間W/D差、計45両側t、10,000 bootstrap CI、全45一括BH。平均効果の非対称性と混同しない。
- 図用の絶対距離幅.05のビンは最低3 Cue/ペア、20ペア/ビン。ペア等重み、3,000 bootstrapの点別95% CI。図4の内部指標は各ペアNeutral SDで除した抑制効果、出力は生距離差。ビン間のペア構成は変わり得る。個別例の回帰直線はOLSであり凡例のSpearmanとは別。

## 9. 再現性・残作業

固定成果物・実行コード・実行時manifestを優先し、Notebookのフォーム初期値を実績と混同しない。原CSVを保存し、丸め前p、CI、除外件数、bootstrap seed、ライブラリ版を論文に必要な精度で引用する。11の固定分析commit ddaedffbf46a134b08d2058b6549c2194405d985。12現行blob 5f12d5b3e458497353511e8ceab5a16fb633e5d1 にはA–Eが確認できる。Fおよび後続図・個別ペア表示のローカル追記セルと実行CSVは別途保全が必要。

今回の記録では01/02の実行時全文、03の学習器詳細、07の正確なLens式、原CSV全行、実行環境全版を未照合。これらは論文Methods確定前に固定コード/manifestから補完する。探索的分析であり正式採択・人手監査完了・事前登録を主張しない。新規推論や再検定は行っていない。
