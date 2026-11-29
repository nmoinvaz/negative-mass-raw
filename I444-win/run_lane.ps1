# run_lane.ps1 -Lane L: #444 / #445, G at D = 6 at h = 0.00125 (hk = 2), drift_b6_long.py (#326), one process at a time at below-normal
# priority. Lane 0 = #445: B = 0.15, the bisection resumed from #326's HC points to 1e-12, then the pair -/+ 1e-10 on X = 60.
# Lane 1 = #444: B = 0.2, the bisection to 5e-10, then the pairs -/+ 3e-9 at hk = 2 and hk = 1 on X = 60.
# Each step's log is logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log; a failed step stops the lane.
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i444\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$r326 = "C:\Users\nathan\Source\negative-mass-raw\I326-dh610\runs\bisect_hc\D6_B0.15_h0.00125\points.jsonl"
$env:NUMBA_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  $p.WaitForExit()
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
if ($Lane -eq 0) {
  $steps = @(
    @("bisect_B0.15_hk2", @("$wt\drift_b6_long.py", "bisect", "--B=0.15", "--hk=2", "--out=$raw\runs\bisect_B0.15_hk2", "--resume=$r326", "--tol=1e-12", "--capm=2.0,1.8")),
    @("pair_B0.15_hk2", @("$wt\drift_b6_long.py", "pair", "--B=0.15", "--hk=2", "--delta=1e-10", "--bis=$raw\runs\bisect_B0.15_hk2", "--out=$raw\runs\pair_B0.15_hk2", "--tcap=60"))
  )
} else {
  $steps = @(
    @("bisect_B0.2_hk2", @("$wt\drift_b6_long.py", "bisect", "--B=0.2", "--hk=2", "--out=$raw\runs\bisect_B0.2_hk2", "--tol=5e-10")),
    @("pair_B0.2_hk2", @("$wt\drift_b6_long.py", "pair", "--B=0.2", "--hk=2", "--delta=3e-9", "--bis=$raw\runs\bisect_B0.2_hk2", "--out=$raw\runs\pair_B0.2_hk2", "--tcap=60")),
    @("pair_B0.2_hk1", @("$wt\drift_b6_long.py", "pair", "--B=0.2", "--hk=1", "--delta=3e-9", "--bis=C:\Users\nathan\Source\negative-mass-raw\I326-dh610\runs\bisect", "--out=$raw\runs\pair_B0.2_hk1", "--tcap=60"))
  )
}
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
