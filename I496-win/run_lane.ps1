# run_lane.ps1 -Lane L: #496, #365's independent ghost solver on three D = 4 boxes (notes/wormhole_next/ghost_indep_search.py, main
# e9da5fe or later, unchanged), then k7 on every zero found inside its box (k7_after_find.py, this folder). Lane 0: l = 1, box
# (-0.8, 0.1) x (0.9118, 1.9). Lane 1: l = 1, box (-3.0, -1.9) x (-0.9118, 0.9118). Lane 2: l = 2, box (-2.0, -1.2) x (-0.9118, 0.9118).
# The D = 4 background is choptuik-large-d's hp/data/lowD_states/lowDn_D4.0000_M64.npz (read only; sha256 5f425806...). Outputs in
# this folder's zeros\. One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never overwritten); rc
# lines in queue_lane<L>.log. Stop: a step running after 12 h is ended (its own PIDs and their children only); the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i496\notes\wormhole_next"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\zeros" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(43200000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 12 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
$box = @{ 0 = @("1", "-0.8", "0.1", "0.9118", "1.9", "D4_l1_box1"); 1 = @("1", "-3.0", "-1.9", "-0.9118", "0.9118", "D4_l1_box2"); 2 = @("2", "-2.0", "-1.2", "-0.9118", "0.9118", "D4_l2_box3"); 3 = @("1", "-3.0", "-1.9", "-0.85", "0.85", "D4_l1_box2b") }[$Lane]
$ell, $tag = $box[0], $box[5]
$steps = @()
$steps += ,@("find_$tag", @("ghost_indep_search.py", "find", "--D", "4", "--ell", $ell, "--rect", $box[1], $box[2], $box[3], $box[4], "--tag=$tag", "--raw=$raw"))
$steps += ,@("k7_$tag", @("$raw\k7_after_find.py", "--find=$raw\zeros\$tag.jsonl", "--raw=$raw", "--D=4", "--ell=$ell"))
if ($env:I496_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
