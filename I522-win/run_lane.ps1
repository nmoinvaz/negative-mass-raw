# run_lane.ps1 -Lane L: #522, the planted Vaidya horizon through code 1's march and zoom (notes/wormhole_evolution/bh_vaidya_planted.py,
# main fe62c6b or later): cases mid (2 M1 = 0.3) and small (2 M1 = 0.06) at h = 0.000625 to 0.0000390625, and two diagnostics of the small
# case. One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in
# queue_lane<L>.log. A step running after 14 h is ended (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i522\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs", "$raw\diag" | Out-Null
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
function Run($case, $h, $dir = "runs", $extra = @(), $tag = "") {
  $name = "v_${case}_h$h$tag"
  return ,@("${dir}_$name", (@("bh_vaidya_planted.py", "run", "--case=$case", "--h=$h") + $extra + @("--out=$raw\$dir\$name.json")))
}
$steps = @()
if ($Lane -eq 0) {
  foreach ($h in "0.000625", "0.0003125", "0.00015625", "0.000078125") { $steps += ,(Run "small" $h) }
} elseif ($Lane -eq 1) {
  $steps += ,(Run "small" "0.0000390625")
} elseif ($Lane -eq 2) {
  foreach ($h in "0.000625", "0.0003125", "0.00015625", "0.000078125", "0.0000390625") { $steps += ,(Run "mid" $h) }
} else {
  $steps += ,(Run "small" "0.0003125" "diag" @("--XP=14") "_XP14"); $steps += ,(Run "small" "0.0003125" "diag" @("--rcut=0.005") "_rcut0.005")
}
if ($env:I522_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
