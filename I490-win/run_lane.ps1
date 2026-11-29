# run_lane.ps1 -Lane L: #490: the m = 6 static runs of #454 under two more roundoff realizations (relative 2^-52 noise, seeds 1 and 2)
# (notes\wormhole_evolution\ct_convergence.py job --D --X, main da4daf2). One process per lane at below-normal priority, one thread.
# Lane 0: D = 4 (X = 20), m = 6 at seeds 1 and 2. Lane 1: D = 6 (X = 12), m = 6 and m = 5 at seeds 1 and 2. Each step's log is logs\<step>.log (numbered, never
# overwritten); rc lines in queue_lane<L>.log. Stop: a step still running after 4 h is ended (its own PID only) and the lane
# records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i490"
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
  $cap = 21600000                                                    # 6 h a step
  if (-not $p.WaitForExit($cap)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 4 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
$Dv = @("4", "6")[$Lane]; $Xv = @("20", "12")[$Lane]
$ct = "notes\wormhole_evolution\ct_convergence.py"
$steps = @()
foreach ($sd in @(1, 2)) {
  $steps += ,@("static_D${Dv}_m6_seed$sd", @($ct, "job", "--kind=static", "--ms=6", "--D=$Dv", "--X=$Xv", "--noise=1", "--seed=$sd", "--out=$raw\runs\D$Dv\seed$sd"))
}
if ($Lane -eq 1) { foreach ($sd in @(1, 2)) { $steps += ,@("static_D6_m5_seed$sd", @($ct, "job", "--kind=static", "--ms=5", "--D=6", "--X=12", "--noise=1", "--seed=$sd", "--out=$raw\runs\D6\seed$sd")) } }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
