#!/usr/bin/env python3
"""Validate the public, cross-host Signal Scout distribution."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "signal-scout"
VERSION = "1.1.0"


def load_json(relative: str) -> dict:
    path = ROOT / relative
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise AssertionError(f"Invalid JSON at {relative}: {error}") from error


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    codex = load_json(".codex-plugin/plugin.json")
    claude = load_json(".claude-plugin/plugin.json")
    claude_market = load_json(".claude-plugin/marketplace.json")
    codex_market = load_json(".agents/plugins/marketplace.json")

    for label, manifest in (("Codex", codex), ("Claude", claude)):
        require(manifest.get("name") == "signal-scout", f"{label} plugin name mismatch")
        require(manifest.get("version") == VERSION, f"{label} plugin version mismatch")
        require(manifest.get("license") == "MIT", f"{label} plugin license mismatch")
        require(manifest.get("skills") == "./skills/", f"{label} skill path mismatch")

    interface = codex.get("interface", {})
    for field in (
        "displayName",
        "shortDescription",
        "longDescription",
        "developerName",
        "category",
        "capabilities",
        "websiteURL",
        "defaultPrompt",
        "brandColor",
    ):
        require(bool(interface.get(field)), f"Codex interface field missing: {field}")
    require(len(interface["defaultPrompt"]) <= 128, "Codex defaultPrompt exceeds 128 characters")

    claude_entry = claude_market.get("plugins", [{}])[0]
    require(claude_entry.get("name") == "signal-scout", "Claude marketplace plugin mismatch")
    require(claude_entry.get("source") == "./", "Claude marketplace source must be repository root")
    require(claude_entry.get("version") == VERSION, "Claude marketplace version mismatch")

    codex_entry = codex_market.get("plugins", [{}])[0]
    require(codex_entry.get("name") == "signal-scout", "Codex marketplace plugin mismatch")
    require(
        codex_entry.get("source")
        == {"source": "url", "url": "https://github.com/onijizo/signal-scout.git"},
        "Codex marketplace source mismatch",
    )
    require(codex_entry.get("policy", {}).get("installation") == "AVAILABLE", "Codex install policy mismatch")

    skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    require(re.search(r"(?m)^name:\s*signal-scout\s*$", skill_text) is not None, "Skill name mismatch")
    require(f'version: "{VERSION}"' in skill_text, "Skill version mismatch")

    required = [
        "README.md",
        "README.ja.md",
        "LICENSE",
        "SECURITY.md",
        "CONTRIBUTING.md",
        "scripts/install.ps1",
        "scripts/install.sh",
        "scripts/build_release.py",
        "docs/host-compatibility.md",
        "docs/requirements-traceability.md",
        "benchmarks/README.md",
        "skills/signal-scout/SKILL.md",
    ]
    missing = [relative for relative in required if not (ROOT / relative).is_file()]
    require(not missing, f"Required files missing: {missing}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for marker in (
        "npx skills add onijizo/signal-scout",
        "/plugin marketplace add onijizo/signal-scout",
        "claude plugin marketplace add onijizo/signal-scout",
        "codex plugin marketplace add onijizo/signal-scout",
        "codex plugin add signal-scout@signal-scout",
        "~/.claude/skills/signal-scout",
        "~/.agents/skills/signal-scout",
        "○○について、存在する完成度の高い理論や実装を確認したい。",
    ):
        require(marker in readme, f"README install or usage marker missing: {marker}")

    text_suffixes = {".md", ".json", ".py", ".ps1", ".sh", ".txt", ".yaml", ".yml"}
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in text_suffixes:
            continue
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts or "dist" in relative.parts:
            continue
        text = path.read_text(encoding="utf-8")
        if re.search(r"(?i)\b[A-Z]:\\", text):
            findings.append(relative.as_posix())
    require(not findings, f"Absolute Windows paths found: {findings}")

    print("Distribution validation passed.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
