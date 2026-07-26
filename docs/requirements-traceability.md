# Requirements Traceability

Source baseline: `signal-scout-requirements-ja.md`, 845 lines, 37,551 bytes, SHA-256 `295f69cbf095a823a2cd783eeeff6d160aa67eaeaf1345fc7d9f800ab95e6d57`.

| Requirement | Implementation | Verification |
|---|---|---|
| FR-01 objective structuring | SKILL Step 1, search-strategy Objective Brief | eval-1 |
| FR-02 multidimensional queries | SKILL Step 3, search-strategy | eval-1 |
| FR-03 cross-platform exploration | SKILL Step 4 | eval-2/3 |
| FR-04 source status | source-tracing | eval-3 |
| FR-05 derivative graph | derivative-analysis, build_graph.py | tooling test |
| FR-06 Hugging Face lineage | huggingface | eval-2 |
| FR-07 X trace | x-tracing | eval-3 |
| FR-08 quiet signal | SKILL Step 8 | eval-1 |
| FR-09 Good/Bad Stasis | artifact-types, rubrics | eval-1 |
| FR-10 source proximity | source-tracing, rubrics | eval-3 |
| FR-11 derivative quality | derivative-analysis, rubrics | eval-2 |
| FR-12 completion | artifact-types | eval-1 |
| FR-13 evidence linkage | output-contract, schema, validator | tooling test |
| FR-14 role-based candidates | internal ledger and output selection rules | eval-1/2 |
| FR-15 adoption connection | internal ledger; conclusion projection | eval-2/3 |
| FR-16 counterevidence | SKILL Step 10 | all behavioral evals |
| FR-17 stopping | SKILL Step 12 and internal ledger | all behavioral evals |
| NFR-01 explainability | internal Evidence IDs; direct artifact URL and concise rationale in Human Report | validators/evals |
| NFR-02 reproducibility | internal run/query/retrieval metadata | schema/fixture |
| NFR-03 traceability | internal IDs, visible direct source URL, evidence-bound source-site label | validators/evals |
| NFR-04 popularity independence | immutable rules and separate field | eval-1 |
| NFR-05 environment independence | capability audit/fallback | trigger evals |
| NFR-06 extensibility | open strings/additional properties | schema |
| NFR-07 scalable modes | seven mode budgets | SKILL static test |
| NFR-08 missing source resilience | source-tracing/x-tracing | eval-3 |
| NFR-09 safety | safety, metadata-only collector | static/tooling tests |
| NFR-10 freshness | retrieved/published/updated fields | schema/fixture |
| AC-01 quiet candidate group | eval-1 | graded expectation |
| AC-02 low-update theory | eval-1 | graded expectation |
| AC-03 Good/Bad Stasis | eval-1 | graded expectation |
| AC-04 model chain | eval-2 | graded expectation |
| AC-05 X to primary source | eval-3 | graded expectation |
| AC-06 improvement/conversion/degradation | eval-2 | graded expectation |
| AC-07 counterevidence/license/safety | all evals | graded expectation |
| AC-08 evidence states | all evals | validator/graded expectation |
| AC-09 reuse/partial/new | eval-3 | graded expectation |
| AC-10 evidence-backed comparison | internal ledger plus decision-relevant summary | all evals |

The 15 prohibited shortcuts are numbered verbatim in `SKILL.md`. The seven modes, four information models, 12 internal research coverage items, two Human Report sections, and all mandated paths are statically checked by the repository test suite.

The source baseline's section 11.1 originally exposed all 12 items as the standard report. The approved 2026-07-26 UX override preserves those 12 items as a mandatory internal ledger while projecting only `結論` and `探してきたもの` to the normal user response. This changes presentation, not research coverage; audit detail remains available only when explicitly requested.
