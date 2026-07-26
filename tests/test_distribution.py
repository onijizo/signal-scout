import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "signal-scout"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ContractTests(unittest.TestCase):
    def test_requirement_markers_and_contract_counts(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        trace = (ROOT / "docs" / "requirements-traceability.md").read_text(encoding="utf-8")
        for number in range(1, 18):
            self.assertIn(f"FR-{number:02}", text)
            self.assertIn(f"FR-{number:02}", trace)
        for number in range(1, 11):
            self.assertIn(f"NFR-{number:02}", trace)
            self.assertIn(f"AC-{number:02}", trace)

        prohibited = text.split("## 5. 設計上の禁止事項", 1)[1].split("## 6.", 1)[0]
        self.assertEqual(
            list(range(1, 16)),
            [int(value) for value in re.findall(r"(?m)^(\d+)\.", prohibited)],
        )
        modes = [
            "Quick Scout",
            "Deep Scout",
            "Origin Trace",
            "Derivative Hunt",
            "Quiet Signal",
            "Build Grounding",
            "Comparative Audit",
        ]
        self.assertTrue(all(mode in text for mode in modes))

        output = (SKILL / "references" / "output-contract.md").read_text(encoding="utf-8")
        ledger = output.split("## Layer 1: Internal Research Ledger", 1)[1].split("## Layer 2:", 1)[0]
        self.assertEqual(
            list(range(1, 13)),
            [int(value) for value in re.findall(r"(?m)^(\d+)\.", ledger)],
        )
        for marker in (
            "## 結論",
            "## 探してきたもの",
            "- 元サイト:",
            "- URL:",
            "- 概要:",
            "通常回答へ",
            "推測で `公式サイト` にしない",
            "実際のホスト名",
        ):
            self.assertIn(marker, output)
        self.assertIn('version: "1.1.0"', text)

    def test_mandated_references_and_tools_exist(self):
        required = [
            "SKILL.md",
            "references/artifact-types.md",
            "references/evaluation-rubrics.md",
            "references/source-tracing.md",
            "references/derivative-analysis.md",
            "references/huggingface.md",
            "references/x-tracing.md",
            "references/output-contract.md",
            "scripts/collect_metadata.py",
            "scripts/normalize_records.py",
            "scripts/dedupe_records.py",
            "scripts/build_graph.py",
            "scripts/validate_output.py",
            "scripts/validate_report.py",
            "schemas/scout-run.schema.json",
        ]
        self.assertEqual([], [item for item in required if not (SKILL / item).is_file()])

    def test_schema_has_four_information_models(self):
        schema = json.loads((SKILL / "schemas" / "scout-run.schema.json").read_text(encoding="utf-8"))
        self.assertTrue(
            all(name in schema["$defs"] for name in ("artifact", "relation", "evidence", "assessment"))
        )

    def test_public_skill_has_no_absolute_windows_paths(self):
        findings = []
        for path in SKILL.rglob("*"):
            if path.is_file() and path.suffix.lower() in {
                ".md",
                ".py",
                ".json",
                ".txt",
                ".yaml",
                ".yml",
            }:
                text = path.read_text(encoding="utf-8")
                if re.search(r"(?i)\b[A-Z]:\\", text):
                    findings.append(str(path.relative_to(SKILL)))
        self.assertEqual([], findings)


class ManifestTests(unittest.TestCase):
    def test_manifest_versions_and_sources_are_consistent(self):
        codex = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        claude_market = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        )
        codex_market = json.loads(
            (ROOT / ".agents" / "plugins" / "marketplace.json").read_text(encoding="utf-8")
        )

        self.assertEqual(("signal-scout", "1.1.0", "MIT"), (codex["name"], codex["version"], codex["license"]))
        self.assertEqual(("signal-scout", "1.1.0", "MIT"), (claude["name"], claude["version"], claude["license"]))
        self.assertEqual("./", claude_market["plugins"][0]["source"])
        self.assertEqual(
            {"source": "url", "url": "https://github.com/onijizo/signal-scout.git"},
            codex_market["plugins"][0]["source"],
        )

    def test_readmes_cover_all_supported_install_routes(self):
        for filename in ("README.md", "README.ja.md"):
            text = (ROOT / filename).read_text(encoding="utf-8")
            for marker in (
                "npx skills add onijizo/signal-scout",
                "/plugin marketplace add onijizo/signal-scout",
                "claude plugin marketplace add onijizo/signal-scout",
                "codex plugin marketplace add onijizo/signal-scout",
                "codex plugin add signal-scout@signal-scout",
                "~/.claude/skills/signal-scout",
                "~/.agents/skills/signal-scout",
                "signal-scout.skill",
            ):
                self.assertIn(marker, text, f"{marker} missing from {filename}")


