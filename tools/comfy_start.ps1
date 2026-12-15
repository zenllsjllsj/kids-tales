# Start ComfyUI (portable build) with UTF-8 console IO and a UTF-8 log in <Root>\logs\comfyui_<time>.log.
#   powershell -File comfy_start.ps1 -Root C:\AI\ComfyUI_windows_portable [extra ComfyUI flags ...]
# kt.restart_comfy() calls this when config.json has no "comfy_launcher". Extra flags (--reserve-vram 2,
# --fast-disk, --whitelist-custom-nodes ...) are passed straight to ComfyUI\main.py.
param([string]$Root)
if (-not $Root) { $Root = Split-Path -Parent $MyInvocation.MyCommand.Path }
Set-Location $Root
$env:PYTHONIOENCODING = 'utf-8'   # a node printing an emoji kills startup on a non-UTF-8 console (cp874 Thai etc.)

$logDir = Join-Path $Root 'logs'
if (-not (Test-Path $logDir)) { New-Item -ItemType Directory -Path $logDir | Out-Null }
$log = Join-Path $logDir ("comfyui_{0:yyyyMMdd_HHmmss}.log" -f (Get-Date))
Get-ChildItem $logDir -Filter 'comfyui_*.log' -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending | Select-Object -Skip 20 | Remove-Item -Force -ErrorAction SilentlyContinue
Write-Host "ComfyUI log -> $log"

$writer = New-Object System.IO.StreamWriter($log, $false, (New-Object System.Text.UTF8Encoding($false)))
$writer.AutoFlush = $true
try {
    & ".\python_embeded\python.exe" -X utf8 -s ComfyUI\main.py --windows-standalone-build @args 2>&1 |
        ForEach-Object { $line = "$_"; Write-Host $line; $writer.WriteLine($line) }
}
finally { $writer.Close() }
