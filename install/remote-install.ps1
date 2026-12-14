# One-line installer (Windows PowerShell):
#   irm https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.ps1 | iex
$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/fifitrujilloPD/job-application-assistant"
$Dest = Join-Path $HOME ".job-application-assistant"
$Target = if ($env:JAA_TARGET) { $env:JAA_TARGET } else { "all" }

if (Get-Command git -ErrorAction SilentlyContinue) {
  if (Test-Path (Join-Path $Dest ".git")) { git -C $Dest pull -q --ff-only }
  else { if (Test-Path $Dest) { Remove-Item -Recurse -Force $Dest }; git clone -q --depth 1 "$RepoUrl.git" $Dest }
} else {
  $zip = Join-Path $env:TEMP "jaa.zip"
  Invoke-WebRequest "$RepoUrl/archive/refs/heads/main.zip" -OutFile $zip
  $tmp = Join-Path $env:TEMP "jaa"
  if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
  Expand-Archive $zip $tmp
  if (Test-Path $Dest) { Remove-Item -Recurse -Force $Dest }
  Move-Item (Join-Path $tmp "job-application-assistant-main") $Dest
}
Write-Host "Downloaded to $Dest"
& powershell -ExecutionPolicy Bypass -File (Join-Path $Dest "install\install.ps1") -Target $Target
