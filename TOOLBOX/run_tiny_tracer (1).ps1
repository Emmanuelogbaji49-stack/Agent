# PowerShell helper to run tiny_tracer
# Usage: .\run_tiny_tracer.ps1 <target_exe> [args]

param(
    [Parameter(Mandatory = $true)]
    [string]$TargetExe,
    [Parameter(Mandatory = $false)]
    [string[]]$Args
)

$tracerPath = Join-Path $PSScriptRoot 'tiny_tracer'  # Adjust if needed
$exePath = Join-Path $tracerPath 'tiny_tracer32.exe' # or tiny_tracer64.exe for 64-bit

if (!(Test-Path $exePath)) {
    Write-Error "tiny_tracer executable not found: $exePath"
    exit 1
}

$allArgs = @($TargetExe) + $Args
& $exePath @allArgs
