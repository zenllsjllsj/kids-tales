param([string]$pat)
# count python.exe processes whose command line contains $pat (Name filter = never matches this PowerShell itself)
@(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -like "*$pat*" }).Count
