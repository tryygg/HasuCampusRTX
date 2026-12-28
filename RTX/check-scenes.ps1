param(
    [Parameter(Mandatory,Position=0)]
    [ValidateSet("stage","blossom","weather","water","motion","deform","deform-transfer","transfer","lighting","walks","walk-cache","reload","benchmark","window","texture","restore","spatial","grass","mirror","ambience","pan","cpu")]
    [string]$Scene,
    [ValidateSet(1280,1440,1600,1920,2560)][int]$Width=1600,
    [ValidateSet("auto","pbo","webgl","texture","webgpu")][string]$Transport="auto",
    [switch]$AllViews,
    [switch]$RasterTimings
)
$ErrorActionPreference="Stop"
$Scene=$Scene.ToLowerInvariant()
if($Transport -eq "auto" -and $Scene -eq "deform"){$Transport="pbo"}
if($Transport -eq "auto" -and $Scene -eq "deform-transfer"){$Transport="texture"}
if(($Scene -eq "deform" -and $Transport -ne "pbo") -or ($Scene -eq "deform-transfer" -and $Transport -ne "texture")){
    throw "Run deform or deform-transfer with the default transport"
}
if($RasterTimings -and $Scene -ne "ambience"){throw "Use -RasterTimings with ambience"}
if($AllViews -and $Scene -ne "spatial"){throw "Use -AllViews with spatial"}
if($Transport -ne "auto" -and $Scene -notin "stage","benchmark","cpu","window","pan","reload","walks","walk-cache","mirror","ambience","deform","deform-transfer" -and !($Scene -eq "transfer" -and $Transport -eq "webgl")){
    throw "Use -Transport with stage, benchmark, cpu, pan, window, reload, walks or transfer -Transport webgl"
}
if($Transport -eq "webgl" -and $Scene -notin "benchmark","transfer"){throw "This test needs direct output"}
# Sample only this test process and its own WebView2 descendants. CPU
# milliseconds are accumulated over all logical cores, not wall frame time.
function Measure-SceneCPU([Diagnostics.Process]$App){
    $list=Get-CimInstance Win32_Process -Filter "Name='msedgewebview2.exe'"
    $browser=($list | Where-Object ParentProcessId -eq $App.Id).ProcessId
    if(!$browser){throw "Test WebView2 not found"}
    $children=$list | Where-Object {$_.ProcessId -in $browser -or $_.ParentProcessId -in $browser}
    $roles=@{}
    $roles[$App.Id]='Native'
    foreach($child in $children){
        $roles[[int]$child.ProcessId]=if($child.CommandLine -match '--type=renderer\b'){'Renderer'}
            elseif($child.CommandLine -match '--type=gpu-process\b'){'Graphics'}else{'Other'}
    }
    $ids=@($App.Id)+@($children.ProcessId)
    $group=Get-Process -Id $ids
    try{
        $start=@{}
        $cost=[ordered]@{Native=0.0;Renderer=0.0;Graphics=0.0;Other=0.0}
        foreach($p in $group){$start[$p.Id]=$p.TotalProcessorTime.TotalMilliseconds}
        $watch=[Diagnostics.Stopwatch]::StartNew()
        Start-Sleep -Milliseconds 6000
        foreach($p in $group){
            $p.Refresh()
            $cost[$roles[$p.Id]]+=$p.TotalProcessorTime.TotalMilliseconds-$start[$p.Id]
        }
        $ms=$watch.Elapsed.TotalMilliseconds
        if($ms -gt 6650){throw "CPU sample exceeded its camera window"}
        foreach($name in @($cost.Keys)){$cost[$name]*=1000/$ms}
        return $cost
    } finally {
        foreach($p in $group){$p.Dispose()}
    }
}

