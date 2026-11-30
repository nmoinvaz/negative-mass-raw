# run_lane.ps1 -Lane L: #369 and #370, #6's real-gamma polar scans of the compact phantom star at alpha_0 = 1.30 (compact_polar.py, main bf3ec1a).
# #369: l = 2 and 3 on the 397-point grid g397.csv (#6's 100-point grid with the step quartered; it holds the 100- and 199-point grids exactly).
# #370: l = 4, 5, 6 on #6's 100-point grid, with conv and kappa. Outputs go to this folder (env RAW); the stars are read from I6-mac's snapshots
# (env CP_SNAP). Two worker processes per lane (env NPROC = 2), below-normal priority. Each step's log is logs\<step>.log (numbered, never
# overwritten); rc lines in queue_lane<L>.log. A scan is resumable from its data\scan_<tag>.partial.csv. Stop: a step still running after 8 h is
# ended (its own PIDs and their children only) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $raw
$wt = "C:\Users\nathan\Source\negative-mass-i370\phase2\nonradial"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:RAW = $raw; $env:CP_SNAP = "$root\I6-mac\stars\snap"; $env:NPROC = "2"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\data" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(28800000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 8 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
function L4($l) {
  $s = @()
  $s += ,@("scan_l$l", @("compact_polar.py", "scan", "a1.30", "$l"))
  $s += ,@("conv_l$l", @("compact_polar.py", "conv", "a1.30", "$l"))
  $s += ,@("kappa_l$l", @("compact_polar.py", "kappa", "a1.30", "$l"))
  return $s
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("scan_l2_g397", @("compact_polar.py", "scan", "a1.30", "2", "--grid=$raw\g397.csv", "--tag=g397"))
  $steps += L4 6
} else {
  $steps += ,@("scan_l3_g397", @("compact_polar.py", "scan", "a1.30", "3", "--grid=$raw\g397.csv", "--tag=g397"))
  $steps += L4 4
  $steps += L4 5
  $steps += ,@("mut_jump_l4", @("compact_polar.py", "scan", "a1.30", "4", "--mutate=jump"))
  $steps += ,@("mut_gmax_l4", @("compact_polar.py", "scan", "a1.30", "4", "--mutate=gmax"))
}
if ($env:I370_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0 -and -not $s[0].StartsWith("mut_")) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
