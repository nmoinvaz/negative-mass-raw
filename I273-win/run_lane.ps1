# run_lane.ps1 -Lane L: #273's D = 5 stall runs of throat_drift.py (#255), one lane of three, one process at a time at below-normal
# priority; writes lane<L>_done. Each step's log is logs\<step>.log (numbered, never overwritten); rc in queue.log; a failed step stops the lane.
param([int]$Lane = 0, [string]$Set = "A1")
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i273\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:NUMBA_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane${Lane}_${Set}.log"
  $p.WaitForExit()
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane${Lane}_${Set}.log"
  return $p.ExitCode
}
$sets = @{ "A1" = @{ 0 = ,@("0.01", "1"); 1 = ,@("0.014", "1"); 2 = @(@("0.03", "1"), @("0.04", "0")) };      # unary comma: a one-pair lane stays a list of pairs
           "A2" = @{ 0 = ,@("0.01", "2"); 1 = ,@("0.014", "2"); 2 = ,@("0.03", "2") } }
$jobs = $sets[$Set]
foreach ($j in $jobs[$Lane]) {
  $B = $j[0]; $hk = $j[1]
  $rc = Step "D5_B${B}_hk$hk" @("$wt\throat_drift.py", "bisect_stall", "--D=5", "--B=$B", "--hk=$hk", "--delta=1e-12", "--out=$raw\runs\D5_B${B}_hk$hk")
  if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_${Set}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_${Set}_done"
