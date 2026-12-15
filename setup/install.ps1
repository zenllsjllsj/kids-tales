# kids-tales installer for Windows + NVIDIA. Run from the repo folder:
#   powershell -ExecutionPolicy Bypass -File setup\install.ps1 -ComfyRoot C:\AI\ComfyUI_windows_portable -TelaDir C:\AI\tela
#   powershell -ExecutionPolicy Bypass -File setup\install.ps1 -Doctor        (only check this PC)
# Extra switches go to setup.py: -Yes (no questions), -Smoke (5 s test render), -Groups tela,boards,audio
param(
    [string]$ComfyRoot,
    [string]$TelaDir,
    [string]$Groups = 'tela,boards,audio',
    [switch]$Yes,
    [switch]$Smoke,
    [switch]$Doctor
)
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot

function Get-Python {
    foreach ($c in @('python', 'py')) {
        $cmd = Get-Command $c -ErrorAction SilentlyContinue
        if ($cmd -and $cmd.Source -notlike '*WindowsApps*') {
            $v = & $cmd.Source -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>$null
            if ($v -and [version]$v -ge [version]'3.11') { return $cmd.Source }
        }
    }
    return $null
}

$py = Get-Python
if (-not $py) {
    Write-Output "Python 3.11+ was not found."
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        $ans = if ($Yes) { 'y' } else { Read-Host "Install Python 3.11 with winget? [y/N]" }
        if ($ans -match '^(y|yes)$') {
            winget install -e --id Python.Python.3.11 --accept-package-agreements --accept-source-agreements
            Write-Output "Python installed. Open a NEW PowerShell window and run this installer again."
        }
    } else { Write-Output "Install Python 3.11+ from python.org (tick 'Add python.exe to PATH'), then run this again." }
    exit 1
}

if ($Doctor) { & $py "$here\setup.py" doctor --groups $Groups; exit $LASTEXITCODE }

$a = @("$here\setup.py", 'install', '--groups', $Groups)
if ($ComfyRoot) { $a += @('--comfy-root', $ComfyRoot) }
if ($TelaDir) { $a += @('--tela-dir', $TelaDir) }
if ($Yes) { $a += '--yes' }
if ($Smoke) { $a += '--smoke' }
& $py @a
exit $LASTEXITCODE
