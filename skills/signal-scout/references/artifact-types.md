# Artifact Types

主型と副型を許す。分類が不確実なら複数型で評価し、型により結論が変わる箇所を明記する。

| 型 | 実体確認 | Completion / Good Stasis | 主な失敗 |
|---|---|---|---|
| code / tool | source、release、tests、dependency、runtime | 目的閉包、再現可能、安定境界、残課題が意図的 | demoのみ、壊れた導入、危険な依存、説明と実体不一致 |
| model / adapter / quantization | weights、config、card、base、dataset、runtime | 目的条件で再現、系譜と制約が明確 | 親不明、汚染、条件違い比較、品質劣化、権利不明 |
| theory / specification | 原文、定義、境界、反例、引用 | 問題、概念、予測/含意、限界が閉じる | 用語だけ、反証不能、循環、未解決を完成と偽装 |
| paper / experiment | 本文、手法、data、code、結果 | 再現条件と限界が明確 | cherry-pick、追試失敗、claim過大 |
| workflow / prompt / skill | instructions、inputs、outputs、examples、gates | 実行条件と停止条件が明確 | 要約だけ、検収不能、環境依存を隠す |
| dataset / benchmark | provenance、schema、license、split、contamination | 目的適合、由来と偏りが追跡可能 | leakage、同意/権利不明、代表性不足 |
| package / format / protocol | spec、implementation、compatibility、versioning | 相互運用と安定性が確認可能 | 名前だけ互換、破壊的変更、single-vendor lock-in |
| design / method / knowledge artifact | 正本、構造、examples、revision rationale | 利用目的を過不足なく満たす | 表層的、根拠欠損、運用不能 |

## Completion test

1. 目的が明示され、その目的内で問題が閉じているか。
2. 必須構成が実在し、説明と実体が一致するか。
3. 失敗条件、非目標、既知欠点が示されているか。
4. 追加変更がないことに合理的価値があるか。
5. 安定させる層と更新すべき層が分離されているか。

`good`: 目的閉包と安定理由が証拠付き。`bad`: 未完・破損・放棄の兆候。`mixed`: 安定部分と停滞部分が共存。`unknown`: 証拠不足。
