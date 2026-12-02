# run_lane.ps1 -Lane L: #526, the certified box-free s_min scans of the Alcubierre Witten operator in sectors m = 7/2 and 9/2 to 40 v_c,
# and m = 1/2, -v to 100 v_c at the default discretization and at two finer ones (notes/warp/zero_modes_sectors.py, main f6d2319 or
# later). One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in
# queue_lane<L>.log. A step running after 14 h is ended (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i526\notes\warp"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs7", "$raw\runs100", "$raw\res_rout", "$raw\res_nth" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit(50400000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at 14 h" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
function Scan($s, $m, $e, $dir, $extra = @()) {
  $name = "scan_s${s}_m${m}_e$e"
  return ,@("${dir}_$name", (@("zero_modes_sectors.py", "scan", "--sigma=$s", "--m=$m", "--sign=$e") + $extra + @("--out=$raw\$dir\$name.json")))
}
$long = @("--to=100", "--at=40,70")
$steps = @()
if ($Lane -eq 0) {
  $steps += ,(Scan "2" "3.5" "-1" "runs7"); $steps += ,(Scan "2" "3.5" "1" "runs7")
  $steps += ,(Scan "2" "4.5" "-1" "runs7"); $steps += ,(Scan "2" "4.5" "1" "runs7")
  $steps += ,(Scan "2" "0.5" "-1" "runs100" $long)
} elseif ($Lane -eq 1) {
  $steps += ,(Scan "4" "3.5" "-1" "runs7"); $steps += ,(Scan "4" "3.5" "1" "runs7")
  $steps += ,(Scan "4" "4.5" "-1" "runs7"); $steps += ,(Scan "4" "4.5" "1" "runs7")
  $steps += ,(Scan "2" "0.5" "-1" "res_rout" ($long + @("--rout=1600")))
} elseif ($Lane -eq 2) {
  $steps += ,(Scan "4" "0.5" "-1" "runs100" $long)
} else {
  $steps += ,(Scan "2" "0.5" "-1" "res_nth" ($long + @("--nth=32")))
}
if ($env:I526_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
