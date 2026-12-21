# X–Y意味的距離による候補選定仕様

**状態: 実装済み・Colab本実走未検証。** 工程01で英語辞書風のX/Y定義文を `sentence-transformers/all-mpnet-base-v2` で埋め込み、L2正規化ベクトルから `dxy=1−cosine_similarity` を計算します。デフォルトの優先帯は0.60〜1.40、目標距離は0.85です。

監査適格候補を `(優先帯外フラグ, |dxy−0.85|, トークン差条件, トークン差, ID)` で順位付けし、元の適格性チェックは変更しません。候補に `dxy`, `xy_distance_target_error`, `xy_distance_policy_version` を記録します。

設定は `main_experiment/config_v0100/experiment.json` の `xy_distance_policy` で固定します。値は研究者の選択に基づく最終確認ではなく初期実装値です。確認的な統計解析に使う前に妥当性を検証してください。
