<#
Captures the views of the introduction films in the dark theme with an invented network. The interface is English only, so both films use the same pictures.
pwsh docs\videos\intro\record.ps1
#>
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$repository = (Resolve-Path "$PSScriptRoot\..\..\..").Path
& "$repository\.venv\Scripts\python.exe" "$repository\docs\videos\demo.py" intro "$repository\dist\videos\work\intro\clips"
