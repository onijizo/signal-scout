#!/usr/bin/env python3
"""Conservative dedupe: exact URLs merge; weaker matches are only flagged."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from normalize_records import canonical_url


def dedupe(artifacts: list[dict]) -> tuple[list[dict], list[dict]]:
    kept: list[dict] = []
    by_url: dict[str, dict] = {}
    possible: list[dict] = []
    for item in artifacts:
        url = canonical_url(item.get("url"))
        if url and url in by_url:
            target = by_url[url]
            target["aliases"] = sorted(
                set(target.get("aliases", []) + item.get("aliases", []) + [item.get("name", "")])
                - {""}
            )
            target["evidence_ids"] = sorted(
                set(target.get("evidence_ids", []) + item.get("evidence_ids", []))
            )
            continue
        key = (
            str(item.get("name", "")).casefold(),
            tuple(sorted(str(a).casefold() for a in item.get("authors", []))),
        )
        for prior in kept:
            prior_key = (
                str(prior.get("name", "")).casefold(),
                tuple(sorted(str(a).casefold() for a in prior.get("authors", []))),
            )
            if key[0] and key == prior_key and canonical_url(prior.get("url")) != url:
                possible.append(
                    {
                        "left": prior.get("id"),
                        "right": item.get("id"),
                        "reason": "same normalized name and authors; manual review required",
                    }
                )
        kept.append(item)
        if url:
            by_url[url] = item
    return kept, possible


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    data["artifacts"], data["possible_duplicates"] = dedupe(data.get("artifacts", []))
    json.dump(data, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
