# run_lane.ps1 -Lane L: #451, the D = 6 departure slope at B = 0.04, 0.07, 0.2: pairs p*_h -/+ 1e-11, 1e-12 at h = 0.0025 (hk 1) and
# 0.00125 (hk 2), #324's pair driver (departure_lifetime.py pair --B --bis, main bdbc02d). Lane 0: B = 0.2: #326's bisection at hk 2
# resumed from #444's points to 1e-12 (drift_b6_long.py bisect), then its pairs. Lane 1: B = 0.04 and 0.07 from #228's bisections.
# One process per lane at below-normal priority, one thread. Each step's log is logs\<step>.log (numbered, never overwritten);
# rc lines in queue_lane<L>.log. Stop: a step still running after 4 h is ended (its own PIDs only) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $raw
$wt = "C:\Users\nathan\Source\negative-mass-i451\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs\pairs" | Out-Null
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
$I228 = "$root\I228-dh610\runs\bisect"; $I326 = "$root\I326-dh610\runs\bisect"; $B2 = "$raw\runs\bisect_B0.2_hk2"
function Pairs($B, $hk, $bis) {
  $s = @()
  foreach ($d in @("1e-11", "1e-12")) { $s += ,@("pair_B${B}_hk${hk}_d$d", @("departure_lifetime.py", "pair", "--D=6", "--hk=$hk", "--delta=$d", "--tcap=28", "--B=$B", "--bis=$bis", "--out=$raw\runs\pairs")) }
  return $s
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("bisect_B0.2_hk2", @("drift_b6_long.py", "bisect", "--B=0.2", "--hk=2", "--out=$B2", "--resume=$root\I444-win\runs\bisect_B0.2_hk2\D6_B0.2_h0.00125\points.jsonl", "--tol=1e-12"))
  $steps += Pairs "0.2" "1" $I326
  $steps += Pairs "0.2" "2" $B2
} else {
  foreach ($B in @("0.04", "0.07")) { foreach ($hk in @("1", "2")) { $steps += Pairs $B $hk $I228 } }
}
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
