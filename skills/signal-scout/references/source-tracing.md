# Source Tracing

## Source status

`original_or_first_publication | official_implementation | author_explanation | third_party_summary | reimplementation | mirror_or_repost | derivative_or_modification | independent_similar_work`

同一成果物に複数状態を許すが、主張ごとにEvidenceを分ける。

## Evidence strength

おおむね次の順で強いが、主張との直接性を優先する。

1. 原文、公式repository、署名release、一次data
2. 作者の直接説明、再現可能な測定
3. 独立追試、公式registry metadata
4. 専門家評価、利用報告
5. 二次要約、検索snippet、人気信号

各EvidenceにURL、種別、取得日時、公開日時、claim、locator、quote/summary、confidence、contradicts、limitationsを持たせる。引用は必要最小限にする。

## Origin procedure

1. 固有文言、旧称、著者名、識別子、日付を抽出。
2. より古い候補と公式/著者資料を探索。
3. 公開日時と内容同一性を確認。
4. mirror、fork、転載、再実装、独立類似を分ける。
5. 確定できない場合は候補を並べ、未確定理由を保持。

削除、非公開、リンク切れの場合は引用元、archive、package metadata、commit、DOI、著者資料などの代替経路を使う。未発見を不存在にしない。

矛盾は消さず、`confirmed | supported | inferred | unknown | contradicted` として保存する。
