# Evaluation Rubrics

評価は目的・成果物型・比較条件に結び付け、`strong | adequate | mixed | weak | unknown | not_applicable` を使う。欠損を0点にしない。単一総合点を既定にせず、必要なら重み、算式、感度、欠損処理を公開する。

## Common axes

1. purpose fit
2. substance / completeness
3. evidence strength
4. reproducibility / inspectability
5. source proximity
6. derivative quality
7. reliability / stability
8. safety / security
9. license / provenance
10. compatibility / operational cost
11. uncertainty / counterevidence resilience

人気、star、like、download、citation、更新頻度、作者の肩書は文脈信号であり品質軸ではない。

## Theory-specific axes

1. problem definition
2. conceptual clarity
3. internal consistency
4. explanatory power
5. boundary conditions
6. falsifiability / counterexamples
7. distinction from prior art
8. operational implications
9. evidence and criticism engagement

静的理論を保守頻度だけで減点しない。Codeの再現性とTheoryの反証可能性を同じ式で混ぜない。

## Origin, refinement, completion

それぞれを独立に判定する。

- Origin: 初出・著者・公式実装への近さと確度。
- Refinement: 目的に対して親から改善された点と失われた点。
- Completion: 宣言した目的が過不足なく閉じている度合い。

源流が弱い実装、完成度が高い派生、源流だが未完成、更新がない完成理論はいずれも成立しうる。

## Comparative rules

- 同一条件でない比較は差を列挙し、順位を確定しない。
- `unknown` と `weak`、`not_applicable` を分離する。
- 各評価にreasoning、Evidence ID、confidence、unknowns、comparison conditionsを持たせる。
- 支持証拠と矛盾証拠を同じassessmentへ結び付ける。
