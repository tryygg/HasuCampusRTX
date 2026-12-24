param([Parameter(Mandatory)][ValidateSet("stage","water")][string]$Scene)
$ErrorActionPreference="Stop"
$work=Join-Path $PSScriptRoot ("test\"+$Scene+"-"+(Get-Date -Format "yyyyMMdd-HHmmss"))
$app=Join-Path $work "bin"
$null=New-Item -ItemType Directory -Path $app
foreach($file in "HasuCampusRTX.exe","nvngx_dlss.dll","campus.cso","resolve.cso","present.cso"){
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot "bin\$file") -Destination $app
}
$js=[IO.File]::ReadAllText((Join-Path $PSScriptRoot "bin\bridge.js"))
$test=[IO.File]::ReadAllText((Join-Path $PSScriptRoot "src\$Scene-test.js"))
$first=$js.IndexOf('const verify={')
$end=$js.IndexOf('send("ready");')
if($first -lt 0 -or $end -le $first){throw "Test hook missing"}
[IO.File]::WriteAllText((Join-Path $app "bridge.js"),$js.Substring(0,$first)+$test+[Environment]::NewLine+$js.Substring($end),[Text.UTF8Encoding]::new($false))
$process=Start-Process -FilePath (Join-Path $app "HasuCampusRTX.exe") -WorkingDirectory $app -ArgumentList "--test" -WindowStyle Hidden -PassThru
if(!$process.WaitForExit(180000)){throw "Test did not finish. See $work\evidence"}
$log=Get-Content -LiteralPath (Join-Path $work "evidence\run.log") -Raw
if($process.ExitCode -or $log -notmatch "Clean exit" -or $log -match "FAIL|TypeError|Renderer error|Version mismatch"){throw "Test failed. See $work\evidence"}
if($Scene -eq "stage" -and ($log -notmatch "Rapid KeyE x9 final=2" -or [regex]::Matches($log,"Switch via KeyE").Count -ne 12)){throw "Stage coverage incomplete"}
if($Scene -eq "water" -and [regex]::Matches($log,"fixed=true samples=[1-9]").Count -ne 7){throw "Water coverage incomplete"}
Write-Output "Verified $Scene. Screenshots and log: $work\evidence"
