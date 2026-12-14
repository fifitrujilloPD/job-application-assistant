# Job Application Assistant installer (Windows PowerShell)
# Usage: powershell -ExecutionPolicy Bypass -File install\install.ps1 [-Target claude|cursor|codex|all] [-Workspace "$HOME\JobSearch"] [-NoDeps]
param(
  [ValidateSet("claude", "cursor", "codex", "all")] [string]$Target = "all",
  [string]$Workspace = "$HOME\JobSearch",
  [switch]$NoDeps
)
$ErrorActionPreference = "Stop"
$Repo = Split-Path -Parent $PSScriptRoot
$Skill = Join-Path $Repo "skills\job-application-assistant"
$Name = "job-application-assistant"

function Copy-Skill($Dest) {
  New-Item -ItemType Directory -Force -Path $Dest | Out-Null
  $to = Join-Path $Dest $Name
  if (Test-Path $to) { Remove-Item -Recurse -Force $to }
  Copy-Item -Recurse $Skill $to
  Write-Host "  OK skill installed in $to"
}

Write-Host "Installing Job Application Assistant (target: $Target)"
if ($Target -in "claude", "all") { Copy-Skill "$HOME\.claude\skills" }
if ($Target -in "cursor", "all") {
  Copy-Skill "$HOME\.cursor\skills"
  New-Item -ItemType Directory -Force -Path "$HOME\.cursor\rules" | Out-Null
  Copy-Item (Join-Path $Repo "adapters\cursor\$Name.mdc") "$HOME\.cursor\rules\$Name.mdc" -Force
  Write-Host "  OK Cursor rule installed"
}
if ($Target -in "codex", "all") { Copy-Skill "$HOME\.codex\skills"; Copy-Skill "$HOME\.agents\skills" }

# Workspace (never overwrites existing profile files)
foreach ($d in "profile", "applications", "tracker") { New-Item -ItemType Directory -Force -Path (Join-Path $Workspace $d) | Out-Null }
foreach ($f in "answers.md", "master-resume.md", "preferences.md") {
  $dst = Join-Path $Workspace "profile\$f"
  if (-not (Test-Path $dst)) { Copy-Item (Join-Path $Skill "templates\$f") $dst }
}
$agents = Join-Path $Workspace "AGENTS.md"
if (-not (Test-Path $agents)) { Copy-Item (Join-Path $Repo "adapters\codex\AGENTS.md") $agents }
$local = Join-Path $Workspace $Name
if (-not (Test-Path $local)) { Copy-Item -Recurse $Skill $local }
Write-Host "  OK workspace ready at $Workspace"

if (-not $NoDeps) {
  $py = Get-Command python -ErrorAction SilentlyContinue
  if (-not $py) { $py = Get-Command py -ErrorAction SilentlyContinue }
  if ($py) {
    & $py.Source -m pip install --user --quiet python-docx pypdf openpyxl
    Write-Host "  OK Python packages installed"
  } else {
    Write-Host "  ! Python 3 not found: install it from python.org (check 'Add to PATH')"
  }
  if (-not (Test-Path "C:\Program Files\LibreOffice\program\soffice.exe")) {
    Write-Host "  ! LibreOffice not found (optional, for PDF export): https://www.libreoffice.org/download/"
  }
}

Write-Host ""
Write-Host "Done. Open $Workspace in Claude Code, Cursor or Codex and say: 'Set up my job-search profile'."
Write-Host "For claude.ai or ChatGPT, see README.md."
