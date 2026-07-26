#!/usr/bin/env python3
"""Normalize Signal Scout records without inventing missing evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.parse
from pathlib import Path


def canonical_url(value: str | None) -> str | None:
    if not value:
        return None
    parsed = urllib.parse.urlsplit(value.strip())
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.netloc:
        return value.strip()
    path = parsed.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit(
        (parsed.scheme.lower(), parsed.netloc.lower(), path, parsed.query, "")
    )


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def stable_id(prefix: str, *parts: object) -> str:
    raw = "\x1f".join(str(part or "") for part in parts).encode("utf-8")
    return f"{prefix}-{hashlib.sha256(raw).hexdigest()[:12]}"


def normalize(data: dict) -> dict:
    for artifact in data.get("artifacts", []):
        artifact["url"] = canonical_url(artifact.get("url"))
        artifact["aliases"] = sorted(set(map(str, as_list(artifact.get("aliases")))))
        artifact["authors"] = sorted(set(map(str, as_list(artifact.get("authors")))))
        artifact["artifact_types"] = sorted(
            set(map(str, as_list(artifact.get("artifact_types"))))
        )
        artifact["evidence_ids"] = sorted(
            set(map(str, as_list(artifact.get("evidence_ids"))))
        )
        artifact.setdefault(
            "id", stable_id("art", artifact.get("url"), artifact.get("name"))
        )
    for evidence in data.get("evidence", []):
        evidence["source_url"] = canonical_url(evidence.get("source_url"))
        evidence["contradicts"] = sorted(
            set(map(str, as_list(evidence.get("contradicts"))))
        )
        evidence.setdefault(
            "id",
            stable_id(
                "ev", evidence.get("source_url"), evidence.get("claim"), evidence.get("locator")
            ),
        )
    data.setdefault("schema_version", "1.0.0")
    return data


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    json.dump(normalize(data), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
