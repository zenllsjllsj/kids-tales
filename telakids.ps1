# Tela Kids dashboard control: .\telakids.ps1 start | stop | restart | status | open [-DryRun]
# Stop ends only the dashboard server (by its saved PID). A render it started keeps running and is picked up again
# on the next start; stop a render from the dashboard's job queue instead.
param([ValidateSet('start', 'stop', 'status', 'open', 'restart')][string]$cmd = 'status', [switch]$DryRun)

$root = $PSScriptRoot
$dash = Join-Path $root 'dashboard'
$state = Join-Path $dash 'state'
$pidFile = Join-Path $state 'server.pid'
$log = Join-Path $state 'server.log'
$port = 3600
$py = (Get-Command python -ErrorAction SilentlyContinue).Source

function Get-ServerProc {
    if (Test-Path $pidFile) {
        $id = [int](Get-Content $pidFile -Raw)
        $p = Get-CimInstance Win32_Process -Filter "ProcessId=$id" -ErrorAction SilentlyContinue
        if ($p -and $p.CommandLine -like '*dashboard*server.py*') { return $p }
    }
    return $null
}

function Show-Status {
    $p = Get-ServerProc
    if (-not $p) { Write-Output "Tela Kids dashboard: stopped"; return }
    try {
        $s = Invoke-RestMethod "http://127.0.0.1:$port/api/system" -TimeoutSec 15
        Write-Output ("Tela Kids dashboard: running (pid {0}) http://localhost:{1} | commit free {2} GB | queue {3}{4}" -f `
            $p.ProcessId, $port, $s.commit_free_gb, $s.queue, $(if ($s.dry_run) { ' | DRY RUN' } else { '' }))
    } catch { Write-Output "Tela Kids dashboard: pid $($p.ProcessId) alive but not answering on :$port (see dashboard\state\server.log)" }
}

switch ($cmd) {
    'start' {
        if (Get-ServerProc) { Show-Status; break }
        if (-not $py) { Write-Output "python not found on PATH"; break }
        New-Item -ItemType Directory -Force $state | Out-Null
        $args = @("`"$dash\server.py`"", '--port', $port)
        if ($DryRun) { $args += '--dry-run' }
        $p = Start-Process -FilePath $py -ArgumentList $args -WorkingDirectory $dash -WindowStyle Hidden `
            -RedirectStandardOutput $log -RedirectStandardError "$log.err" -PassThru
        Set-Content -Path $pidFile -Value $p.Id -Encoding ascii
        for ($i = 0; $i -lt 40; $i++) {
            Start-Sleep -Milliseconds 500
            try { Invoke-RestMethod "http://127.0.0.1:$port/api/settings" -TimeoutSec 2 | Out-Null; break } catch {}
        }
        Show-Status
    }
    'stop' {
        $p = Get-ServerProc
        if ($p) { Stop-Process -Id $p.ProcessId -Force; Remove-Item $pidFile -ErrorAction SilentlyContinue; Write-Output "Tela Kids dashboard: stopped (pid $($p.ProcessId))" }
        else { Write-Output "Tela Kids dashboard: not running" }
    }
    'restart' { & $PSCommandPath stop; & $PSCommandPath start -DryRun:$DryRun }
    'open' { Start-Process "http://localhost:$port" }
    default { Show-Status }
}
