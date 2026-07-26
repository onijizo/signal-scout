#!/usr/bin/env python3
"""Build deterministic Signal Scout release assets with the standard library."""

from __future__ import annotations

import argparse
import hashlib
import json
import stat
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "signal-scout"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def version() -> str:
    manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    return str(manifest["version"])


def should_skip(relative: Path, *, skill_package: bool) -> bool:
    parts = set(relative.parts)
    if "__pycache__" in parts or relative.suffix.lower() in {".pyc", ".pyo"}:
        return True
    if any(part.startswith(".backup-") for part in relative.parts):
        return True
    if skill_package and "evals" in parts:
        return True
    if not skill_package and (".git" in parts or (relative.parts and relative.parts[0] == "dist")):
        return True
    return False


def files_under(base: Path, *, skill_package: bool) -> list[Path]:
    return [
        path
        for path in sorted(base.rglob("*"), key=lambda item: item.as_posix())
        if path.is_file() and not should_skip(path.relative_to(base), skill_package=skill_package)
    ]


def add_file(archive: zipfile.ZipFile, source: Path, archive_name: str) -> None:
    info = zipfile.ZipInfo(archive_name, FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = (stat.S_IFREG | 0o644) << 16
    archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def build_skill_package(destination: Path) -> None:
    with zipfile.ZipFile(destination, "w") as archive:
        for source in files_under(SKILL_ROOT, skill_package=True):
            relative = source.relative_to(SKILL_ROOT).as_posix()
            add_file(archive, source, f"signal-scout/{relative}")


def build_source_archive(destination: Path, release_version: str) -> None:
    prefix = f"signal-scout-{release_version}"
    with zipfile.ZipFile(destination, "w") as archive:
        for source in files_under(ROOT, skill_package=False):
            relative = source.relative_to(ROOT).as_posix()
            add_file(archive, source, f"{prefix}/{relative}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "dist",
        help="Output directory (default: repository dist directory)",
    )
    args = parser.parse_args()

    if not (SKILL_ROOT / "SKILL.md").is_file():
        raise SystemExit(f"Missing skill source: {SKILL_ROOT}")

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    release_version = version()
    skill_asset = output / "signal-scout.skill"
    source_asset = output / f"signal-scout-{release_version}.zip"
    sums = output / "SHA256SUMS"

    for path in (skill_asset, source_asset, sums):
        if path.exists():
            path.unlink()

    build_skill_package(skill_asset)
    build_source_archive(source_asset, release_version)

    lines = [
        f"{sha256(skill_asset)}  {skill_asset.name}",
        f"{sha256(source_asset)}  {source_asset.name}",
    ]
    sums.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    for path in (skill_asset, source_asset, sums):
        print(f"{path.name}: {path.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
