$ErrorActionPreference = 'Stop'
$refreshDirectory = $PSScriptRoot
$refreshRepository = Join-Path $refreshDirectory 'repo'
$gitExecutable = 'C:\Git\cmd\git.exe'
$pythonExecutable = 'C:\Program Files\Python314\python.exe'
$logFile = Join-Path $refreshDirectory 'last-run.log'

function Invoke-ProfileGit {
    param([string[]]$Arguments)
    $previousPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $output = & $gitExecutable -C $refreshRepository @Arguments 2>&1
    $resultCode = $LASTEXITCODE
    $ErrorActionPreference = $previousPreference
    $output | Out-File -LiteralPath $logFile -Append -Encoding utf8
    if ($resultCode -ne 0) { throw "Git failed: $($Arguments -join ' ')" }
}

try {
    "Profile refresh started: $(Get-Date -Format o)" | Set-Content -LiteralPath $logFile -Encoding utf8
    if (-not (Test-Path -LiteralPath (Join-Path $refreshRepository '.git'))) { throw 'Dedicated refresh checkout is missing.' }
    Invoke-ProfileGit -Arguments @('pull','--ff-only','origin','main')
    $ErrorActionPreference = 'Continue'
    $output = & $pythonExecutable (Join-Path $refreshRepository 'scripts\refresh_live_stats.py') 2>&1
    $resultCode = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    $output | Out-File -LiteralPath $logFile -Append -Encoding utf8
    if ($resultCode -ne 0) { throw 'Public calendar fetch or rendering failed. Existing published cards were retained.' }
    Invoke-ProfileGit -Arguments @('add','--','assets/aot/live')
    & $gitExecutable -C $refreshRepository diff --cached --quiet -- assets/aot/live
    if ($LASTEXITCODE -eq 0) {
        'No activity-card changes.' | Add-Content -LiteralPath $logFile
        exit 0
    }
    Invoke-ProfileGit -Arguments @('commit','-m','Refresh GitHub and LeetCode public activity [skip ci]')
    Invoke-ProfileGit -Arguments @('pull','--rebase','origin','main')
    Invoke-ProfileGit -Arguments @('-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin','HEAD:main')
    "Profile refresh succeeded: $(Get-Date -Format o)" | Add-Content -LiteralPath $logFile
    exit 0
} catch {
    "Profile refresh failed: $($_.Exception.Message)" | Add-Content -LiteralPath $logFile
    exit 1
}
