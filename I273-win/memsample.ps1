# memsample.ps1: every 10 s, append to memlog.csv the free physical memory and, for this run's python processes (command line holds
# throat_drift.py), pid:parent pid:working set GiB:peak working set GiB; stops when the lanes' done files of the set all exist
# (-Set A1: lane<L>_done into memlog.csv; -Set A2: lane<L>_A2_done into memlog_A2.csv).
# Only reports; it never stops or touches a process. The queue.log pid of a step is the venv launcher; the real python is its child.
param([string]$Set = "A1")
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$sfx = if ($Set -eq "A1") { "" } else { "_$Set" }
$out = "$raw\memlog$sfx.csv"
if (-not (Test-Path $out)) { "time,free_GiB,n_proc,ws_sum_GiB,peak_sum_GiB,pid:ppid:ws_GiB:peak_GiB" | Set-Content $out -Encoding utf8 }
function AllDone { (Test-Path "$raw\lane0$sfx`_done") -and (Test-Path "$raw\lane1$sfx`_done") -and (Test-Path "$raw\lane2$sfx`_done") }
while (-not (AllDone)) {
  $os = Get-CimInstance Win32_OperatingSystem
  $free = [math]::Round($os.FreePhysicalMemory / 1MB, 2)
  $procs = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -like '*throat_drift.py*' })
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
