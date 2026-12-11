$p = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*ComfyUI\main.py*' }
foreach ($x in $p) { Stop-Process -Id $x.ProcessId -Force; "stopped ComfyUI pid $($x.ProcessId)" }
if (-not $p) { "ComfyUI not running" }
