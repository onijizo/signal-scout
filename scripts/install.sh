#!/usr/bin/env bash
set -euo pipefail

agent="all"
scope="user"
project_path="$PWD"
force="false"

usage() {
  cat <<'EOF'
Usage: ./scripts/install.sh [options]

Options:
  --agent claude|codex|all   Target agent (default: all)
  --scope user|project       Install scope (default: user)
  --project PATH             Project root for project scope (default: current directory)
  --force                    Back up and replace an existing installation
  -h, --help                 Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent)
      agent="${2:-}"
      shift 2
      ;;
    --scope)
      scope="${2:-}"
      shift 2
      ;;
    --project)
      project_path="${2:-}"
      shift 2
      ;;
    --force)
      force="true"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ "$agent" != "claude" && "$agent" != "codex" && "$agent" != "all" ]]; then
  echo "--agent must be claude, codex, or all" >&2
  exit 2
fi
if [[ "$scope" != "user" && "$scope" != "project" ]]; then
  echo "--scope must be user or project" >&2
  exit 2
fi

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
repo_root="$(cd -- "$script_dir/.." && pwd -P)"
source_dir="$repo_root/skills/signal-scout"

if [[ ! -f "$source_dir/SKILL.md" ]]; then
  echo "Skill source is missing: $source_dir" >&2
  exit 1
fi

if [[ "$scope" == "user" ]]; then
  if [[ -z "${HOME:-}" ]]; then
    echo "HOME is unavailable. Use --scope project or set a home directory." >&2
    exit 1
  fi
  base_path="$(cd -- "$HOME" && pwd -P)"
else
  if [[ ! -d "$project_path" ]]; then
    echo "Project path does not exist: $project_path" >&2
    exit 1
  fi
  base_path="$(cd -- "$project_path" && pwd -P)"
fi

destinations=()
labels=()
if [[ "$agent" == "claude" || "$agent" == "all" ]]; then
  destinations+=("$base_path/.claude/skills/signal-scout")
  labels+=("Claude")
fi
if [[ "$agent" == "codex" || "$agent" == "all" ]]; then
  destinations+=("$base_path/.agents/skills/signal-scout")
  labels+=("Codex")
fi

for target in "${destinations[@]}"; do
  if [[ -e "$target" && "$force" != "true" ]]; then
    echo "Existing installation found at $target. Re-run with --force to back it up and replace it." >&2
    exit 1
  fi
done

timestamp="$(date -u +%Y%m%d%H%M%S)"
for index in "${!destinations[@]}"; do
  target="${destinations[$index]}"
  label="${labels[$index]}"
  mkdir -p -- "$(dirname -- "$target")"

  if [[ -e "$target" ]]; then
    backup="$target.backup-$timestamp"
    if [[ -e "$backup" ]]; then
      echo "Backup path already exists: $backup" >&2
      exit 1
    fi
    mv -- "$target" "$backup"
    echo "Backed up existing installation to $backup"
  fi

  cp -R -- "$source_dir" "$target"
  if [[ ! -f "$target/SKILL.md" ]]; then
    echo "Installation verification failed: $target" >&2
    exit 1
  fi
  echo "Installed Signal Scout for $label: $target"
done
