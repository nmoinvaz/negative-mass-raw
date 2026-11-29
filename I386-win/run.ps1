# run.ps1: #386: the 12 member runs and the planted case (runs), then analyze; one process at a
# time at below-normal priority, then run_done. Each step's log is logs\<step>.log (numbered, never overwritten); rc in queue.log; a failed step stops the queue.
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i386\notes\wormhole_evolution"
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
if ((Step "runs" @("$wt\settled_mass_prompt_wide.py", "runs", "--raw=$raw")) -ne 0) { "failed" | Set-Content "$raw\run_done"; exit 1 }
$rcA = Step "analyze" @("$wt\settled_mass_prompt_wide.py", "analyze", "--raw=$raw")
"analyze rc=$rcA (1 means a declared check failed; the queue still ends done)" | Add-Content "$raw\queue.log"
"done" | Set-Content "$raw\run_done"
