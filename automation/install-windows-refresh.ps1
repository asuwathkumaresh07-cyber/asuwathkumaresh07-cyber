param([switch]$RunNow)
$ErrorActionPreference = 'Stop'
$refreshDirectory = Join-Path $env:USERPROFILE '.profile-refresh'
$refreshRepository = Join-Path $refreshDirectory 'repo'
$gitExecutable = 'C:\Git\cmd\git.exe'
New-Item -ItemType Directory -Path $refreshDirectory -Force | Out-Null
if (-not (Test-Path -LiteralPath (Join-Path $refreshRepository '.git'))) {
    & $gitExecutable clone --depth 1 --filter=blob:none --no-checkout 'https://github.com/asuwathkumaresh07-cyber/asuwathkumaresh07-cyber.git' $refreshRepository
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the dedicated refresh checkout.' }
    & $gitExecutable -C $refreshRepository sparse-checkout set --no-cone '/scripts/' '/assets/aot/live/'
    & $gitExecutable -C $refreshRepository checkout main
    if ($LASTEXITCODE -ne 0) { throw 'Could not initialize the refresh checkout.' }
}
& $gitExecutable -C $refreshRepository config user.name 'asuwathkumaresh07-cyber'
& $gitExecutable -C $refreshRepository config user.email '225326641+asuwathkumaresh07-cyber@users.noreply.github.com'
& $gitExecutable -C $refreshRepository config core.autocrlf false
$runner = Join-Path $refreshDirectory 'refresh-profile.ps1'
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'windows-refresh.ps1') -Destination $runner -Force
$powershellExecutable = Join-Path $env:WINDIR 'System32\WindowsPowerShell\v1.0\powershell.exe'
$action = New-ScheduledTaskAction -Execute $powershellExecutable -Argument "-NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$runner`"" -WorkingDirectory $refreshDirectory
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddHours(6) -RepetitionInterval (New-TimeSpan -Hours 6)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 15) -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
$account = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$principal = New-ScheduledTaskPrincipal -UserId $account -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName 'Asuwath-Profile-Live-Stats' -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description 'Refresh public GitHub and LeetCode activity cards every six hours while this user session is available.' -Force | Out-Null
if ($RunNow) { Start-ScheduledTask -TaskName 'Asuwath-Profile-Live-Stats' }
Get-ScheduledTask -TaskName 'Asuwath-Profile-Live-Stats' | Select-Object TaskName,State
Get-ScheduledTaskInfo -TaskName 'Asuwath-Profile-Live-Stats' | Select-Object NextRunTime,LastTaskResult
