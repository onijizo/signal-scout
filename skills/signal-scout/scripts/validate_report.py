from __future__ import annotations

import argparse
import re
from pathlib import Path


REPORT_LANGUAGES = {
    ("結論", "探してきたもの"): ("元サイト", "URL", "概要"),
    ("Conclusion", "Findings"): ("Source Site", "URL", "Summary"),
}
EMPTY_FINDINGS = {"該当なし。", "No reliable match.", "None."}


def validate_report(markdown: str) -> list[str]:
    errors: list[str] = []
    headings = re.findall(r"(?m)^##\s+(.+?)\s*$", markdown)
    if len(headings) != 2 or tuple(headings) not in REPORT_LANGUAGES:
        errors.append(
            "report must contain only the two canonical H2 sections: "
            "結論/探してきたもの or Conclusion/Findings"
        )
        return errors

    fields = REPORT_LANGUAGES[tuple(headings)]
    first_marker = f"## {headings[0]}"
    second_marker = f"## {headings[1]}"
    conclusion = markdown.split(first_marker, 1)[1].split(second_marker, 1)[0].strip()
    findings = markdown.split(second_marker, 1)[1].strip()

    if not conclusion:
        errors.append("conclusion is empty")
    if re.search(r"(?m)^#{1,6}\s|^-\s", conclusion):
        errors.append("conclusion must be plain prose without subheadings or list fields")
    if not findings:
        errors.append("findings are empty")
        return errors
    if findings in EMPTY_FINDINGS:
        return errors

    item_matches = list(re.finditer(r"(?m)^###\s+\d+\.\s+(.+?)\s*$", findings))
    if not item_matches:
        errors.append("findings must contain numbered artifact headings")
        return errors

    preface = findings[: item_matches[0].start()].strip()
    if preface:
        errors.append("findings must not contain prose before the first artifact")

    for index, match in enumerate(item_matches):
        name = match.group(1).strip()
        if not name:
            errors.append("artifact name is empty")
        end = item_matches[index + 1].start() if index + 1 < len(item_matches) else len(findings)
        block = findings[match.end() : end].strip()
        content_lines = [line.strip() for line in block.splitlines() if line.strip()]
        if len(content_lines) != 3:
            errors.append(f"{name or 'unnamed artifact'} must contain only three field lines")
        field_lines = re.findall(r"(?m)^-\s+([^:]+):\s*(.+?)\s*$", block)
        labels = [label.strip() for label, _ in field_lines]
        if labels != list(fields):
            errors.append(
                f"{name or 'unnamed artifact'} must contain exactly these fields in order: "
                + ", ".join(fields)
            )
            continue
        values = {label.strip(): value.strip() for label, value in field_lines}
        if not values[fields[0]]:
            errors.append(f"{name}: source site is empty")
        if not re.match(r"https?://\S+$", values["URL"]):
            errors.append(f"{name}: URL must be one direct http(s) URL")
        if not values[fields[2]]:
            errors.append(f"{name}: summary is empty")

    if re.search(r"(?i)\b(?:evidence|ev)[-_ ]?\d+\b|\bscout_mode\b", markdown):
        errors.append("human report must not expose Evidence IDs or scout_mode")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Signal Scout human report.")
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    errors = validate_report(args.report.read_text(encoding="utf-8"))
    for error in errors:
        print(error)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
