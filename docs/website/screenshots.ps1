<#
Takes the pictures of the website again with an invented network. Needs the .venv of the repository, reinstalled after a version bump.
pwsh docs\website\screenshots.ps1
#>
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$repository = (Resolve-Path "$PSScriptRoot\..\..").Path
& "$repository\.venv\Scripts\python.exe" "$repository\docs\videos\demo.py" website "$PSScriptRoot\screenshots"
