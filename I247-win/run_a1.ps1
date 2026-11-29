# run.ps1: #247 part 1 amendment A1: the planted Schwarzschild at K = 34, #41's job with K = 34 and dxp = 18 at four h, then analyze_a1; one process at a
# time at below-normal priority, then run_done. Each step's log is logs\<step>.log (numbered, never overwritten); rc in queue.log; a failed step stops the queue.
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i247\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:NUMBA_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue.log"
  $p.WaitForExit()
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue.log"
  return $p.ExitCode
}
if ((Step "a1_planted" @("$wt\settled_mass_s_long.py", "planted", "--K=34", "--out=$raw\planted_K34.json")) -ne 0) { "failed" | Set-Content "$raw\run_a1_done"; exit 1 }
if ((Step "a1_job_h0.02" @("$wt\settled_mass_s_long.py", "job", "--K=34", "--h=0.02", "--delta=1e-8", "--out=$raw\runs_K34\h0.02", "--pstar=C:\Users\nathan\Source\negative-mass-raw\I41-rpi5\runs")) -ne 0) { "failed" | Set-Content "$raw\run_a1_done"; exit 1 }
if ((Step "a1_job_h0.01" @("$wt\settled_mass_s_long.py", "job", "--K=34", "--h=0.01", "--delta=1e-8", "--out=$raw\runs_K34\h0.01", "--pstar=C:\Users\nathan\Source\negative-mass-raw\I41-rpi5\runs")) -ne 0) { "failed" | Set-Content "$raw\run_a1_done"; exit 1 }
if ((Step "a1_job_h0.005" @("$wt\settled_mass_s_long.py", "job", "--K=34", "--h=0.005", "--delta=1e-8", "--out=$raw\runs_K34\h0.005", "--pstar=C:\Users\nathan\Source\negative-mass-raw\I41-rpi5\runs")) -ne 0) { "failed" | Set-Content "$raw\run_a1_done"; exit 1 }
if ((Step "a1_job_h0.0025" @("$wt\settled_mass_s_long.py", "job", "--K=34", "--h=0.0025", "--delta=1e-8", "--out=$raw\runs_K34\h0.0025", "--pstar=C:\Users\nathan\Source\negative-mass-raw\I41-rpi5\runs")) -ne 0) { "failed" | Set-Content "$raw\run_a1_done"; exit 1 }
$rcA = Step "a1_analyze" @("$wt\settled_mass_s_long.py", "analyze_a1", "--raw=$raw", "--raw41=C:\Users\nathan\Source\negative-mass-raw\I41-rpi5")
"analyze rc=$rcA (1 means a declared check failed; the queue still ends done)" | Add-Content "$raw\queue.log"
"done" | Set-Content "$raw\run_a1_done"
