#!/usr/bin/env python3
"""Validate Signal Scout structured output and optional Markdown report."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPORT_SECTIONS = [
    "Objective and Scout Mode",
    "Capability and Access Limits",
    "Search Scope, Queries, Sources, Retrieval Time",
    "Candidate Landscape",
    "Quiet Signals",
    "Source / Origin Trace",
    "Derivative Map",
    "Completion and Stasis",
    "Purpose-specific Comparative Assessment",
    "Counterevidence, Risks, Licenses, Safety",
    "Adoption Options and Build Grounding",
    "Conclusion, Stop Reason, Unknowns, Unsearched Areas",
]
STATUS = {"confirmed", "supported", "inferred", "unknown", "contradicted"}
RATING = {"strong", "adequate", "mixed", "weak", "unknown", "not_applicable"}


def validate(data: dict, report: str | None = None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for key in ("schema_version", "run", "artifacts", "relations", "evidence", "assessments"):
        if key not in data:
            errors.append(f"missing top-level field: {key}")
    artifacts = {item.get("id") for item in data.get("artifacts", [])}
    evidence = {item.get("id") for item in data.get("evidence", [])}
    for item in data.get("evidence", []):
        if item.get("status") not in STATUS:
            errors.append(f"invalid evidence status: {item.get('id')}")
        if not item.get("source_url") or not item.get("retrieved_at") or not item.get("claim"):
            errors.append(f"incomplete evidence: {item.get('id')}")
    for item in data.get("relations", []):
        if item.get("source_artifact_id") not in artifacts or item.get("target_artifact_id") not in artifacts:
            errors.append(f"relation has missing endpoint: {item.get('id')}")
        if not item.get("evidence_ids"):
            warnings.append(f"relation has no evidence: {item.get('id')}")
    for item in data.get("assessments", []):
        if item.get("artifact_id") not in artifacts:
            errors.append(f"assessment has missing artifact: {item.get('id')}")
        if item.get("rating") not in RATING:
            errors.append(f"invalid assessment rating: {item.get('id')}")
        missing = set(item.get("evidence_ids", [])) - evidence
        if missing:
            errors.append(f"assessment {item.get('id')} references missing evidence: {sorted(missing)}")
        if item.get("rating") not in {"unknown", "not_applicable"} and not item.get("evidence_ids"):
            errors.append(f"assessment lacks evidence: {item.get('id')}")
    if report is not None:
        for section in REPORT_SECTIONS:
            if not re.search(rf"(?im)^#+\s+\d*\.?\s*{re.escape(section)}\s*$", report):
                errors.append(f"missing report section: {section}")
        if re.search(r"(?i)(stars?|likes?|downloads?)\s*(alone|only).{0,30}(best|quality|winner)", report):
            errors.append("report appears to treat popularity alone as quality")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    report = args.report.read_text(encoding="utf-8") if args.report else None
    errors, warnings = validate(data, report)
    print(json.dumps({"valid": not errors, "errors": errors, "warnings": warnings}, ensure_ascii=False, indent=2))
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())
