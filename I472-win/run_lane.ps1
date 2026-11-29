# run_lane.ps1 -Lane L: #472, the tanh shift check's worst level error at sigmaR = 8 with p and the panel count separated
# (notes/warp/tanh_spectrum.py, #141's options). One process per lane at below-normal priority, one BLAS thread.
# Lane 0: p = 60 with 160 panels. Lane 1: p = 200 with 120 panels. Each step's log is logs\<step>.log (numbered, never
# overwritten); rc lines in queue_lane<L>.log. Stop: a step still running after 4 h is ended (its own PID only) and the lane
# records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i472"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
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
if ($Lane -eq 0) {
  $steps = ,@("shift_p60_n160", @("notes\warp\tanh_spectrum.py", "--part=shift", "--sigmas=8", "--p=8:60", "--npan=160"))
} else {
  $steps = ,@("shift_p200_n120", @("notes\warp\tanh_spectrum.py", "--part=shift", "--sigmas=8", "--p=8:200", "--npan=120"))
}
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
