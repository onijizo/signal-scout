from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


class ToolingTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "tests" / "fixtures" / "sample-run.json").read_text(encoding="utf-8"))

    def test_validator_accepts_complete_fixture(self):
        errors, warnings = load("validate_output").validate(self.data)
        self.assertEqual([], errors)
        self.assertEqual([], warnings)

    def test_validator_rejects_evidence_free_assessment(self):
        self.data["assessments"][0]["evidence_ids"] = []
        errors, _ = load("validate_output").validate(self.data)
        self.assertTrue(any("lacks evidence" in error for error in errors))

    def test_exact_url_dedupe_is_conservative(self):
        duplicate = dict(self.data["artifacts"][0])
        duplicate["id"] = "art-dup"
        duplicate["url"] = "https://example.test/base"
        kept, possible = load("dedupe_records").dedupe(self.data["artifacts"] + [duplicate])
        self.assertEqual(2, len(kept))
        self.assertEqual([], possible)

    def test_graph_requires_existing_endpoints(self):
        graph, mermaid = load("build_graph").build(self.data)
        self.assertEqual(2, len(graph["nodes"]))
        self.assertIn("quantized_from", mermaid)
        self.data["relations"][0]["target_artifact_id"] = "missing"
        with self.assertRaises(ValueError):
            load("build_graph").build(self.data)

    def test_normalize_removes_fragments_not_evidence(self):
        result = load("normalize_records").normalize(self.data)
        self.assertEqual("https://example.test/base", result["artifacts"][0]["url"])
        self.assertEqual(2, len(result["evidence"]))

    def test_human_report_accepts_only_conclusion_and_findings(self):
        report = """## 結論
依頼に最も適合する完成形は判断核換装理論です。重要な制約も確認済みです。

## 探してきたもの

### 1. 判断核換装理論
- 元サイト: GitHub
- URL: https://github.com/example/decision-core
- 概要: 判断の安定層と更新知識を分離する理論です。適用境界も明示されています。
"""
        self.assertEqual([], load("validate_report").validate_report(report))

    def test_human_report_rejects_old_verbose_sections_and_extra_fields(self):
        report = """## 結論
候補があります。

## 探索範囲
GitHubを検索しました。

## 探してきたもの

### 1. Candidate
- 元サイト: GitHub
- URL: https://github.com/example/candidate
- 概要: 完成度の高い候補です。
- 信頼度: high
"""
        errors = load("validate_report").validate_report(report)
        self.assertTrue(any("two canonical H2" in error for error in errors))

    def test_human_report_accepts_explicit_no_match(self):
        report = """## 結論
完成度の高い既存成果物は確認できませんでしたが、不存在とは断定できません。

## 探してきたもの

該当なし。
"""
        self.assertEqual([], load("validate_report").validate_report(report))

    def test_human_report_rejects_prose_outside_the_three_fields(self):
        report = """## 結論
候補があります。

## 探してきたもの

### 1. Candidate
- 元サイト: GitHub
- URL: https://github.com/example/candidate
- 概要: 完成度の高い候補です。
補足説明を別に追加します。
"""
        errors = load("validate_report").validate_report(report)
        self.assertTrue(any("only three field lines" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
