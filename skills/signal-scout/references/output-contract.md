# Output Contract

Signal Scoutは、**調査は厚く、回答は薄く**する。調査品質と表示量を連動させない。

## Layer 1: Internal Research Ledger

次の12項目はすべて内部で被覆する。これは調査漏れを防ぐ完了ゲートであり、通常回答の見出しではない。

1. Objective and Scout Mode
2. Capability and Access Limits
3. Search Scope, Queries, Sources, Retrieval Time
4. Candidate Landscape
5. Quiet Signals
6. Source / Origin Trace
7. Derivative Map
8. Completion and Stasis
9. Purpose-specific Comparative Assessment
10. Counterevidence, Risks, Licenses, Safety
11. Adoption Options and Build Grounding
12. Conclusion, Stop Reason, Unknowns, Unsearched Areas

内部台帳は `schemas/scout-run.schema.json` のArtifact、Relation、Evidence、Assessmentとcoverageを使う。Quick Scoutでも低露出探索と反証探索をゼロにしない。Deep Scoutでも形式のための一般論は足さない。

## Layer 2: Human Report

通常回答は次の二部だけにする。ユーザーの言語で返し、日本語の依頼ではラベルを一字一句この形にする。

```markdown
## 結論
[依頼への直接回答。最有力の判断と、結論を変える重要な条件だけを丁寧に2〜5文で述べる。]

## 探してきたもの

### 1. [成果物の正式名称]
- 元サイト: [GitHub / Hugging Face / arXiv / 公式サイト / PyPI / その他]
- URL: [確認に使った直接URL]
- 概要: [何であるか、依頼になぜ適するか、重要な欠点・制約・未確認事項を2〜4文で簡潔に述べる。]

### 2. [成果物の正式名称]
- 元サイト: [...]
- URL: [...]
- 概要: [...]
```

日本語以外では、意味を変えずに `Conclusion`、`Findings`、`Source Site`、`URL`、`Summary` を利用者の言語へ置き換える。フィールドを増やさない。

## Selection and Compression Rules

1. 固定件数で切らない。結論を変え得る、重複していない成果物は漏らさない。
2. 検索スニペットだけの候補を確認済み成果物として出さない。直接資料を開けない場合は、その事実を概要へ短く入れる。
3. 各成果物には、実際に確認した正本、原論文、公式配布面など最も直接的なURLを一つ置く。ミラーや検索結果URLを優先しない。
   - `github.com`、`huggingface.co`、`arxiv.org`、package registry等は、確認したプラットフォーム名をそのまま書く。
   - `公式サイト` と書けるのは、著者・運営主体・正本からの相互リンク等で公式性を確認した場合だけ。
   - URLが与えられただけで公式性を確認できない場合は、`掲載サイト` または実際のホスト名を書く。推測で `公式サイト` にしない。
4. Scout自身が複数成果物から組み立てた提案を「見つけたもの」の名称にしない。既存の単一成果物でない提案は結論内でその旨を明示する。
5. 源流、派生、反証、Completion、Stasis、ライセンス、安全性、不確実性は内部で必ず評価する。結論を変える情報だけを結論または概要へ圧縮する。
6. 通常回答へ、目的、モード、能力監査、検索語、検索履歴、候補表、低露出一覧、派生図、採点、Evidence ID、confidence、停止理由、未探索一覧、参考文献一覧、次の手順を別節として追加しない。
7. 「概要」は宣伝文ではない。成果物の実体と目的適合性を先に述べ、不利な重要情報を隠さない。
8. 人気や更新頻度は、それ自体が結論を変える場合に限り概要へ補助情報として入れる。品質証明にはしない。

## No Reliable Match

十分に完成度の高い成果物を確認できなかった場合も、二部構成を変えない。

```markdown
## 結論
[確認できなかったこと、存在しないとは断定できないこと、結論を制限したアクセス上の事情を簡潔に述べる。]

## 探してきたもの

該当なし。
```

## On-demand Audit Detail

利用者が調査過程、比較表、源流、派生、反証、ライセンス、未探索領域などを明示的に求めた場合だけ、内部台帳から必要部分を追加提示する。通常回答では先回りして展開しない。

## Information Model

正式なmachine-readable契約は `schemas/scout-run.schema.json`。

- Artifact: `id, name, aliases, artifact_types, url, platform, authors, published_at, updated_at, version, declared_purpose, license, dependencies, popularity_signals, inspection_status, evidence_ids, uncertainties`
- Relation: `id, source_artifact_id, target_artifact_id, relation_type, status, changes, change_purpose, inherited, lost, quality_effects, evidence_ids, uncertainty`
- Evidence: `id, source_url, source_class, status, retrieved_at, published_at, claim, locator, quote_or_summary, confidence, contradicts, limitations`
- Assessment: `id, artifact_id, purpose, applied_types, axis, rating, reasoning, evidence_ids, confidence, unknowns, not_applicable_reason, comparison_conditions`

候補役割は `leading | quiet | origin | refined | stable | experimental | avoid`。採用接続は `reuse_as_is | reuse_partially | use_as_source | use_refined_derivative | transfer_theory_or_design | comparison_only | reject_but_extract_requirements`。
