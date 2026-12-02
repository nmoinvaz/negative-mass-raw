# memsample.ps1: every 10 s, append to memlog.csv the free physical memory and, for this run's python processes (command line holds
# bh_phantom_endstate), pid:parent pid:working set GiB:peak working set GiB; stops when lane0_done to lane3_done exist.
# Only reports; it never stops or touches a process. The queue pid of a step is the venv launcher; the real python is its child.
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = "$raw\memlog.csv"
if (-not (Test-Path $out)) { "time,free_GiB,n_proc,ws_sum_GiB,peak_sum_GiB,pid:ppid:ws_GiB:peak_GiB" | Set-Content $out -Encoding utf8 }
function AllDone { (Test-Path "$raw\lane0_done") -and (Test-Path "$raw\lane1_done") -and (Test-Path "$raw\lane2_done") -and (Test-Path "$raw\lane3_done") }
while (-not (AllDone)) {
  $os = Get-CimInstance Win32_OperatingSystem
  $free = [math]::Round($os.FreePhysicalMemory / 1MB, 2)
  $procs = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { ($_.CommandLine -like '*bh_phantom_endstate*' -or $_.CommandLine -like '*bh_endstate_second*') })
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
