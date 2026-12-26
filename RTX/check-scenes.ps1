param(
    [Parameter(Mandatory,Position=0)]
    [ValidateSet("stage","blossom","water","motion","transfer","lighting","walks","reload","benchmark","window")]
    [string]$Scene,
    [ValidateSet(1280,1440,1600,1920,2560)][int]$Width=1600,
    [ValidateSet("auto","pbo","webgl")][string]$Transport="auto"
)
$ErrorActionPreference="Stop"
$Scene=$Scene.ToLowerInvariant()
if($Transport -ne "auto" -and $Scene -ne "benchmark" -and !($Scene -eq "transfer" -and $Transport -eq "webgl")){
    throw "Use -Transport with benchmark, or transfer -Transport webgl"
}
$work=Join-Path $PSScriptRoot ("test\"+$Scene+"-"+(Get-Date -Format "yyyyMMdd-HHmmss-fff"))
$app=Join-Path $work "bin"
$null=New-Item -ItemType Directory -Path $app
foreach($file in "HasuCampusRTX.exe","nvngx_dlss.dll","campus.cso","resolve.cso","present.cso"){
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot "bin\$file") -Destination $app
}
$js=[IO.File]::ReadAllText((Join-Path $PSScriptRoot "bin\bridge.js"))
$test=[IO.File]::ReadAllText((Join-Path $PSScriptRoot "src\$Scene-test.js"))
$first=$js.IndexOf('// Test-only camera sequence')
$end=$js.IndexOf('send("ready");')
$size='OW=Math.max(8,Math.floor(width*ratio/2)*2);OH=Math.max(8,Math.floor(height*ratio/2)*2);'
if($first -lt 0 -or $end -le $first -or !$js.Contains($size)){throw "Test hook missing"}
$Height=[int]($Width*9/16)
$source=$js.Substring(0,$first)+$test+[Environment]::NewLine+$js.Substring($end)
$source=$source.Replace($size,"OW=$Width;OH=$Height;")
[IO.File]::WriteAllText((Join-Path $app "bridge.js"),$source,[Text.UTF8Encoding]::new($false))
$psi=New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName=Join-Path $app "HasuCampusRTX.exe"
$psi.Arguments="--test"
$psi.WorkingDirectory=$app
$psi.WindowStyle=[Diagnostics.ProcessWindowStyle]::Hidden
$psi.UseShellExecute=$false
$psi.CreateNoWindow=$true
$campus=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot "..\HasuCampus"))
if(!$env:HASU_CAMPUS_ROOT -and (Test-Path -LiteralPath (Join-Path $campus "data\resources.json"))){
    $psi.EnvironmentVariables["HASU_CAMPUS_ROOT"]=$campus
}
$direct=($Scene -in "walks","transfer","reload","benchmark","window") -and $Transport -ne "webgl"
$psi.EnvironmentVariables["HASU_PRESENT"]=if($direct){"direct"}else{"webgl"}
$psi.EnvironmentVariables["HASU_TRANSFER"]=if($Transport -eq "pbo"){"pbo"}else{"auto"}
if($Scene -eq "window"){
    & (Join-Path $PSScriptRoot "src\build-capture.cmd") $work
    if($LASTEXITCODE){throw "Could not build Windows capture probe"}
}
$process=[Diagnostics.Process]::Start($psi)
try {
    if($Scene -eq "window"){
        # Sample only the offscreen --test window. No desktop frames are saved.
        $report=Join-Path $work "evidence\capture.txt"
        $logFile=Join-Path $work "evidence\run.log"
        $limit=(Get-Date).AddSeconds(152)
        foreach($mode in 3,2){
            $found=$false
            while((Get-Date) -lt $limit -and !$process.HasExited){
                if((Test-Path -LiteralPath $logFile) -and (Select-String -LiteralPath $logFile -Pattern "Measure $mode begin" -SimpleMatch -Quiet)){
                    $found=$true
                    break
                }
                Start-Sleep -Milliseconds 50
            }
            if(!$found){throw "Missing test pan for mode $mode. See $work\evidence"}
            $result=& (Join-Path $work "capture-rate.exe") $process.Id 6000
            if($LASTEXITCODE){throw "Window capture unavailable for mode $mode ($result)"}
            "Mode $mode $result" | Tee-Object -FilePath $report -Append
        }
    }
    if(!$process.WaitForExit(360000)){
        $process.Kill()
        throw "Test timed out. See $work\evidence"
    }
    $log=Get-Content -LiteralPath (Join-Path $work "evidence\run.log") -Encoding UTF8 -Raw
    if($process.ExitCode -or $log -notmatch "Clean exit" -or $log -match "FAIL|Uncaught|TypeError|Renderer error|Frame transport:|Version mismatch|404 assets|GPU worker:|Scene build:|WebGL: INVALID"){
        throw "Test failed. See $work\evidence"
    }
    if($direct -and $log -notmatch "DXGI composition "){throw "Direct composition unavailable. See $work\evidence"}
    function Assert-LogCount([string]$Pattern,[int]$Count){
        $actual=[regex]::Matches($log,$Pattern).Count
        if($actual -ne $Count){throw "Expected $Count occurrences of '$Pattern', found $actual. See $work\evidence"}
    }
    switch($Scene) {
        stage {
            Assert-LogCount "Rapid KeyE x9 final=2" 1
            Assert-LogCount "Switch via KeyE" 12
            Assert-LogCount "Live tests completed" 1
        }
        blossom {
            Assert-LogCount "Fixed decoration " 4
            Assert-LogCount "Fixed prop test" 1
        }
        water {Assert-LogCount "fixed=true samples=[1-9]" 7}
        motion {
            Assert-LogCount "Motion tests complete" 1
            Assert-LogCount "MV translate " 2
            Assert-LogCount "MV pan " 2
            Assert-LogCount "MV zoom " 2
            Assert-LogCount "MV cut " 1
        }
        transfer {
            if($direct){Assert-LogCount "Testing output DXGI" 1}
            else{Assert-LogCount "Testing output WebGL2" 1}
            if([regex]::Matches($log,"Verified GPU upload [0-9]{7,} bytes").Count -lt 8){
                throw "GPU input validation incomplete. See $work\evidence"
            }
            if($log -match "WebView2 mapped input" -and ($log -notmatch "bytes, bank 4096" -or $log -notmatch "bytes, bank 268435456")){
                throw "GPU bank coverage incomplete. See $work\evidence"
            }
            Assert-LogCount "Exact planes " 8
            Assert-LogCount "PBO recovery complete" 1
            if([regex]::Matches($log,"WebGPU async input, verified [0-9]{7,} bytes").Count -lt 8){
                throw "Full plane validation incomplete. See $work\evidence"
            }
        }
        lighting {
            Assert-LogCount "Transport tests complete" 1
            Assert-LogCount "Linear roundtrip " 7
            Assert-LogCount "Contribution lights " 4
            Assert-LogCount "Contribution weather " 3
        }
        walks {
            Assert-LogCount "Walks complete 49 locations 197 views" 1
            Assert-LogCount "Walk OK " 49
        }
        reload {
            Assert-LogCount "reload while busy" 1
            Assert-LogCount "reload finished" 1
            Assert-LogCount "LIGHTS " 5
            Assert-LogCount "roundtrip complete" 1
        }
        window {
            Assert-LogCount "Measure [23] ACK/s" 2
            $log -split "\r?\n" | Where-Object {$_ -match "Measure [23] "}
        }
        benchmark {
            Assert-LogCount "BENCH DONE" 1
            Assert-LogCount "BENCH \S+ count=160" 6
            $log -split "\r?\n" | Where-Object {$_ -match "BENCH |Display: |WebGPU async input|BLAS bytes "}
        }
    }
    Write-Output "Verified $Scene ($Width x $Height). Screenshots and log: $work\evidence"
} finally {
    if(!$process.HasExited){$process.Kill()}
    $process.Dispose()
}
