# Host Compatibility

Signal Scout is host-neutral. A host may supply web search, browser, repository APIs, connectors, local files, or user-provided documents. The skill begins by auditing capabilities and records unavailable paths.

Without live retrieval, the skill may analyze supplied fixtures or documents, but must not claim current cross-platform coverage. Authentication is optional and must come through host-approved mechanisms; the skill never searches for credentials.

The Python utilities require Python 3.10+ and use only the standard library. They are optional aids, not autonomous crawlers or evaluators.

The research ledger is host-neutral structured state. Hosts that can persist it may save it; hosts that cannot must still complete it in working context before producing the Human Report. The normal visible response remains only a localized conclusion and findings list with artifact name, source site, direct URL, and summary.
