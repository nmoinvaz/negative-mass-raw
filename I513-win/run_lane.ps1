# run_lane.ps1 -Lane L: #513, what a phantom (eps3 = -1) or normal (eps3 = +1) pulse leaves of a black hole formed by family G's collapse
# (notes/wormhole_evolution/bh_phantom_endstate.py, main cc92c3f or later). Each run marches the rectangle x+ in [0, 14], x- in [0, 3] at
# spacing h, classifies every outgoing ray, then zooms 6 levels (16x each) on the boundary between escaping and non-escaping rays.
# Lane 0: the planted check, h = 0.000625 (19 runs), rcut 0.01 repeats (5 runs), the three planted mutations into mut\.
# Lane 1: h = 0.0003125 (19 runs). Lane 2: h = 0.00015625 (6 runs). All runs rcut 0.02 unless named; data dA = 0.05, B = 0.3, third pulse
# at x+ = 5.5, width 0.4. One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never overwritten);
# rc lines in queue_lane<L>.log. A step running after 2 h is ended (its own PIDs and children) and the lane records "stopped". A planted
# mutation step is expected to exit 1 (its check fails); the lane goes on and the rc is recorded.
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i513\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs", "$raw\mut" | Out-Null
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
$common = @("--XP=14", "--YM=3.0", "--R=16", "--levels=6", "--dA=0.05", "--B=0.3", "--xc3=5.5", "--w3=0.4")
$phantom = @("0.1", "0.12", "0.14", "0.15", "0.16", "0.17", "0.18", "0.19", "0.2", "0.22", "0.25", "0.3", "0.35", "0.4", "0.5")
$normal = @("0.15", "0.2", "0.3")
function One($tag, $h, $C, $e, $rc) {
  $name = "${tag}_C${C}_e${e}_rc$rc"
  return ,@($name, (@("bh_phantom_endstate.py", "run", "--h=$h", "--C=$C", "--eps3=$e", "--rcut=$rc") + $common + @("--out=$raw\runs\$name.json")))
}
function Scan($tag, $h) {
  $s = @()
  $s += ,(One $tag $h "0" "-1" "0.02")
  foreach ($C in $phantom) { $s += ,(One $tag $h $C "-1" "0.02") }
  foreach ($C in $normal) { $s += ,(One $tag $h $C "1" "0.02") }
  return $s
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("planted", @("bh_phantom_endstate.py", "planted"))
  $steps += Scan "hA" "0.000625"
  foreach ($C in @("0", "0.15", "0.2", "0.3", "0.5")) { $steps += ,(One "hA" "0.000625" $C "-1" "0.01") }
  foreach ($m in @("hm_coarse", "row_off", "cls_flip")) { $steps += ,@("mut_$m", @("bh_phantom_endstate.py", "planted", "--mutate=$m")) }
} elseif ($Lane -eq 1) {
  $steps += Scan "hB" "0.0003125"
} else {
  foreach ($c in @(@("0", "-1"), @("0.15", "-1"), @("0.2", "-1"), @("0.3", "-1"), @("0.5", "-1"), @("0.2", "1"))) {
    $steps += ,(One "hC" "0.00015625" $c[0] $c[1] "0.02")
  }
}
if ($env:I513_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
$fails = @()
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0 -and -not $s[0].StartsWith("mut_")) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($s[0].StartsWith("mut_")) { $fails += "$($s[0]) rc $rc" }
}
"done$(if ($fails.Count) { '; ' + ($fails -join ', ') })" | Set-Content "$raw\lane${Lane}_done"
