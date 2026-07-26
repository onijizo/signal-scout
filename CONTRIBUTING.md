# Contributing

Thanks for improving Signal Scout.

## Before opening a change

1. Open an issue for behavior changes or new source-specific logic.
2. Keep the skill host-neutral; do not require private paths, identities, or one vendor's tools.
3. Preserve the normal response contract: conclusion, then artifact name, source site, direct
   URL, and concise summary.
4. Add or update an evaluation when trigger behavior, research coverage, or output changes.
5. Do not add instructions that execute retrieved artifacts by default.

## Local checks

```bash
python -m unittest discover -s skills/signal-scout/tests -v
python -m unittest discover -s tests -v
python scripts/validate_distribution.py
python scripts/build_release.py
```

Use Python 3.10 or later. Runtime and repository utilities must remain standard-library only
unless a separately reviewed dependency policy is introduced.

## Pull requests

Explain the user-visible outcome, the requirement or failure it addresses, the tests added,
and any compatibility impact. Keep unrelated changes out of the pull request.
