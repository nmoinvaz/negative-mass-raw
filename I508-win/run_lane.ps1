# run_lane.ps1 -Lane L: #508, a phantom (eps3 = -1) or normal (eps3 = +1) scalar pulse sent into a black hole formed by family G's collapse
# (notes/wormhole_evolution/bh_phantom_pulse.py, main 50ba224 or later). Lane 0: h = 0.02, 0.01, 0.005 (#40's hk 0, 1, 2). Lane 1: h = 0.0025.
# Each run: dA = 0.05 (A = 0.95 p*_h), B = 0.3, fcut 1e4, third pulse at x+ = 5.5, width 0.4, X = 16; C = 0 once per h, then each C with
# both signs. Then the mutation run no_third (lane 0, h = 0.005) into mut\. One process per lane, below-normal priority, one thread.
# Logs logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. A step running after 2 h is ended (its own PIDs and
# children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i508\notes\wormhole_evolution"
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
$common = @("--dA=0.05", "--B=0.3", "--fcut=1e4", "--xc3=5.5", "--w3=0.4", "--X=16")
function Runs($hk, $hopt, $tag) {
  $s = @()
  $s += ,@("${tag}_C0", (@("bh_phantom_pulse.py", "run", "--hk=$hk") + $hopt + $common + @("--C=0", "--eps3=-1", "--out=$raw\runs\${tag}_C0.json")))
  foreach ($C in @("0.01", "0.02", "0.03", "0.05", "0.1", "0.15", "0.2", "0.3", "0.5")) {
    foreach ($e in @("-1", "1")) {
      $s += ,@("${tag}_C${C}_e$e", (@("bh_phantom_pulse.py", "run", "--hk=$hk") + $hopt + $common + @("--C=$C", "--eps3=$e", "--out=$raw\runs\${tag}_C${C}_e$e.json")))
    }
  }
  return $s
}
$steps = @()
if ($Lane -eq 0) {
  $steps += Runs "0" @() "hk0"
  $steps += Runs "1" @() "hk1"
  $steps += Runs "2" @() "hk2"
  $steps += ,@("mut_no_third", (@("bh_phantom_pulse.py", "run", "--hk=2") + $common + @("--C=0.03", "--eps3=-1", "--mutate=no_third", "--out=$raw\mut\hk2_no_third.json")))
} else {
  $steps += Runs "3" @("--h=0.0025") "hk3"
}
if ($env:I508_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
