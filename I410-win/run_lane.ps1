# run_lane.ps1 -Lane L: #410's cells of one lane, one process at a time at below-normal priority. A cell (B, h) is: the stall scan
# for p*_h (settled_mass_b.py stallscan), then settled_mass_prompt_edge.py edge, gain at p*_h, gain at the edge, second at the edge
# (#395's commands, unchanged). Each step's log is logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log;
# a failed step stops the lane; a stall scan whose json exists is skipped. Writes lane<L>_done ("done" or "failed").
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$wt = "C:\Users\nathan\Source\negative-mass-i410\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:NUMBA_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"
New-Item -ItemType Directory -Force "$raw\logs" | Out-Null
function Step($name, $argv) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  $p.WaitForExit()
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
$lanes = @{ 0 = @(@("0.156", "0.005"), @("0.157", "0.005")); 1 = @(@("0.158", "0.005"), @("0.159", "0.005")); 2 = @(@("0.161", "0.01"), @("0.162", "0.01")) }
foreach ($c in $lanes[$Lane]) {
  $B = $c[0]; $h = $c[1]; $tag = "B${B}_h$h"
  $steps = @(
    @("stallscan_$tag", @("$wt\settled_mass_b.py", "stallscan", "--h=$h", "--B=$B", "--out=$raw\stallscan\$tag")),
    @("edge_$tag", @("$wt\settled_mass_prompt_edge.py", "edge", "--raw=$raw", "--B=$B", "--h=$h")),
    @("gain_ps_$tag", @("$wt\settled_mass_prompt_edge.py", "gain", "--center=ps", "--raw=$raw", "--B=$B", "--h=$h")),
    @("gain_edge_$tag", @("$wt\settled_mass_prompt_edge.py", "gain", "--center=edge", "--raw=$raw", "--B=$B", "--h=$h")),
    @("second_edge_$tag", @("$wt\settled_mass_prompt_edge.py", "second", "--center=edge", "--raw=$raw", "--B=$B", "--h=$h"))
  )
  foreach ($s in $steps) {
    if ($s[0] -like "stallscan_*" -and (Test-Path "$raw\stallscan\$tag\stallscan_h$h.json")) {    # a finished scan is kept, not rerun
      "$(Get-Date -Format s) $($s[0]) skipped (stallscan\$tag\stallscan_h$h.json exists)" | Add-Content "$raw\queue_lane$Lane.log"; continue
    }
    $rc = Step $s[0] $s[1]
    if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  }
}
"done" | Set-Content "$raw\lane${Lane}_done"
