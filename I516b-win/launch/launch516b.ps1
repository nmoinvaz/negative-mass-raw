# launch516b.ps1: starts lanes 0 to 3 of I516b-win, one keepawake per lane, and memsample, each through WMI
# Win32_Process.Create of conhost.exe --headless, so a session restart cannot end them.
$raw = "C:\Users\nathan\Source\negative-mass-raw\I516b-win"
$sp = Split-Path -Parent $MyInvocation.MyCommand.Path
$ps = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File"

function Start-Headless($cmdFile) {
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{
    CommandLine = "conhost.exe --headless cmd.exe /c $cmdFile"; CurrentDirectory = $raw }
  if ($r.ReturnValue -ne 0) { throw "Create failed rc $($r.ReturnValue) for $cmdFile" }
  return $r.ProcessId
}
function Child($ppid, $name) {
  for ($i = 0; $i -lt 40; $i++) {
    $c = Get-CimInstance Win32_Process -Filter "ParentProcessId=$ppid AND Name='$name'" | Select-Object -First 1
    if ($c) { return $c }
    Start-Sleep -Milliseconds 250
  }
  return $null
}

$t0 = Get-Date -Format s
"launch $t0" | Add-Content "$sp\launch516b.log"
foreach ($lane in 0, 1, 2, 3) {
  Set-Content "$sp\lane$lane.cmd" "@echo off`r`n$ps `"$raw\run_lane.ps1`" -Lane $lane`r`n" -Encoding ascii
  $conhost = Start-Headless "$sp\lane$lane.cmd"
  $cmd = Child $conhost "cmd.exe"
  $pwsh = if ($cmd) { Child $cmd.ProcessId "powershell.exe" } else { $null }
  if (-not $pwsh) { throw "lane ${lane}: no powershell child found" }
  "lane ${lane} : conhost $conhost cmd $($cmd.ProcessId) powershell $($pwsh.ProcessId)" | Add-Content "$sp\launch516b.log"
  Set-Content "$sp\ka$lane.cmd" "@echo off`r`n$ps `"$raw\keepawake.ps1`" -QueuePid $($pwsh.ProcessId)`r`n" -Encoding ascii
  $ka = Start-Headless "$sp\ka$lane.cmd"
  $kacmd = Child $ka "cmd.exe"
  $kaps = if ($kacmd) { Child $kacmd.ProcessId "powershell.exe" } else { $null }
  "keepawake ${lane} : conhost $ka powershell $($kaps.ProcessId) (queue pid $($pwsh.ProcessId))" | Add-Content "$sp\launch516b.log"
}
Set-Content "$sp\memsample.cmd" "@echo off`r`n$ps `"$raw\memsample.ps1`"`r`n" -Encoding ascii
$ms = Start-Headless "$sp\memsample.cmd"
$mscmd = Child $ms "cmd.exe"
$msps = if ($mscmd) { Child $mscmd.ProcessId "powershell.exe" } else { $null }
"memsample : conhost $ms powershell $($msps.ProcessId)" | Add-Content "$sp\launch516b.log"
Get-Content "$sp\launch516b.log"
