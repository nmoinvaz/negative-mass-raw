# run_lane.ps1 -Lane L: #366, complex-s winding counts (#5's winding2.py, main 06a3f50 or later, --star=a1.30) in #5's boxes on #6's T10
# compact star (alpha_0 = 1.30, w = 0.43283), each with a planted zero (the count with and without the factor must differ by the planted
# number). Boxes at the thresholds 1 - w and 1 + w are moved to this star's w. Mutations on the stored rep_l2 box (cache reused) must fail.
# Stars from I6-mac's snapshots (env CP_SNAP); caches in this folder's cache\. One process per lane, below-normal priority, one thread.
# Logs logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. A step exiting 1 stops the lane, except mut_ steps,
# which must exit 1. Stop: a step running after 8 h is ended (its own PIDs and their children only); the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $raw
$wt = "C:\Users\nathan\Source\negative-mass-i366\phase2\nonradial"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:CP_SNAP = "$root\I6-mac\stars\snap"
$env:PYTHONIOENCODING = "utf-8"            # winding2 prints non-ASCII (in, <=); redirected stdout is cp1252 otherwise
New-Item -ItemType Directory -Force "$raw\logs", "$raw\cache" | Out-Null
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
function W($name, $l, $x0, $x1, $y1, $plant, $extra) {
  $a = @("winding2.py", "$l", "$x0", "$x1", "$y1", "--star=a1.30", "--plant=$plant", "--cachedir=$raw\cache")
  if ($extra) { $a += $extra }
  return ,@($name, $a)
}
$steps = @()
if ($Lane -eq 0) {
  $steps += ,(W "rep_l2" 2 0.1 2.0 2.5 "0.3,1.76" @())
  $steps += ,(W "rep_l2_guardall" 2 0.1 2.0 2.5 "0.3,1.76" @("--guard=all"))
  $steps += ,(W "s1_l2" 2 0.03 0.1 2.5 "0.04,0.25" @())
  $steps += ,(W "s2_l2" 2 0.01 0.03 2.5 "0.015,0.25" @())
  foreach ($m in @("reverse", "wrongdouble", "misplant", "onesided")) { $steps += ,(W "mut_$m" 2 0.1 2.0 2.5 "0.3,1.76" @("--mutate=$m")) }
} elseif ($Lane -eq 1) {
  $steps += ,(W "rep_l3" 3 0.1 2.0 2.5 "0.3,1.76" @())
  $steps += ,(W "rep_l3_guardall" 3 0.1 2.0 2.5 "0.3,1.76" @("--guard=all"))
  $steps += ,(W "s1_l3" 3 0.03 0.1 2.5 "0.04,0.25" @())
  $steps += ,(W "n1_l3" 3 0.0001 0.1 0.23 "0.0005,0.12" @())
  $steps += ,(W "h1_l3" 3 0.1 2.0 6.0 "0.3,2.7" @("--y0=2.5"))
  $steps += ,(W "s3_l3" 3 0.03 0.1 6.0 "0.05,3" @("--y0=2.5"))
} elseif ($Lane -eq 5) {
  $steps += ,(W "s1_l2" 2 0.03 0.1 2.5 "0.04,0.25" @())
  $steps += ,(W "s2_l2" 2 0.01 0.03 2.5 "0.015,0.25" @())
  $steps += ,(W "t1_r40" 2 0.02 0.1 0.65 "0.03,0.57" @("--y0=0.49"))
  $steps += ,(W "t1_r80" 2 0.02 0.1 0.65 "0.03,0.57" @("--y0=0.49", "--rsmult=80", "--zfac=2"))
  $steps += ,(W "t2_r40" 2 0.02 0.1 1.51 "0.03,1.43" @("--y0=1.35"))
  $steps += ,(W "t2_r80" 2 0.02 0.1 1.51 "0.03,1.43" @("--y0=1.35", "--rsmult=80", "--zfac=2"))
  foreach ($m in @("reverse", "wrongdouble", "misplant", "onesided")) { $steps += ,(W "mut_$m" 2 0.0002 0.1 0.23 "0.0005,0.12" @("--mutate=$m")) }
} elseif ($Lane -eq 6) {
  $steps += ,(W "s1_l3" 3 0.03 0.1 2.5 "0.04,0.25" @())
  $steps += ,(W "n1_l3" 3 0.0001 0.1 0.23 "0.0005,0.12" @())
  $steps += ,(W "s3_l3" 3 0.03 0.1 6.0 "0.05,3" @("--y0=2.5"))
  $steps += ,(W "s3_l2" 2 0.03 0.1 6.0 "0.05,3" @("--y0=2.5"))
} elseif ($Lane -eq 4) {
  $steps += ,(W "n1b_l2" 2 0.0002 0.1 0.23 "0.0005,0.12" @())
  $steps += ,(W "n3b_l2" 2 -0.001 0.0002 0.23 "-0.0005,0.12" @("--y0=0.01"))
  $steps += ,(W "zoom_l2" 2 0.00005 0.00015 0.02 "0.00012,0.0195" @("--y0=0.018"))
  $steps += ,(W "h1_l2" 2 0.1 2.0 6.0 "0.3,2.7" @("--y0=2.5"))
  $steps += ,(W "h2_l2" 2 0.1 2.0 10.0 "0.3,6.2" @("--y0=6.0"))
  $steps += ,(W "s3_l2" 2 0.03 0.1 6.0 "0.05,3" @("--y0=2.5"))
  $steps += ,(W "t1_r40" 2 0.02 0.1 0.65 "0.03,0.57" @("--y0=0.49"))
  $steps += ,(W "t1_r80" 2 0.02 0.1 0.65 "0.03,0.57" @("--y0=0.49", "--rsmult=80", "--zfac=2"))
  $steps += ,(W "t2_r40" 2 0.02 0.1 1.51 "0.03,1.43" @("--y0=1.35"))
  $steps += ,(W "t2_r80" 2 0.02 0.1 1.51 "0.03,1.43" @("--y0=1.35", "--rsmult=80", "--zfac=2"))
} else {
  $steps += ,(W "n1_l2" 2 0.0001 0.1 0.23 "0.0005,0.12" @())
  $steps += ,(W "n3_l2" 2 -0.001 0.0001 0.23 "-0.0005,0.12" @("--y0=0.01"))
  $steps += ,(W "h1_l2" 2 0.1 2.0 6.0 "0.3,2.7" @("--y0=2.5"))
  $steps += ,(W "h2_l2" 2 0.1 2.0 10.0 "0.3,6.2" @("--y0=6.0"))
  $steps += ,(W "s3_l2" 2 0.03 0.1 6.0 "0.05,3" @("--y0=2.5"))
  $steps += ,(W "t1_r40" 2 0.02 0.1 0.65 "0.03,0.57" @("--y0=0.49"))
  $steps += ,(W "t1_r80" 2 0.02 0.1 0.65 "0.03,0.57" @("--y0=0.49", "--rsmult=80", "--zfac=2"))
  $steps += ,(W "t2_r40" 2 0.02 0.1 1.51 "0.03,1.43" @("--y0=1.35"))
  $steps += ,(W "t2_r80" 2 0.02 0.1 1.51 "0.03,1.43" @("--y0=1.35", "--rsmult=80", "--zfac=2"))
}
if ($env:I366_LIST -eq "1") { foreach ($s in $steps) { "$($s[0]): $($s[1] -join ' ')" }; exit 0 }
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0 -and -not $s[0].StartsWith("mut_")) { "failed at $($s[0]) rc $rc" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
