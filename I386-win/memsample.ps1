# memsample.ps1: every 30 s, append to memlog.csv the free physical memory and the working sets of this run's python processes
# (command line holds settled_mass_prompt_wide.py); stops when run_done exists. Only reports; it never stops or touches a process.
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = "$raw\memlog.csv"
if (-not (Test-Path $out)) { "time,free_GiB,n_proc,ws_sum_GiB,peak_sum_GiB,per_process_id:ws_GiB:peak_GiB" | Set-Content $out -Encoding utf8 }
while (-not (Test-Path "$raw\run_done")) {
  $os = Get-CimInstance Win32_OperatingSystem
  $free = [math]::Round($os.FreePhysicalMemory / 1MB, 2)
  $ids = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -like '*settled_mass_prompt_wide.py*' } | ForEach-Object { $_.ProcessId })
  $ws = 0.0; $pk = 0.0; $per = @()
  foreach ($i in $ids) {
    $p = Get-Process -Id $i -ErrorAction SilentlyContinue
    if ($p) {
      $w = $p.WorkingSet64 / 1GB; $k = $p.PeakWorkingSet64 / 1GB
      $ws += $w; $pk += $k
      $per += ("{0}:{1:N2}:{2:N2}" -f $i, $w, $k)
    }
  }
  "{0},{1},{2},{3:N2},{4:N2},{5}" -f (Get-Date -Format s), $free, $ids.Count, $ws, $pk, ($per -join ' ') | Add-Content $out -Encoding utf8
  Start-Sleep -Seconds 30
}
