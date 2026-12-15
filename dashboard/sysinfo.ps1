# One snapshot for the dashboard: memory + the processes that matter for the GPU queue, as JSON.
# Name filter on the CIM query, so this PowerShell never matches itself.
$os = Get-CimInstance Win32_OperatingSystem
$procs = @(Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe' OR Name='tela.exe' OR Name='ffmpeg.exe'" |
    ForEach-Object { [pscustomobject]@{ pid = $_.ProcessId; ppid = $_.ParentProcessId; name = $_.Name; cmd = $_.CommandLine
        start = if ($_.CreationDate) { [int64](($_.CreationDate.ToUniversalTime() - [datetime]'1970-01-01').TotalSeconds) } else { 0 } } })
[pscustomobject]@{
    commit_free_kb = $os.FreeVirtualMemory
    commit_total_kb = $os.TotalVirtualMemorySize
    ram_free_kb = $os.FreePhysicalMemory
    ram_total_kb = $os.TotalVisibleMemorySize
    procs = $procs
} | ConvertTo-Json -Depth 3 -Compress
