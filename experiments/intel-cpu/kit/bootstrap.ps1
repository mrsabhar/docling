# Docling Intel CPU test kit, Windows (PowerShell 5.1+ or pwsh 7+).
#
#   irm https://raw.githubusercontent.com/mrsabhar/docling/intel-cpu-study/experiments/intel-cpu/kit/bootstrap.ps1 -OutFile bootstrap.ps1
#   powershell -ExecutionPolicy Bypass -File .\bootstrap.ps1 -Label <name> [-Quick]
# or, inside an existing checkout:
#   .\experiments\intel-cpu\kit\bootstrap.ps1 -Label <name> [-Quick]
#
# Needs: git. Installs uv if it is missing.
[CmdletBinding()]
param(
    [string]$Label = "",
    [switch]$Quick,
    [string[]]$Only = @(),
    [string[]]$Skip = @(),
    [string[]]$Docs = @(),
    [switch]$NoRoofline,
    [string]$RepoUrl = "https://github.com/mrsabhar/docling",
    [string]$Branch = "intel-cpu-study",
    [string]$Dest = (Join-Path $HOME "docling-intel-kit")
)
$ErrorActionPreference = "Stop"

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    powershell -ExecutionPolicy Bypass -c "irm https://astral.sh/uv/install.ps1 | iex"
    $env:Path = "$HOME\.local\bin;$env:Path"
}

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
if ($here -and (Test-Path (Join-Path $here "run_all.py"))) {
    $repo = Resolve-Path (Join-Path $here "..\..\..")
} else {
    if (-not (Test-Path (Join-Path $Dest ".git"))) {
        git -c core.longpaths=true clone --branch $Branch --single-branch $RepoUrl $Dest
    } else {
        git -C $Dest fetch origin $Branch; git -C $Dest checkout $Branch; git -C $Dest pull --ff-only
    }
    $repo = $Dest
}
Set-Location $repo
Write-Host "kit commit: $(git rev-parse HEAD)"

$env:OPENVINO_TELEMETRY_OPT_OUT = "1"
$env:HF_HUB_DISABLE_TELEMETRY = "1"
$project = "experiments/intel-cpu/uvproject"
uv sync --frozen --project $project
if ($LASTEXITCODE -ne 0) { throw "uv sync failed" }

$kitArgs = @()
if ($Label) { $kitArgs += @("--label", $Label) }
if ($Quick) { $kitArgs += "--quick" }
if ($Only.Count -gt 0) { $kitArgs += @("--only") + $Only }
if ($Skip.Count -gt 0) { $kitArgs += @("--skip") + $Skip }
if ($Docs.Count -gt 0) { $kitArgs += @("--docs") + $Docs }
if ($NoRoofline) { $kitArgs += "--no-roofline" }
uv run --frozen --no-sync --project $project python experiments/intel-cpu/kit/run_all.py @kitArgs
exit $LASTEXITCODE
