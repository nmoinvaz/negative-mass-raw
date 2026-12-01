# run_lane.ps1 -Lane L: #514, the least horizon radius r_min of the small holes a phantom pulse leaves (C = 0.19, 0.2, 0.25, 0.3, 0.5),
# in both codes at finer h: code 1 = notes/wormhole_evolution/bh_phantom_endstate.py (h = 0.00015625, 0.000078125) into runs\, code 2 =
# bh_endstate_second.py (h = 0.0003125, 0.00015625) into runs2\. Main 0aa842c or later. Box x+ <= 14, x- <= 3, rcut 0.02, R = 16, 6 levels;
# data as #513 (dA = 0.05, B = 0.3, third pulse at x+ = 5.5, width 0.4, eps3 = -1). One process per lane, below-normal priority, one
# thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. A step running after 6 h is ended (its own
# PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i514\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs", "$raw\runs2" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(21600000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 6 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
function C1($tag, $h, $C) {
  $name = "c1_${tag}_C$C"
  return ,@($name, @("bh_phantom_endstate.py", "run", "--h=$h", "--C=$C", "--eps3=-1", "--rcut=0.02", "--XP=14", "--YM=3.0", "--R=16", "--levels=6",
    "--dA=0.05", "--B=0.3", "--xc3=5.5", "--w3=0.4", "--out=$raw\runs\${tag}_C${C}_e-1_rc0.02.json"))
}
function C2($tag, $h, $C) {
  $name = "c2_${tag}_C$C"
  return ,@($name, @("bh_endstate_second.py", "run", "--h=$h", "--C=$C", "--eps3=-1", "--rcut=0.02", "--XP=14", "--YM=3.0", "--R=16", "--levels=6",
    "--out=$raw\runs2\sc_${tag}_C${C}_e-1.json"))
}
$all = @("0.19", "0.2", "0.25", "0.3", "0.5")
$steps = @()
if ($Lane -eq 0) {
  foreach ($C in $all) { $steps += ,(C1 "hC" "0.00015625" $C) }
  foreach ($C in @("0.19", "0.2")) { $steps += ,(C1 "hD" "0.000078125" $C) }
  $steps += ,(C2 "hC" "0.00015625" "0.3")
} elseif ($Lane -eq 1) {
  foreach ($C in @("0.25", "0.3", "0.5")) { $steps += ,(C1 "hD" "0.000078125" $C) }
  $steps += ,(C2 "hC" "0.00015625" "0.5")
} elseif ($Lane -eq 2) {
  foreach ($C in $all) { $steps += ,(C2 "hB" "0.0003125" $C) }
  $steps += ,(C2 "hC" "0.00015625" "0.19")
} else {
  foreach ($C in @("0.2", "0.25")) { $steps += ,(C2 "hC" "0.00015625" $C) }
}
if ($env:I514_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
