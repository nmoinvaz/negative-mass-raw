# run.ps1: #287: the map of r_+ = 0 crossings at B = 0.165, 0.175, 0.2 and h = 0.02, 0.01, 0.005, one process at a time at below-normal priority, then writes run_done. Each step's log is
# logs\<step>.log (numbered, never overwritten); its exit code goes to queue.log, and a step that fails stops the queue.
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i300\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:NUMBA_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle                                            # caches the handle, so ExitCode is set after the wait
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue.log"
  $p.WaitForExit()
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue.log"
  return $p.ExitCode
}
if ((Step "mapall" @("$wt\settled_mass_prompt.py", "mapall", "--raw=$raw", "--raw266=C:\Users\nathan\Source\negative-mass-raw\I266-mac")) -ne 0) { "failed" | Set-Content "$raw\run_done"; exit 1 }
"done" | Set-Content "$raw\run_done"
