# run_lane.ps1 -Phase P -Lane L: #480, G's tuned pair restarted at a third corner, t2 = 26, and members chained from it, as a blind
# test of #447's refit. Lane 0: h = 0.01; lane 1: h = 0.005. Code: #388's settled_mass_restart2.py and #400's
# settled_mass_restart_chain2.py, unchanged (main e938771 or later). One process per lane at below-normal priority, one thread.
# Phases, each started by the coordinator: restart (base2, repro2, tune2, read2 at t2 = 26) -> depart (each target's departure
# state) -> [the coordinator commits blind\prediction.json] -> chain (fates and chain of each member, gated on that commit).
# Each step's log is logs\<phase>_h<h>\<step>.log (numbered, never overwritten); rc lines in queue_<phase>_lane<L>.log. Stop: a step
# still running after 2 h is ended (its own PIDs only) and the lane records "stopped".
param([string]$Phase = "restart", [int]$Lane = 0, [string]$PredCommit = "")
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $raw
$wt = "C:\Users\nathan\Source\negative-mass-i480\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$h = @("0.01", "0.005")[$Lane]
$i284 = "$root\I284-mac\runs"
$R = "$raw\runs\h$h"; $G = "$R\grid"
$L = "$raw\logs\${Phase}_h$h"
New-Item -ItemType Directory -Force $L, $G | Out-Null
$targets = @(32, 36, 40, 44, 48, 52, 56)
function Step($name, $argv) {
  $log = "$L\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$L\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_${Phase}_lane$Lane.log"
  if (-not $p.WaitForExit(7200000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 2 h" | Add-Content "$raw\queue_${Phase}_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_${Phase}_lane$Lane.log"
  return $p.ExitCode
}
$steps = @()
if ($Phase -eq "restart") {
  $steps += ,@("base2", @("settled_mass_restart2.py", "base2", "--h=$h", "--arm=grid", "--t2=26", "--i284=$i284", "--out=$G"))
  $steps += ,@("repro2", @("settled_mass_restart2.py", "repro2", "--base=$G", "--out=$G", "--i284=$i284"))
  $steps += ,@("tune2", @("settled_mass_restart2.py", "tune2", "--base=$G", "--out=$G\tune", "--rays=grid"))
  $steps += ,@("read2", @("settled_mass_restart2.py", "read2", "--base=$G", "--tune=$G\tune", "--out=$G\read", "--rays=grid"))
} elseif ($Phase -eq "depart") {
  foreach ($k in $targets) { $steps += ,@("depart_t$k", @("settled_mass_restart_chain2.py", "depart", "--h=$h", "--t=$k", "--out=$R\t$k", "--i388=$raw", "--i284=$root\I284-mac")) }   # depart joins "runs" itself (#480 fix)
} elseif ($Phase -eq "chain") {
  if (-not $PredCommit) { "no -PredCommit" | Set-Content "$raw\${Phase}_lane${Lane}_done"; exit 2 }
  $chainTargets = @(32, 36, 40, 44, 48)                    # the gating targets of blind\prediction.json (read within 0.05 at both h)
  foreach ($k in $chainTargets) { $steps += ,@("chain_t$k", @("settled_mass_restart_chain2.py", "chain", "--h=$h", "--t=$k", "--out=$R\t$k", "--i388=$raw", "--pred=$raw\blind\prediction.json", "--pred_commit=$PredCommit")) }
} else { "unknown phase $Phase" | Set-Content "$raw\${Phase}_lane${Lane}_done"; exit 2 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\${Phase}_lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\${Phase}_lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\${Phase}_lane${Lane}_done"
