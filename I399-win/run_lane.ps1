# run_lane.ps1 -Lane L: #399, the order in h of G's settled mass at #387's restart members t_dep = 26 and 38, at two more h.
# Lane 0: h = 0.02 (#267's stored p*_h and member). Lane 1: h = 0.0025 (p*_h and the member bisected here first, in i267\ in
# #267's layout, read through SETTLED_I267). Then #284's restart (base, tune, read on the grid rays) and #387's member chain at
# t_dep = 26 and 38. Code main b0e25b3 or later, unchanged. One process per lane at below-normal priority, one thread.
# Each step's log is logs\h<h>\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. Stop: a step still
# running after 2 h is ended (its own PIDs only) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i399\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$h = @("0.02", "0.0025")[$Lane]
$L = "$raw\logs\h$h"; $C0 = "$raw\runs\h$h\c0"; $CH = "$raw\chain\h$h\grid"
New-Item -ItemType Directory -Force $L, $C0, $CH | Out-Null
function Step($name, $argv) {
  $log = "$L\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$L\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(7200000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 2 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
$steps = @()
if ($Lane -eq 1) {
  $env:SETTLED_I267 = "$raw\i267"
  $M = "$raw\i267\runs\G_B0.1\h$h"
  New-Item -ItemType Directory -Force "$M\pstar", "$M\e11\member" | Out-Null
  if (-not (Test-Path "$M\pstar\summary.json")) { $steps += ,@("pstar", @("settled_mass_member.py", "pstar", "--h=$h", "--out=$M\pstar")) }   # kept from a finished run
  $steps += ,@("member_e11", @("settled_mass_member.py", "member", "--h=$h", "--e=11", "--out=$M\e11\member", "--pstar=$raw\i267\runs"))   # load_pstar joins G_B0.1\h<h>\pstar itself
}
$steps += ,@("c0_base", @("settled_mass_restart.py", "base", "--h=$h", "--e=11", "--t1=18", "--c=0", "--out=$C0"))
$steps += ,@("c0_tune_grid", @("settled_mass_restart.py", "tune", "--base=$C0", "--out=$C0\tune_grid", "--rays=grid"))
$steps += ,@("c0_read_grid", @("settled_mass_restart.py", "read", "--base=$C0", "--tune=$C0\tune_grid", "--out=$C0\read_grid", "--rays=grid", "--dp=1"))
foreach ($k in @(26, 38)) { $steps += ,@("chain_t$k", @("settled_mass_restart_chain.py", "member", "--h=$h", "--arm=grid", "--t=$k", "--out=$CH\t$k", "--i284=$raw")) }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
