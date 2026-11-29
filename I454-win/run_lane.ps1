# run_lane.ps1 -Lane L: #454, #231's collapse control at D = 4 and 6: the static run's t_dep per halving of h against ln 4 / W_exact
# (notes\wormhole_evolution\ct_convergence.py job --D --X, main 9b847eb). One process per lane at below-normal priority, one thread.
# Lane 0: D = 4 (X = 20). Lane 1: D = 6 (X = 12). Lane 2 (only if lane 0 stopped at its cap): D = 4 static m = 6 alone, 8 h cap, then normal and ghost. Each lane: static m = 0..6, then normal and ghost m = 0..4. Each step's log is logs\<step>.log (numbered, never
# overwritten); rc lines in queue_lane<L>.log. Stop: a step still running after 4 h is ended (its own PID only) and the lane
# records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i454"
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
  $cap = @(14400000, 14400000, 28800000)[$Lane]                         # lane 2: 8 h
  if (-not $p.WaitForExit($cap)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 4 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
$Dv = @("4", "6", "4")[$Lane]; $Xv = @("20", "12", "20")[$Lane]
$ct = "notes\wormhole_evolution\ct_convergence.py"
$o = "$raw\runs\D$Dv"
$smsv = @("0,1,2,3,4,5,6", "0,1,2,3,4,5,6", "6")[$Lane]                    # lane 2: the D = 4 static m = 6 alone, if lane 0's cap stopped it
$steps = @(
  @("static_D${Dv}_m$($smsv -replace ',','')", @($ct, "job", "--kind=static", "--ms=$smsv", "--D=$Dv", "--X=$Xv", "--out=$o")),
  @("normal_D$Dv", @($ct, "job", "--kind=normal", "--ms=0,1,2,3,4", "--D=$Dv", "--X=$Xv", "--out=$o")),
  @("ghost_D$Dv", @($ct, "job", "--kind=ghost", "--ms=0,1,2,3,4", "--D=$Dv", "--X=$Xv", "--out=$o"))
)
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
