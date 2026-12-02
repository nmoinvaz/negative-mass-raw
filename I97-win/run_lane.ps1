# run_lane.ps1 -Lane L: #97, the certified box-free s_min scan of the Alcubierre Witten operator per J_z sector to 40 v_c
# (notes/warp/zero_modes_sectors.py, main 36cbf61 or later): sigma R = 2 and 4, m = 1/2, 3/2, 5/2, both signs of v. Lane 0 also runs the planted
# check and the two mutation scans (mut_half, mut_lip; each later read by the report, which must fail its named check on them). One process
# per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. A step
# running after 14 h is ended (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i97\notes\warp"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\runs", "$raw\mut_half", "$raw\mut_lip" | Out-Null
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
function Scan($s, $m, $e, $dir = "runs", $extra = @()) {
  $name = "scan_s${s}_m${m}_e$e"
  return ,@($(if ($dir -eq "runs") { $name } else { "${dir}_$name" }), (@("zero_modes_sectors.py", "scan", "--sigma=$s", "--m=$m", "--sign=$e") + $extra + @("--out=$raw\$dir\$name.json")))
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,@("planted", @("zero_modes_sectors.py", "planted"))
  $steps += ,(Scan "2" "0.5" "-1" "mut_half" @("--to=10", "--mutate=half"))
  $steps += ,(Scan "2" "0.5" "-1" "mut_lip" @("--to=4", "--mutate=lip"))
  $steps += ,(Scan "4" "0.5" "-1"); $steps += ,(Scan "2" "1.5" "-1"); $steps += ,(Scan "2" "2.5" "-1")
} elseif ($Lane -eq 1) {
  $steps += ,(Scan "4" "0.5" "1"); $steps += ,(Scan "2" "1.5" "1"); $steps += ,(Scan "2" "2.5" "1")
} elseif ($Lane -eq 2) {
  $steps += ,(Scan "4" "1.5" "-1"); $steps += ,(Scan "4" "1.5" "1"); $steps += ,(Scan "2" "0.5" "1")
} else {
  $steps += ,(Scan "4" "2.5" "-1"); $steps += ,(Scan "4" "2.5" "1"); $steps += ,(Scan "2" "0.5" "-1")
}
if ($env:I97_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