$work=Join-Path $PSScriptRoot ("test\"+$Scene+"-"+(Get-Date -Format "yyyyMMdd-HHmmss-fff"))
$app=Join-Path $work "bin"
$null=New-Item -ItemType Directory -Path $app
foreach($file in "HasuCampusRTX.exe","nvngx_dlss.dll","campus.cso","resolve.cso","present.cso","campus-gpu.cso","resolve-gpu.cso"){
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot "bin\$file") -Destination $app
}
$js=[IO.File]::ReadAllText((Join-Path $PSScriptRoot "bin\bridge.js"))
$sequence=if($Scene -eq "cpu"){"pan"}elseif($Scene -in "grass","mirror"){"spatial"}else{$Scene}
$test=[IO.File]::ReadAllText((Join-Path $PSScriptRoot "src\$sequence-test.js"))
if($Scene -in "grass","mirror"){
    $test+=[Environment]::NewLine+[IO.File]::ReadAllText((Join-Path $PSScriptRoot "src\$Scene-test.js"))
}
if($RasterTimings){$test=$test.Replace("const rasterTimings=false;","const rasterTimings=true;")}
if($AllViews){$test=$test.Replace("const allViews=false;","const allViews=true;")}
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
$direct=($Scene -in "walks","walk-cache","mirror","ambience","transfer","reload","benchmark","window","texture","restore","spatial","grass","pan","cpu","deform-transfer") -and $Transport -ne "webgl"
$psi.EnvironmentVariables["HASU_PRESENT"]=if($direct){"direct"}else{"webgl"}
$psi.EnvironmentVariables["HASU_TRANSFER"]=if($Scene -eq "transfer"){"webgpu"}elseif($Transport -eq "webgl"){"auto"}else{$Transport}
if($Scene -in "benchmark","ambience"){$psi.EnvironmentVariables["HASU_GPU_TIMINGS"]="1"}
if($Scene -in "window","pan"){
    & (Join-Path $PSScriptRoot "src\build-capture.cmd") $work
    if($LASTEXITCODE){throw "Could not build Windows capture probe"}
}
$process=[Diagnostics.Process]::Start($psi)
try {
    $samples=[ordered]@{}
    if($Scene -in "window","pan","cpu"){
        # Sample only the offscreen --test window. No desktop frames are saved.
        $report=Join-Path $work "evidence\capture.txt"
        $logFile=Join-Path $work "evidence\run.log"
        $limit=(Get-Date).AddSeconds(240)
        $views=if($Scene -eq "window"){3,2}else{"stage","quality","lookout","station","park"}
        foreach($mode in $views){
            $found=$false
            while((Get-Date) -lt $limit -and !$process.HasExited){
                if((Test-Path -LiteralPath $logFile) -and (Select-String -LiteralPath $logFile -Pattern "Measure $mode begin" -SimpleMatch -Quiet)){
                    $found=$true
                    break
                }
                Start-Sleep -Milliseconds 50
            }
            if(!$found){throw "Missing test pan for mode $mode. See $work\evidence"}
            if($Scene -eq "cpu"){
                $samples[$mode]=Measure-SceneCPU $process
                continue
            }
            $result=& (Join-Path $work "capture-rate.exe") $process.Id 6000
            if($LASTEXITCODE){throw "Window capture unavailable for mode $mode ($result)"}
            "Mode $mode $result" | Tee-Object -FilePath $report -Append
        }
    }
    $limitMs=if($AllViews -or $RasterTimings){1200000}elseif($Scene -in "ambience","walks"){600000}else{360000}
    if(!$process.WaitForExit($limitMs)){
        $process.Kill()
        throw "Test timed out. See $work\evidence"
    }
    $log=Get-Content -LiteralPath (Join-Path $work "evidence\run.log") -Encoding UTF8 -Raw
    if($process.ExitCode -or $log -notmatch "Clean exit" -or $log -match "FAIL|Uncaught|TypeError|Renderer error|Frame transport:|Version mismatch|404 assets|GPU worker:|Scene build:|WebGL: INVALID"){
        throw "Test failed. See $work\evidence"
    }
    if($direct -and $log -notmatch "DXGI composition "){throw "Direct composition unavailable. See $work\evidence"}
    if($Transport -eq "texture" -or $Scene -in "texture","restore"){
        if($log -notmatch "Verified GPU texture " -or $log -match "Texture input (unavailable|error|fallback)"){throw "Texture path inactive. See $work\evidence"}
    }
    if($Transport -eq "webgpu" -and $log -notmatch "WebGPU async input, verified"){throw "WebGPU path inactive. See $work\evidence"}
    function Assert-LogCount([string]$Pattern,[int]$Count){
        $actual=[regex]::Matches($log,$Pattern).Count
        if($actual -ne $Count){throw "Expected $Count occurrences of '$Pattern', found $actual. See $work\evidence"}
    }
    switch($Scene) {
        stage {
            Assert-LogCount "Stage shelter checks complete" 1
            Assert-LogCount "Stage first live-" 9
            Assert-LogCount "Stage floor match " 3
            Assert-LogCount "Rapid KeyE x9 final=2" 1
            Assert-LogCount "Switch via KeyE" 12
            Assert-LogCount "Live tests completed" 1
        }
        blossom {
            Assert-LogCount "Fixed decoration " 4
            Assert-LogCount "Fixed prop test" 1
        }
        weather {
            Assert-LogCount "Weather UI [a-z]{2} buttons=10" 4
            Assert-LogCount "Weather ground " 1
            Assert-LogCount "Weather checks complete" 1
        }
        water {Assert-LogCount "fixed=true samples=[1-9]" 7}
        motion {
            Assert-LogCount "Motion tests complete" 1
            Assert-LogCount "MV translate " 2
            Assert-LogCount "MV pan " 2
            Assert-LogCount "MV zoom " 2
            Assert-LogCount "MV cut " 1
        }
        deform {
            Assert-LogCount "Object MV " 5
            Assert-LogCount "Wind MV " 3
            Assert-LogCount "Temporal input " 10
            Assert-LogCount "Object motion complete" 1
            $log -split "\r?\n" | Where-Object {$_ -match "Object MV |Wind MV "}
        }
        deform-transfer {
            Assert-LogCount "Validated object frame " 4
            Assert-LogCount "Validated wind frame " 2
            Assert-LogCount "Object DXGI " 4
            Assert-LogCount "Object transfer complete" 1
            $log -split "\r?\n" | Where-Object {$_ -match "Object DXGI |Verified GPU texture "}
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
        texture {
            Assert-LogCount "Testing output DXGI" 1
            if($log -notmatch "Glass grid cells=[1-9]"){throw "Missing campus glass mask"}
            Assert-LogCount "Window probe views [2468]" 1
            Assert-LogCount "Exact GPU planes " 8
            Assert-LogCount "Input handoffs 20 banks=" 1
            Assert-LogCount "WebGPU recovery complete" 1
            Assert-LogCount "PBO recovery complete" 1
            $required=8+[int]([regex]::Match($log,"Window probe views (\d+)").Groups[1].Value)
            if([regex]::Matches($log,"Verified GPU texture [0-9]{7,} bytes").Count -lt $required -or
               [regex]::Matches($log,"Shading bytes changed 0 0 0").Count -lt $required){
                throw "Missing color, depth or motion-vector comparisons. See $work\evidence"
            }
        }
        restore {
            Assert-LogCount "Context recovery complete" 1
            Assert-LogCount "Recovery pixels " 18
            Assert-LogCount "Recovered missing plane [01]" 2
            Assert-LogCount "Snow shelter refreshed [12]" 2
            if([regex]::Matches($log,"Late texture pair").Count -lt 2 -or
               [regex]::Matches($log,"Restored image sources campus=\d+ rooms=[1-9]").Count -lt 2){
                throw "Texture retry or room restoration not exercised. See $work\evidence"
            }
            $log -split "\r?\n" | Where-Object {$_ -match "Recovery pixels |Recovered missing plane |Restored image sources"}
        }
        grass {
            Assert-LogCount "BATCH [^\r\n]+ depth=0 max=[01] " 18
            Assert-LogCount 'RESULT \{"round"' 16
            Assert-LogCount "FINISH GRASS" 1
            $log -split "\r?\n" | Where-Object {$_ -match "RESULT "}
        }
        mirror {
            Assert-LogCount "BATCH [^\r\n]+ depth=0 max=[01] " 16
            Assert-LogCount "Mirror complete" 1
            $log -split "\r?\n" | Where-Object {$_ -match "Mirror (complete|coverage)"}
        }
        "walk-cache" {
            Assert-LogCount "Walk cache complete" 1
            Assert-LogCount "Indexed geometry match" 3
            $log -split "\r?\n" | Where-Object {$_ -match "Travel |Reused walk BLAS|Indexed geometry match"}
        }
        ambience {
            $expected=if($RasterTimings){12}else{8}
            Assert-LogCount 'AMBIENCE \{"scene"' $expected
            if($RasterTimings){Assert-LogCount '"webglMs":\[' $expected}
            Assert-LogCount "Ambience complete" 1
            $log -split "\r?\n" | Where-Object {$_ -match "AMBIENCE "}
        }
        spatial {
            Assert-LogCount "Exact foliage mips " 7
            Assert-LogCount "Contact bindings " 48
            $expected=if($AllViews){206}else{50}
            Assert-LogCount "BATCH [^\r\n]+ depth=0 max=[01] " $expected
            Assert-LogCount "BATCH DONE reduced=\d+ scenes=$expected\b" 1
        }
        cpu {
            Assert-LogCount "Measure \S+ ACK/s" 5
            foreach($mode in $samples.Keys){
                $fps=[regex]::Match($log,"Measure $mode ACK/s ([\d.]+)").Groups[1].Value
                if(![double]$fps){throw "No submitted frames at $mode"}
                $cost=$samples[$mode]
                $total=($cost.Values | Measure-Object -Sum).Sum
                $perFrame=$total/[double]$fps
                $split=foreach($name in $cost.Keys){"$name=$([Math]::Round($cost[$name]/[double]$fps,2))"}
                "$mode total CPU ms/s=$([Math]::Round($total,1)) ACK/s=$fps approx CPU ms/frame=$([Math]::Round($perFrame,2)) $($split -join ' ')" | Tee-Object -FilePath $report -Append
            }
        }
        pan {
            Assert-LogCount "Measure \S+ ACK/s" 5
            $log -split "\r?\n" | Where-Object {$_ -match "Measure \S+ ACK/s"}
        }
        lighting {
            Assert-LogCount "Transport tests complete" 1
            Assert-LogCount "Linear roundtrip " 7
            Assert-LogCount "Contribution lights " 4
            Assert-LogCount "Contribution weather " 3
        }
        walks {
            Assert-LogCount "Walks complete 49 locations 206 views" 1
            Assert-LogCount "Walk OK " 49
            Assert-LogCount "Market 6 local jumps, one scene" 1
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
            $log -split "\r?\n" | Where-Object {$_ -match "BENCH |Display: |WebGPU async input|BLAS bytes |Verified GPU texture |Texture input fallback"}
        }
    }
    Write-Output "Verified $Scene ($Width x $Height). Screenshots and log: $work\evidence"
} finally {
    if(!$process.HasExited){$process.Kill()}
    $process.Dispose()
}
