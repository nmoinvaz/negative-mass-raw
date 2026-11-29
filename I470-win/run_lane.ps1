# run_lane.ps1 -Lane L: #470, G's ET edge bisected to 1e-14 and the mass of the last trapped stretch read to d = 1e-13
# (settled_mass_prompt_x60.py fine30 and settled_mass_prompt_edge.py edge --tol, then settled_mass_prompt_gap.py read and
# read --fill with PROMPT_GAP_EXTRA=I470-win). One process per lane at below-normal priority, one thread.
# Lane 0: the pilot (one read at the hardest point), then B = 0.175 at h = 0.005. Lane 1: B = 0.2 at h = 0.005. Lane 2: B = 0.155
# at h = 0.01 (#395's stored points copied here first, so the bisection resumes from them). Lanes 1 and 2 start when the pilot ends
# with rc 0. Each step's log is logs\<step>.log (numbered, never overwritten); rc lines in queue_lane<L>.log. Stop: a step still
# running after 6 h (the pilot: 1 h) is ended (its own PIDs only) and the lane records "stopped".
param([int]$Lane = 0)
$raw = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $raw
$wt = "C:\Users\nathan\Source\negative-mass-i470\notes\wormhole_evolution"
$py = "C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe"
$env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"; $env:NUMBA_NUM_THREADS = "1"
$env:PROMPT_GAP_EXTRA = "I470-win"
New-Item -ItemType Directory -Force "$raw\logs", "$raw\points", "$raw\pilot" | Out-Null
function Step($name, $argv, $capms) {
  $log = "$raw\logs\$name.log"; $n = 1
  while (Test-Path $log) { $n++; $log = "$raw\logs\$name.$n.log" }
  $p = Start-Process -FilePath $py -ArgumentList $argv -WorkingDirectory $wt -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $p.PriorityClass = "BelowNormal"
  "$(Get-Date -Format s) $name pid $($p.Id) -> $log" | Add-Content "$raw\queue_lane$Lane.log"
  if (-not $p.WaitForExit($capms)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $p.Id -Force
    "$(Get-Date -Format s) $name stopped at its cap" | Add-Content "$raw\queue_lane$Lane.log"
    return -1
  }
  "$(Get-Date -Format s) $name rc=$($p.ExitCode)" | Add-Content "$raw\queue_lane$Lane.log"
  return $p.ExitCode
}
$H6 = 21600000
function Lane($B, $h, $first) {
  $tag = "B${B}_h${h}"
  $s = @()
  if ($first -eq "fine30") {
    $s += ,@("fine30_$tag", @("settled_mass_prompt_x60.py", "fine30", "--raw=$raw", "--B=$B", "--h=$h", "--fine=1e-14"), $H6)
  } else {
    $s += ,@("edge_$tag", @("settled_mass_prompt_edge.py", "edge", "--raw=$raw", "--B=$B", "--h=$h", "--tol=1e-14"), $H6)
  }
  $s += ,@("read_$tag", @("settled_mass_prompt_gap.py", "read", "--raw=$raw", "--B=$B", "--h=$h", "--X=30"), $H6)
  $s += ,@("fill_$tag", @("settled_mass_prompt_gap.py", "read", "--raw=$raw", "--B=$B", "--h=$h", "--X=30", "--fill"), $H6)
  return $s
}
if ($Lane -eq 0) {
  # the pilot: the hardest point, B = 0.2 at h = 0.005, 1e-11 below #382's bracket (its own folder, read as a development point)
  $rc = Step "pilot_B0.2_h0.005" @("settled_mass_prompt_gap.py", "read", "--raw=$raw\pilot", "--B=0.2", "--h=0.005", "--X=30", "--As=0.06761884392148655") 3600000
  if ($rc -ne 0) { "failed" | Set-Content "$raw\pilot_done"; "failed" | Set-Content "$raw\lane0_done"; exit 1 }
  "ok" | Set-Content "$raw\pilot_done"
  $steps = Lane "0.175" "0.005" "fine30"
} else {
  while (-not (Test-Path "$raw\pilot_done")) { Start-Sleep -Seconds 30 }
  if ((Get-Content "$raw\pilot_done") -ne "ok") { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($Lane -eq 1) {
    $steps = Lane "0.2" "0.005" "fine30"
  } else {
    if (-not (Test-Path "$raw\points\B0.155_h0.01.jsonl")) { Copy-Item "$root\I395-mac\points\B0.155_h0.01.jsonl" "$raw\points\B0.155_h0.01.jsonl" }
    $steps = Lane "0.155" "0.01" "edge"
  }
}
foreach ($s in $steps) {
  $rc = Step $s[0] $s[1] $s[2]
  if ($rc -eq -1) { "stopped" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
  if ($rc -ne 0) { "failed" | Set-Content "$raw\lane${Lane}_done"; exit 1 }
}
"done" | Set-Content "$raw\lane${Lane}_done"
