# Derivative Analysis

派生関係は有向edge `source -> target` として記録する。

## Relation types

`fork_of | reimplementation_of | fine_tuned_from | merged_from | quantized_from | converted_from | adapter_of | distilled_from | trained_on | inspired_by | extends | packages | mirrors`

未知の関係は `relation_type` を拡張してよいが、既知enumへ無理に押し込まない。

## Required edge fields

- source and target Artifact IDs
- relation type and status
- concrete changes
- stated or inferred purpose of changes
- inherited properties
- lost or weakened properties
- axis-level effects: `improved | maintained | degraded | unknown`
- Evidence IDs and uncertainty

単なる形式変換、圧縮、名称変更を改善とみなさない。親を越えた主張は、同一条件の測定または具体的な設計差で支える。源流であることも品質優位を保証しない。

cycle、複数親、欠損親を許容して可視化する。系譜の不明点を推測で接続しない。
