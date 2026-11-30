# run_lane.ps1 -Lane L: #498, G's ET edge at B = 0.175 and 0.2 at h = 0.0125 and 0.02 (D = 4, X = 30), for e(h) at five h with #397's
# 0.0025 and #382's 0.005, 0.01. Code: main 13247bb or later, unchanged: settled_mass_b_stall_jobs.py (#286's stall scans, p*_h) and
# settled_mass_prompt_edge0025.py edge --tol=5e-11 (#411's driver; it reads p*_h from I266-mac first, then this folder's scans).
# Lane 0: scan B = 0.175 at h = 0.0125, then the edges at (0.175, 0.0125) and (0.175, 0.02; p*_h from I266-mac). Lane 1: scans B = 0.2 at
# h = 0.0125 and 0.02, then the edges at (0.2, 0.0125) and (0.2, 0.02). One process per lane, below-normal priority, one thread. Each
# step's log is logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. Stop: a step running after 4 h is ended
# (its own PIDs and their children only) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i498\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(14400000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 4 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
function Edge($B, $h) {
  return ,@("edge_B${B}_h$h", @("settled_mass_prompt_edge0025.py", "edge", "--raw=$raw", "--B=$B", "--h=$h", "--tol=5e-11"))
}
$steps = @()
$steps += ,@("scan_lane$Lane", @("settled_mass_b_stall_jobs.py", "--raw=$raw", "--jobs=$raw\jobs_lane$Lane.txt", "--lane=0", "--nlanes=1"))
if ($Lane -eq 0) {
  $steps += ,(Edge "0.175" "0.0125")
  $steps += ,(Edge "0.175" "0.02")
} else {
  $steps += ,(Edge "0.2" "0.0125")
  $steps += ,(Edge "0.2" "0.02")
}
if ($env:I498_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
