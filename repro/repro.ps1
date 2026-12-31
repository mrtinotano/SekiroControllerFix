# repro.ps1 0|1|2|3   puts the test DLL in the game folder in that mode and starts Sekiro
#   0 nothing simulated   1 phantom controller   2 broken WMI   3 both, with the fix
# repro.ps1 end       puts the normal mod back and removes the test files
param([Parameter(Mandatory)][ValidateSet('0','1','2','3','end')][string]$Mode, [switch]$NoLaunch,
      [string]$Game = "${env:ProgramFiles(x86)}\Steam\steamapps\common\Sekiro")
$ErrorActionPreference = 'Stop'
if (Get-Process sekiro -ErrorAction SilentlyContinue) { throw 'Close Sekiro first.' }
$mod = Join-Path $PSScriptRoot '..\src\out\xinput1_3.dll'
$test = Join-Path $PSScriptRoot 'out\xinput1_3.dll'
$last = Join-Path $PSScriptRoot 'out\installed.dll'
$dest = Join-Path $Game 'xinput1_3.dll'
if (Test-Path $dest) { # only overwrite a DLL that came from this project
    $ours = $mod, $test, $last | Where-Object { Test-Path $_ } | ForEach-Object { (Get-FileHash $_).Hash }
    if ((Get-FileHash $dest).Hash -notin $ours) { throw "$dest is not from this project; remove it yourself first." }
}
if ($Mode -eq 'end') {
    Copy-Item $mod $dest -Force
    if (Test-Path "$Game\padtest.log") { Move-Item "$Game\padtest.log" (Join-Path $PSScriptRoot 'out\padtest.log') -Force }
    if (Test-Path "$Game\padtest_mode.txt") { Remove-Item "$Game\padtest_mode.txt" }
    'Normal mod restored.'
} else {
    Copy-Item $test $dest -Force
    Copy-Item $test $last -Force
    Set-Content "$Game\padtest_mode.txt" $Mode -Encoding ascii -NoNewline
    "Mode $Mode ready."
    if (-not $NoLaunch) { Start-Process 'steam://rungameid/814380' }
}
