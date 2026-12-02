# run_lane.ps1 -Lane L: #523, phantom pulses of width w3 = 0.00625 and 0.0125 at E = -1.2 sent into #513's black hole
# (notes/wormhole_evolution/bh_phantom_endstate.py, main c5883ee or later), all at h = 0.0000390625: C = 0 and the phantom pulse at
# rcut 0.02, and the phantom pulse at two cuts below the expected floor. Box x+ <= 14, x- <= 3, R = 16, 6 levels, data as #513
# (dA = 0.05, B = 0.3, third pulse at x+ = 5.5). Lane 0 also runs the planted check. One process per lane, below-normal priority, one
# thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. A step running after 5 h is ended (its own
# PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i523\notes\wormhole_evolution"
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
  if (-not $p.WaitForExit(18000000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 5 h" | Add-Content "$raw\queue_lane$Lane.log"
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
# C for E = -1.2 (E ~ C^2 / w3, calibrated on the Mac at h = 0.0000390625: -9.3661 at C = 0.1, w3 = 0.00625; -4.6831 at w3 = 0.0125)
$he = "0.0000390625"
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("planted", @("bh_phantom_endstate.py", "planted"))
  $steps += ,(One "0.00625" $he "0" "-1" "0.02"); $steps += ,(One "0.00625" $he "0.0358" "-1" "0.02")
} elseif ($Lane -eq 1) {
  $steps += ,(One "0.00625" $he "0.0358" "-1" "0.000625"); $steps += ,(One "0.00625" $he "0.0358" "-1" "0.0003125")
} elseif ($Lane -eq 2) {
  $steps += ,(One "0.0125" $he "0" "-1" "0.02"); $steps += ,(One "0.0125" $he "0.0506" "-1" "0.02")
} else {
  $steps += ,(One "0.0125" $he "0.0506" "-1" "0.00125"); $steps += ,(One "0.0125" $he "0.0506" "-1" "0.000625")
}
if ($env:I523_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
$fails = @()
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0 -and -not $s[0].StartsWith("mut_")) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($s[0].StartsWith("mut_")) { $fails += "$($s[0]) rc $rc" }
}
"done$(if ($fails.Count) { '; ' + ($fails -join ', ') })" | Set-Content "$raw\lane${Lane}_done"
