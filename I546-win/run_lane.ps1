# run_lane.ps1 -Lane L: #546 part 2, planted tiny holes with narrow dust through code 1's march and zoom
# (notes/wormhole_evolution/bh_vaidya_horizon.py runB, branch wip/i546-horizon 7a55ec8). One process per lane, below-normal priority,
# one thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. A step running after 14 h is ended
# (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i546\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(50400000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 14 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
function Run($t2, $wd, $h) {
  $name = "B_${t2}_${wd}_h$h"
  return ,@("runs_$name", @("bh_vaidya_horizon.py", "runB", "--t2=$t2", "--wd=$wd", "--h=$h", "--out=$raw\runs\$name.json"))
}
$fine = "0.0000390625"; $coarse = "0.000078125"
$steps = @()
if ($Lane -eq 0) { $steps += ,(Run "0.00107" "0.0056" $fine); $steps += ,(Run "0.00182" "0.0224" $fine) }
elseif ($Lane -eq 1) { $steps += ,(Run "0.00107" "0.0028" $fine); $steps += ,(Run "0.00182" "0.0056" $fine) }
elseif ($Lane -eq 2) { $steps += ,(Run "0.00107" "0.0112" $fine); $steps += ,(Run "0.00182" "0.0112" $fine) }
else {
  foreach ($c in @("0.00107 0.0028", "0.00107 0.0056", "0.00107 0.0112", "0.00182 0.0056", "0.00182 0.0112", "0.00182 0.0224")) {
    $t2, $wd = $c.Split(" "); $steps += ,(Run $t2 $wd $coarse)
  }
}
if ($env:I546_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
