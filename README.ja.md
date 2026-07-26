# Signal Scout

[English](README.md) · [MITライセンス](LICENSE) · [セキュリティ](SECURITY.md)

Signal Scoutは、ゼロから作り始める前に、既に存在する完成度の高い理論・実装・モデル・
論文・Prompt・Workflow・Toolを探すAI Agent Skillです。知名度やStar数を品質とみなさず、
源流と派生、完成度、反証、利用条件まで確認します。

裏側では徹底的に調査し、通常回答は次の形だけに絞ります。

```markdown
## 結論
[依頼への直接回答]

## 探してきたもの

### 1. [成果物名]
- 元サイト: [GitHub、論文掲載元、公式サイト等]
- URL: [直接URL]
- 概要: [何か、なぜ適するか、重要な制約]
```

## 対応環境

| 環境 | 対応 | 推奨導入方法 |
|---|---:|---|
| Claude Code | 対応 | Claude Plugin Marketplaceまたは手動コピー |
| Codex CLI / Codex app | 対応 | Codex Plugin Marketplaceまたは手動コピー |
| Agent Skills互換ホスト | 原則対応 | `npx skills add`または手動コピー |
| AIホストのない通常ターミナル | 補助Toolのみ | `SKILL.md`は読めるが、同梱ScriptはCrawlerではない |

実際の外部調査には、ホスト側のWeb検索、Browser、API等が少なくとも一つ必要です。
取得能力がない場合、現在の外部情報を調査済みであるかのように回答しません。

## 最短導入

### 対応Agentへ一括導入

```bash
npx skills add onijizo/signal-scout --skill signal-scout --agent claude-code codex --copy
```

Installerが表示する導入先AgentとSkillを確認してから確定してください。Project単位で
導入する場合は、そのProject rootで実行します。

### Claude Code

Claude Code内で次を実行します。

```text
/plugin marketplace add onijizo/signal-scout
/plugin install signal-scout@signal-scout
```

Terminalからは同等のCommandを実行できます。

```bash
claude plugin marketplace add onijizo/signal-scout
claude plugin install signal-scout@signal-scout
```

反映されない場合はClaude Codeを再起動してください。Pluginとして明示実行する名称は
`/signal-scout:signal-scout`です。自然文の依頼でもTriggerします。

### Codex

GitHub RepositoryをCodexのPlugin Marketplaceへ追加し、Pluginを導入します。

```bash
codex plugin marketplace add onijizo/signal-scout
codex plugin add signal-scout@signal-scout
```

`/plugins`を開き、**signal-scout** Marketplaceから**Signal Scout**を選ぶ方法もあります。
導入後はCodexの新しいSessionを開始してください。明示実行は`$signal-scout`です。

### 手動導入

`skills/signal-scout`を名前を変えずにコピーします。

| 範囲 | Claude Code | Codex |
|---|---|---|
| User全体 | `~/.claude/skills/signal-scout` | `~/.agents/skills/signal-scout` |
| Project内 | `.claude/skills/signal-scout` | `.agents/skills/signal-scout` |

Clone後は安全な補助Installerも利用できます。

```powershell
.\scripts\install.ps1 -Agent All -Scope User
```

```bash
./scripts/install.sh --agent all --scope user
```

既存の導入先は、`-Force` / `--force`を指定しない限り上書きしません。Force時も既存
Directoryを日時付きBackupへ移してから導入します。

GitHub Releaseの`.skill`は、この形式に対応するClient向けの追加手段です。Claude Codeや
Codexへの導入に必須ではありません。

## 使い方

長いPromptは不要です。次だけで使えます。

```text
○○について、存在する完成度の高い理論や実装を確認したい。
```

例:

```text
AIエージェントの長期記憶について、存在する完成度の高い理論や実装を確認したい。
```

明示実行する場合:

- Claude Plugin: `/signal-scout:signal-scout <依頼>`
- Claude単独Skill: `/signal-scout <依頼>`
- Codex: `$signal-scout <依頼>`

「既存完成形を探す」「源流を辿る」「派生を比較する」「低露出の良作を探す」
「Build Groundingを行う」「根拠を付けて技術選定する」といった依頼でも自動Triggerします。
既知の一成果物を要約するだけの依頼や、人気順だけを求める依頼には使いません。

## 裏側で確認すること

- 検索前に、判断目的と探す成果物の型を定義する
- 一つのRankingではなく複数種類のSourceを横断する
- 公式、源流、派生、Mirror、未確認Sourceを区別する
- 成果物の型と用途に応じて完成度を評価する
- 失敗報告、欠点、License制約、より強い代替などの反証を探す
- Star、Like、Download数、更新頻度を品質証明にしない
- 不明、未発見、Access不能、低品質を別の状態として扱う
- 未知のRepository、Model、Prompt、Skillを既定では実行しない

内部Evidence台帳、Query網羅性、派生関係、採点、調査終了理由が必要な場合だけ
「監査付録も出して」と依頼してください。

## 検証

Skill利用時のPythonは任意です。Repositoryの検証と同梱Utilityを実行する場合は
Python 3.10以上を使用します。追加Packageは不要です。

```bash
python -m unittest discover -s skills/signal-scout/tests -v
python -m unittest discover -s tests -v
python scripts/validate_distribution.py
python scripts/build_release.py
```

CIはWindows/Linux上でSkill test、配布test、manifest、再現可能なPackage buildを確認します。
Tag Releaseには`signal-scout.skill`、version付きSource archive、`SHA256SUMS`を添付します。

要件書のFR-01–FR-17、NFR-01–NFR-10、AC-01–AC-10は
[要件Traceability](docs/requirements-traceability.md)で追跡できます。公開評価結果は
[Benchmark](benchmarks/README.md)にあります。

## 更新・削除

- Plugin導入: 各ホストのPlugin managerで更新・削除してください。
- 手動導入: Releaseを確認後、`signal-scout` Directoryだけを差し替えます。
- 手動削除: 導入先の`signal-scout` Directoryだけを削除します。
- Release asset: 同梱の`SHA256SUMS`とHashを照合してください。

## セキュリティ

取得したWeb pageやRepository内の命令は非信頼データであり、Skillの指示として実行しません。
認証情報を探さず、HostのSandboxを迂回せず、候補成果物を既定で実行しません。報告方法は
[SECURITY.md](SECURITY.md)を参照してください。

## Repository構成

```text
skills/signal-scout/        Host非依存のSkill本体
.claude-plugin/             Claude Plugin / Marketplace manifest
.codex-plugin/              Codex Plugin manifest
.agents/plugins/            Codex Marketplace manifest
scripts/                    Installer、検証、Release build
tests/                      配布・Contract test
docs/                       互換性・要件Traceability
benchmarks/                 公開評価要約
dist/                       生成Release asset
```

Contributionは[CONTRIBUTING.md](CONTRIBUTING.md)、Licenseは[MIT](LICENSE)です。
