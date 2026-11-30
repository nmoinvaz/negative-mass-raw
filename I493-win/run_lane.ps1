# run_lane.ps1 -Lane L: #493, the D = 6 departure slope pairs again, with p*_h bisected on this machine (#451's pairs at the finest h did not
# separate on dh610's p*_h) and B = 0.2 to t = 75 (#451 capped it at 28). Code: main bdbc02d or later, unchanged (drift_b6_long.py bisect,
# departure_lifetime.py pair). Lane 0: B = 0.04 at hk 1 and 2. Lane 1: B = 0.07 at hk 2, then B = 0.2 at hk 1. Lane 2: B = 0.2 at hk 2 from
# #451's bisection on this machine. A bisection reuses only #228's or #326's points farther than 1e-9 from their p*_h (resume\*.jsonl).
# One process per lane at below-normal priority, one thread. Each step's log is logs\<step>.log (numbered, never overwritten);
# rc lines in queue_lane<L>.log. Stop: a step still running after 4 h is ended (its own PIDs only) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $raw
$wt = "C:\Users\nathan\Source\negative-mass-i451\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs\pairs", "$raw\runs\bisect" | Out-Null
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
$BIS = "$raw\runs\bisect"; $B2 = "$root\I451-win\runs\bisect_B0.2_hk2"
function Bisect($B, $hk, $h, $capm) {
  $a = @("drift_b6_long.py", "bisect", "--B=$B", "--hk=$hk", "--out=$BIS", "--resume=$raw\resume\D6_B${B}_h$h.jsonl", "--tol=1e-12")
  if ($capm) { $a += "--capm=$capm" }
  return ,@("bisect_B${B}_hk$hk", $a)
}
function Pairs($B, $hk, $bis, $tcap) {
  $s = @()
  foreach ($d in @("1e-11", "1e-12")) { $s += ,@("pair_B${B}_hk${hk}_d$d", @("departure_lifetime.py", "pair", "--D=6", "--hk=$hk", "--delta=$d", "--tcap=$tcap", "--B=$B", "--bis=$bis", "--out=$raw\runs\pairs")) }
  return $s
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,(Bisect "0.04" "1" "0.0025" "0,0")
  $steps += Pairs "0.04" "1" $BIS "28"
  $steps += ,(Bisect "0.04" "2" "0.00125" "0,0")
  $steps += Pairs "0.04" "2" $BIS "28"
} elseif ($Lane -eq 1) {
  $steps += ,(Bisect "0.07" "2" "0.00125" "0,0")
  $steps += Pairs "0.07" "2" $BIS "28"
  $steps += ,(Bisect "0.2" "1" "0.0025" "")
  $steps += Pairs "0.2" "1" $BIS "75"
} else {
  $steps += Pairs "0.2" "2" $B2 "75"
}
if ($env:I493_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
