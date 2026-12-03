# run_lane.ps1 -Lane L: #536, the θ ladder of the Witten operator's s_min at fixed speeds (notes/warp/zero_modes_sectors.py points,
# main f886859 or later): sigma R = 2 at 24, 32, 48, 64 θ intervals and sigma R = 4 at 24, 32, 48, m = 1/2, -v, at v/v_c = 20, 40, 70, 100,
# plus m = 3/2 at 48 and one mutated point. One process per lane, below-normal priority, one thread. Logs logs\<step>.log (numbered, never
# overwritten); rc lines in queue_lane<L>.log. A step running after 14 h is ended (its own PIDs and children) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i536\notes\warp"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\points" | Out-Null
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
function Pts($s, $m, $nth, $at = "20,40,70,100", $extra = @()) {
  $tag = if ($extra.Count) { "_" + ($extra[0] -replace "--mutate=", "") } else { "" }
  $name = "p_s${s}_m${m}_e-1_nth$nth$tag"
  return ,@($name, (@("zero_modes_sectors.py", "points", "--sigma=$s", "--m=$m", "--sign=-1", "--nth=$nth", "--at=$at") + $extra + @("--out=$raw\points\$name.json")))
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,(Pts "2" "0.5" "64"); $steps += ,(Pts "4" "0.5" "48")
} elseif ($Lane -eq 1) {
  $steps += ,(Pts "2" "0.5" "24"); $steps += ,(Pts "2" "0.5" "32"); $steps += ,(Pts "2" "0.5" "48")
  $steps += ,(Pts "2" "0.5" "24" "40" @("--mutate=offset"))
} else {
  $steps += ,(Pts "4" "0.5" "24"); $steps += ,(Pts "4" "0.5" "32"); $steps += ,(Pts "2" "1.5" "48" "40,100")
}
if ($env:I536_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped at $($s[0])" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
