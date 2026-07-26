# Search Strategy

## Objective Brief

探索前に次を埋める。

| 項目 | 内容 |
|---|---|
| decision | この調査で支える判断 |
| users / use case | 利用者と実際の利用場面 |
| required / optional | 必須条件と加点条件 |
| constraints | 技術、環境、計算資源、予算、期間、互換性 |
| rights / safety | ライセンス、データ由来、規制、安全性 |
| artifact types | 欲しい成果物の主型・副型 |
| scout intent | source / derivative / quiet / completion / build grounding |
| priority axes | 目的上重要な評価軸 |
| tolerated risks | 許容できる不確実性と失敗 |

採用可否を反転させる欠損だけを質問し、その他は仮定と感度を明示して進める。

## Query families

最低でも、問題、機能、入出力、既知方式、類似概念、対立概念、上位/下位概念、旧称、別名、翻訳語、著者/組織、引用文、URL、DOI、repository、package、model/dataset ID、形式、非公式名称を検討する。全項目を機械的に検索する必要はないが、省略理由は説明できるようにする。

## Cross-source loop

各巡回で新しい固有名、識別子、引用、親成果物、依存、著者を抽出し、別の情報源へ渡す。結果の重複ではなく、新しい関係または反証が増えなくなるまで反復する。

人気順以外の経路を必ず含める。例: issue/commit履歴、依存元、引用文検索、package metadata、著者サイト、release artifact、再現報告、関連論文、モデル系譜。

## Coverage ledger

各情報源を `searched | inaccessible | not_applicable | deferred` とし、クエリ、取得日時、制限、新たに得たsignalを記録する。`inaccessible` や `deferred` を検索済み扱いしない。
