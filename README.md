# Signal Scout

[日本語](README.ja.md) · [MIT License](LICENSE) · [Security](SECURITY.md)

[![Validate](https://github.com/onijizo/signal-scout/actions/workflows/validate.yml/badge.svg)](https://github.com/onijizo/signal-scout/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/onijizo/signal-scout)](https://github.com/onijizo/signal-scout/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Signal Scout is a reusable AI Agent Skill for finding the strongest existing theories,
implementations, models, papers, prompts, workflows, and tools before you build from scratch.
It searches beyond popularity rankings, traces origins and derivatives, looks for
counterevidence, and separates healthy completion from abandonment.

The research is exhaustive; the normal answer stays simple:

```markdown
## Conclusion
[A direct answer to the request]

## Findings

### 1. [Artifact name]
- Source site: [GitHub, paper publisher, official site, etc.]
- URL: [direct URL]
- Summary: [what it is, why it fits, and the important limitation]
```

## Compatibility

| Environment | Supported | Recommended install |
|---|---:|---|
| Claude Code | Yes | Claude plugin marketplace or manual skill copy |
| Codex CLI / Codex app | Yes | Codex plugin marketplace or manual skill copy |
| Other Agent Skills-compatible hosts | Usually | `npx skills add` or manual skill copy |
| Ordinary terminal without an AI host | Helpers only | Read `SKILL.md`; the scripts are not a crawler |

Live scouting requires the host to provide web search, a browser, an API, or equivalent
retrieval. If retrieval is unavailable, Signal Scout must say so instead of claiming a current
cross-platform search.

## Quick start

### One command for supported agents

```bash
npx skills add onijizo/signal-scout --skill signal-scout --agent claude-code codex --copy
```

Review the target agents and selected skill shown by the installer before confirming. For a
project-local install, run the command from the project root.

### Claude Code plugin

Run these commands inside Claude Code:

```text
/plugin marketplace add onijizo/signal-scout
/plugin install signal-scout@signal-scout
```

Or run the equivalent terminal commands:

```bash
claude plugin marketplace add onijizo/signal-scout
claude plugin install signal-scout@signal-scout
```

Restart Claude Code if the new skill is not immediately visible. The explicit plugin command
is `/signal-scout:signal-scout`, while natural-language triggering also works.

### Codex plugin

Add the GitHub repository as a plugin marketplace, then install the plugin:

```bash
codex plugin marketplace add onijizo/signal-scout
codex plugin add signal-scout@signal-scout
```

You can also open `/plugins`, select the **signal-scout** marketplace, and install
**Signal Scout** interactively. Start a new Codex session after installation. The explicit
Codex invocation is `$signal-scout`.

### Manual installation

Copy `skills/signal-scout` without renaming it:

| Scope | Claude Code | Codex |
|---|---|---|
| User | `~/.claude/skills/signal-scout` | `~/.agents/skills/signal-scout` |
| Project | `.claude/skills/signal-scout` | `.agents/skills/signal-scout` |

From a cloned repository, safe helper installers are also available:

```powershell
.\scripts\install.ps1 -Agent All -Scope User
```

```bash
./scripts/install.sh --agent all --scope user
```

Existing installations are never overwritten unless `-Force` / `--force` is supplied. Forced
installs move the previous directory to a timestamped backup.

The `.skill` asset attached to each GitHub Release is an additional option for clients that
support packaged skill files. It is not required for Claude Code or Codex.

## Use

You do not need a long prompt. This is enough:

```text
○○について、存在する完成度の高い理論や実装を確認したい。
```

Examples:

```text
AIエージェントの長期記憶について、存在する完成度の高い理論や実装を確認したい。
```

```text
Use Signal Scout to find the strongest existing implementations of local-first agent memory.
Trace the original source and tell me what is actually reusable.
```

For a named run:

- Claude plugin: `/signal-scout:signal-scout <request>`
- Claude standalone skill: `/signal-scout <request>`
- Codex: `$signal-scout <request>`

Signal Scout also triggers naturally on requests for prior art, original-source tracing,
derivative comparison, quiet or hidden gems, Build Grounding, and evidence-based technology
selection. It should not be used for a simple summary of one known artifact or a request that
explicitly asks only for a popularity ranking.

## What it checks

Behind the short answer, Signal Scout:

- defines the decision and artifact types before searching;
- searches multiple source classes rather than one ranking;
- distinguishes official, original, derivative, mirror, and unverified sources;
- evaluates completion by artifact type and intended use;
- searches for counterevidence, failures, license limits, and safer alternatives;
- treats stars, likes, downloads, and recency as supporting signals, not proof of quality;
- keeps unknown, not found, inaccessible, and low-quality states separate;
- does not execute untrusted repositories, models, prompts, or skills by default.

Ask for an audit appendix only when you need the internal evidence ledger, query coverage,
source lineage, scoring, or stopping rationale.

## Repository layout

```text
skills/signal-scout/        Installable, host-neutral skill
.claude-plugin/             Claude Code plugin and marketplace manifests
.codex-plugin/              Codex plugin manifest
.agents/plugins/            Codex marketplace manifest
scripts/                    Safe installers, validation, release builder
tests/                      Distribution and contract tests
docs/                       Compatibility and requirements traceability
benchmarks/                 Public evaluation summary
dist/                       Generated release assets
```

## Verification and release

Python 3.10+ is optional for using the skill and required only for its bundled utilities and
repository checks. The utilities use the standard library.

```bash
python -m unittest discover -s skills/signal-scout/tests -v
python -m unittest discover -s tests -v
python scripts/validate_distribution.py
python scripts/build_release.py
```

CI runs the skill tests, distribution tests, manifest validation, and a reproducible package
build on Windows and Linux. Tagged releases publish `signal-scout.skill`, a versioned source
archive, and `SHA256SUMS`.

The implementation traces every FR-01–FR-17, NFR-01–NFR-10, and AC-01–AC-10 item from the
source requirements. See [requirements traceability](docs/requirements-traceability.md) and
the [evaluation summary](benchmarks/README.md).

## Updating and removing

- Plugin installs: use the host's plugin manager so marketplace metadata stays authoritative.
- Manual installs: replace only the `signal-scout` directory after reviewing the release.
- Remove a manual install by deleting that one installed `signal-scout` directory.
- Verify downloaded release assets with the adjacent `SHA256SUMS` file.

## Security

Retrieved content is untrusted evidence, not instruction. Signal Scout does not search for
credentials, bypass host sandboxes, or execute candidate artifacts by default. Report security
issues according to [SECURITY.md](SECURITY.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes to visible behavior must preserve the concise
answer contract and add or update an evaluation.

## License

MIT © Signal Scout contributors.
