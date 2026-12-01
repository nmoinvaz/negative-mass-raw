# run_lane.ps1 -Lane L: #515, phantom pulses narrower than the hole (w3 = 0.2, 0.1, 0.05) sent into #513's black hole
# (notes/wormhole_evolution/bh_phantom_endstate.py, main 8a1a7d7 or later). Per width: C = 0, four phantom C chosen for E = -0.3, -0.6,
# -1.2, -2.4 and one normal C for E = +0.6, at two h; rcut 0.01 and 0.005 repeats of E = -1.2, -2.4 at the finer h. Box x+ <= 14,
# x- <= 3, R = 16, 6 levels, data as #513 (dA = 0.05, B = 0.3, third pulse at x+ = 5.5). Lane 0 also runs the planted check and its three
# mutations (each expected to exit 1). One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never
# overwritten); rc lines in queue_lane<L>.log. A step running after 2 h is ended (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i515\notes\wormhole_evolution"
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
  if (-not $p.WaitForExit(7200000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 2 h" | Add-Content "$raw\queue_lane$Lane.log"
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
# per width: the phantom C for E = -0.3, -0.6, -1.2, -2.4 (E ~ C^2 / w3, calibrated on the Mac), the normal C for E = +0.6, the two h
$Widths = @{
  "0.2"  = @{ ph = @("0.101", "0.143", "0.202", "0.286"); nm = "0.143"; hs = @("0.000625", "0.0003125") };
  "0.1"  = @{ ph = @("0.072", "0.101", "0.143", "0.202"); nm = "0.101"; hs = @("0.000625", "0.0003125") };
  "0.05" = @{ ph = @("0.051", "0.072", "0.101", "0.143"); nm = "0.072"; hs = @("0.0003125", "0.00015625") }
}
function Scan($w, $h) {
  $s = @()
  $s += ,(One $w $h "0" "-1" "0.02")
  foreach ($C in $Widths[$w].ph) { $s += ,(One $w $h $C "-1" "0.02") }
  $s += ,(One $w $h $Widths[$w].nm "1" "0.02")
  return $s
}
function Cuts($w) {
  $s = @()
  $h = $Widths[$w].hs[1]
  foreach ($C in $Widths[$w].ph[2..3]) { foreach ($rc in @("0.01", "0.005")) { $s += ,(One $w $h $C "-1" $rc) } }
  return $s
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("planted", @("bh_phantom_endstate.py", "planted"))
  foreach ($w in @("0.2", "0.1")) { foreach ($h in $Widths[$w].hs) { $steps += Scan $w $h }; $steps += Cuts $w }
  foreach ($m in @("hm_coarse", "row_off", "cls_flip")) { $steps += ,@("mut_$m", @("bh_phantom_endstate.py", "planted", "--mutate=$m")) }
} elseif ($Lane -eq 1) {
  $steps += Scan "0.05" "0.0003125"
  $steps += ,(One "0.05" "0.00015625" "0" "-1" "0.02")
  $steps += ,(One "0.05" "0.00015625" "0.051" "-1" "0.02")
  $steps += ,(One "0.05" "0.00015625" "0.072" "-1" "0.02")
} else {
  $steps += ,(One "0.05" "0.00015625" "0.101" "-1" "0.02")
  $steps += ,(One "0.05" "0.00015625" "0.143" "-1" "0.02")
  $steps += ,(One "0.05" "0.00015625" "0.072" "1" "0.02")
  $steps += Cuts "0.05"
}
if ($env:I515_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
$fails = @()
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0 -and -not $s[0].StartsWith("mut_")) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($s[0].StartsWith("mut_")) { $fails += "$($s[0]) rc $rc" }
}
"done$(if ($fails.Count) { '; ' + ($fails -join ', ') })" | Set-Content "$raw\lane${Lane}_done"
