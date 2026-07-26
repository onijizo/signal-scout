[CmdletBinding(SupportsShouldProcess)]
param(
    [ValidateSet("Claude", "Codex", "All")]
    [string]$Agent = "All",

    [ValidateSet("User", "Project")]
    [string]$Scope = "User",

    [string]$ProjectPath = (Get-Location).Path,

    [switch]$Force
)

$ErrorActionPreference = "Stop"

$repoRoot = [IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot))
$source = [IO.Path]::GetFullPath((Join-Path $repoRoot "skills\signal-scout"))

if (-not (Test-Path -LiteralPath (Join-Path $source "SKILL.md") -PathType Leaf)) {
    throw "Skill source is missing: $source"
}

if ($Scope -eq "User") {
    if ([string]::IsNullOrWhiteSpace($env:USERPROFILE)) {
        throw "USERPROFILE is unavailable. Use -Scope Project or set a user profile."
    }
    $basePath = [IO.Path]::GetFullPath($env:USERPROFILE)
} else {
    $basePath = [IO.Path]::GetFullPath($ProjectPath)
    if (-not (Test-Path -LiteralPath $basePath -PathType Container)) {
        throw "Project path does not exist: $basePath"
    }
}

$destinations = @()
if ($Agent -in @("Claude", "All")) {
    $claudeRelative = if ($Scope -eq "User") { ".claude\skills\signal-scout" } else { ".claude\skills\signal-scout" }
    $destinations += [pscustomobject]@{
        Agent = "Claude"
        Path = [IO.Path]::GetFullPath((Join-Path $basePath $claudeRelative))
    }
}
if ($Agent -in @("Codex", "All")) {
    $codexRelative = if ($Scope -eq "User") { ".agents\skills\signal-scout" } else { ".agents\skills\signal-scout" }
    $destinations += [pscustomobject]@{
        Agent = "Codex"
        Path = [IO.Path]::GetFullPath((Join-Path $basePath $codexRelative))
    }
}

foreach ($destination in $destinations) {
    if ((Test-Path -LiteralPath $destination.Path) -and -not $Force) {
        throw "Existing installation found at $($destination.Path). Re-run with -Force to back it up and replace it."
    }
}

$timestamp = Get-Date -Format "yyyyMMddHHmmss"
foreach ($destination in $destinations) {
    $target = $destination.Path
    $parent = Split-Path -Parent $target

    if ($PSCmdlet.ShouldProcess($target, "Install Signal Scout for $($destination.Agent)")) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null

        if (Test-Path -LiteralPath $target) {
            $backup = "$target.backup-$timestamp"
            if (Test-Path -LiteralPath $backup) {
                throw "Backup path already exists: $backup"
            }
            Move-Item -LiteralPath $target -Destination $backup
            Write-Host "Backed up existing installation to $backup"
        }

        Copy-Item -LiteralPath $source -Destination $target -Recurse
        if (-not (Test-Path -LiteralPath (Join-Path $target "SKILL.md") -PathType Leaf)) {
            throw "Installation verification failed: $target"
        }
        Write-Host "Installed Signal Scout for $($destination.Agent): $target"
    }
}