class PackagingTests(unittest.TestCase):
    def test_release_build_is_reproducible_and_clean(self):
        with tempfile.TemporaryDirectory() as first_raw, tempfile.TemporaryDirectory() as second_raw:
            first = Path(first_raw)
            second = Path(second_raw)
            command = [sys.executable, str(ROOT / "scripts" / "build_release.py")]
            subprocess.run(command + ["--output-dir", str(first)], cwd=ROOT, check=True)
            subprocess.run(command + ["--output-dir", str(second)], cwd=ROOT, check=True)

            names = ["signal-scout.skill", "signal-scout-1.1.0.zip", "SHA256SUMS"]
            self.assertEqual(
                {name: digest(first / name) for name in names},
                {name: digest(second / name) for name in names},
            )

            with zipfile.ZipFile(first / "signal-scout.skill") as archive:
                members = archive.namelist()
            self.assertIn("signal-scout/SKILL.md", members)
            self.assertFalse(
                any(
                    "/evals/" in member
                    or "__pycache__" in member
                    or member.endswith(".pyc")
                    for member in members
                )
            )

            checksums = (first / "SHA256SUMS").read_text(encoding="utf-8")
            self.assertIn(digest(first / "signal-scout.skill"), checksums)
            self.assertIn(digest(first / "signal-scout-1.1.0.zip"), checksums)


class InstallerTests(unittest.TestCase):
    def test_platform_installer_is_safe_and_idempotent(self):
        with tempfile.TemporaryDirectory() as project_raw:
            project = Path(project_raw)
            if os.name == "nt":
                shell = shutil.which("powershell") or shutil.which("pwsh")
                self.assertIsNotNone(shell, "PowerShell is required for the Windows installer test")
                base = [
                    shell,
                    "-NoProfile",
                    "-File",
                    str(ROOT / "scripts" / "install.ps1"),
                    "-Agent",
                    "All",
                    "-Scope",
                    "Project",
                    "-ProjectPath",
                    str(project),
                ]
                force_flag = "-Force"
            else:
                shell = shutil.which("bash")
                self.assertIsNotNone(shell, "Bash is required for the Unix installer test")
                base = [
                    shell,
                    str(ROOT / "scripts" / "install.sh"),
                    "--agent",
                    "all",
                    "--scope",
                    "project",
                    "--project",
                    str(project),
                ]
                force_flag = "--force"

            first = subprocess.run(base, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(0, first.returncode, first.stderr)
            self.assertTrue((project / ".claude" / "skills" / "signal-scout" / "SKILL.md").is_file())
            self.assertTrue((project / ".agents" / "skills" / "signal-scout" / "SKILL.md").is_file())

            second = subprocess.run(base, cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(0, second.returncode)

            forced = subprocess.run(base + [force_flag], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(0, forced.returncode, forced.stderr)
            self.assertTrue(list((project / ".claude" / "skills").glob("signal-scout.backup-*")))
            self.assertTrue(list((project / ".agents" / "skills").glob("signal-scout.backup-*")))


if __name__ == "__main__":
    unittest.main()
