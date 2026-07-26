#!/usr/bin/env python3
"""Build a derivative graph as JSON and safe Mermaid text."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def mermaid_id(value: str) -> str:
    return "n_" + re.sub(r"[^A-Za-z0-9_]", "_", value)


def mermaid_label(value: object) -> str:
    return str(value or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def build(data: dict) -> tuple[dict, str]:
    artifacts = {item["id"]: item for item in data.get("artifacts", [])}
    edges = []
    lines = ["flowchart LR"]
    for ident, item in sorted(artifacts.items()):
        lines.append(f'  {mermaid_id(ident)}["{mermaid_label(item.get("name") or ident)}"]')
    for relation in data.get("relations", []):
        source = relation.get("source_artifact_id")
        target = relation.get("target_artifact_id")
        if source not in artifacts or target not in artifacts:
            raise ValueError(f"relation endpoint missing: {source!r} -> {target!r}")
        edges.append(relation)
        label = mermaid_label(relation.get("relation_type", "related"))
        lines.append(f"  {mermaid_id(source)} -->|{label}| {mermaid_id(target)}")
    return {"nodes": list(artifacts.values()), "edges": edges}, "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--format", choices=["json", "mermaid"], default="json")
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    try:
        graph, mermaid = build(data)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if args.format == "json":
        json.dump(graph, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        sys.stdout.write(mermaid)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
