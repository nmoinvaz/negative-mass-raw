# memsample.ps1: every 10 s, append to memlog.csv the free physical memory and, for this run's python processes (command line holds
# settled_mass_restart), pid:parent pid:working set GiB:peak working set GiB; stops when the current phase's two lane files exist (pass -Phase).
# Only reports; it never stops or touches a process. The queue pid of a step is the venv launcher; the real python is its child.
param([string]$Phase = "restart")
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = "$raw\memlog_$Phase.csv"
if (-not (Test-Path $out)) { "time,free_GiB,n_proc,ws_sum_GiB,peak_sum_GiB,pid:ppid:ws_GiB:peak_GiB" | Set-Content $out -Encoding utf8 }
function AllDone { (Test-Path "$raw\${Phase}_lane0_done") -and (Test-Path "$raw\${Phase}_lane1_done") }
while (-not (AllDone)) {
  $os = Get-CimInstance Win32_OperatingSystem
  $free = [math]::Round($os.FreePhysicalMemory / 1MB, 2)
  $procs = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -like '*settled_mass_restart*' })
  $ws = 0.0; $pk = 0.0; $per = @()
  foreach ($c in $procs) {
    $p = Get-Process -Id $c.ProcessId -ErrorAction SilentlyContinue
    if ($p) {
      $w = $p.WorkingSet64 / 1GB; $k = $p.PeakWorkingSet64 / 1GB
      $ws += $w; $pk += $k
      $per += ("{0}:{1}:{2:N2}:{3:N2}" -f $c.ProcessId, $c.ParentProcessId, $w, $k)
    }
  }
  "{0},{1},{2},{3:N2},{4:N2},{5}" -f (Get-Date -Format s), $free, $procs.Count, $ws, $pk, ($per -join ' ') | Add-Content $out -Encoding utf8
  Start-Sleep -Seconds 10
}
