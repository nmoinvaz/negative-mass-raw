# run_lane.ps1 -Lane L: #524, phantom pulses of width w3 = 0.0125 at E = -0.6, -2.4, -4.8, -9.6 sent into #513's black hole
# (notes/wormhole_evolution/bh_phantom_endstate.py, main 7cf8805 or later), at h = 0.000078125: C = 0 and each pulse at rcut 0.02, 0.00125
# and 0.000625. Box x+ <= 14, x- <= 3, R = 16, 6 levels, data as #513 (dA = 0.05, B = 0.3, third pulse at x+ = 5.5). Lane 0 also runs the
# planted check. One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in
# queue_lane<L>.log. A step running after 3 h is ended (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i524\notes\wormhole_evolution"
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
  if (-not $p.WaitForExit(10800000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 3 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
function One($w, $h, $C, $e, $rc) {
  $name = "w${w}_h${h}_C${C}_e${e}_rc$rc"
  return ,@($name, @("bh_phantom_endstate.py", "run", "--w3=$w", "--h=$h", "--C=$C", "--eps3=$e", "--rcut=$rc", "--XP=14", "--YM=3.0", "--R=16",
    "--levels=6", "--dA=0.05", "--B=0.3", "--xc3=5.5", "--out=$raw\runs\$name.json"))
}
# C for E = -0.6, -2.4, -4.8, -9.6 at w3 = 0.0125 (E ~ C^2 / w3: -4.6831 at C = 0.1, calibrated on the Mac)
$hd = "0.000078125"
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("planted", @("bh_phantom_endstate.py", "planted"))
  $steps += ,(One "0.0125" $hd "0" "-1" "0.02")
  foreach ($rc in @("0.02", "0.00125")) { $steps += ,(One "0.0125" $hd "0.0358" "-1" $rc) }
} elseif ($Lane -eq 1) {
  $steps += ,(One "0.0125" $hd "0.0358" "-1" "0.000625")
  foreach ($rc in @("0.02", "0.00125")) { $steps += ,(One "0.0125" $hd "0.0716" "-1" $rc) }
} elseif ($Lane -eq 2) {
  $steps += ,(One "0.0125" $hd "0.0716" "-1" "0.000625")
  foreach ($rc in @("0.02", "0.00125")) { $steps += ,(One "0.0125" $hd "0.1012" "-1" $rc) }
} else {
  $steps += ,(One "0.0125" $hd "0.1012" "-1" "0.000625")
  foreach ($rc in @("0.02", "0.00125", "0.000625")) { $steps += ,(One "0.0125" $hd "0.1432" "-1" $rc) }
}
if ($env:I524_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
$fails = @()
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0 -and -not $s[0].StartsWith("mut_")) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($s[0].StartsWith("mut_")) { $fails += "$($s[0]) rc $rc" }
}
"done$(if ($fails.Count) { '; ' + ($fails -join ', ') })" | Set-Content "$raw\lane${Lane}_done"
