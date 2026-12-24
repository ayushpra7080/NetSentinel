<#
    Builds C:\Roshan\installer\out\NetSentinel-<version>-x64.msi from source.

    1. publishes the WPF app self-contained for win-x64
    2. regenerates the WiX payload fragment from the publish folder
    3. rebuilds the branded wizard bitmaps
    4. compiles and links the MSI with WiX Toolset 4.0.5

    Requires: .NET SDK, Python with Pillow, and `wix extension add -g WixToolset.UI.wixext/4.0.5`.
#>

[CmdletBinding()]
param(
    [string]$Version = "1.0.3"
)

$ErrorActionPreference = "Stop"
$project = Join-Path $PSScriptRoot "..\src\NetSentinel\NetSentinel.csproj"
if (([xml](Get-Content $project -Raw)).Project.PropertyGroup.Version -ne $Version) {
    throw "Installer and application versions must match."
}
$root     = Split-Path -Parent $PSScriptRoot          # C:\Roshan
$inst     = Join-Path $root "installer"
$publish  = Join-Path $root "publish"
$out      = Join-Path $inst "out"
$msiName  = "NetSentinel-$Version-x64.msi"

Write-Host "==> dotnet publish (self-contained win-x64)" -ForegroundColor Cyan
dotnet publish (Join-Path $root "src\NetSentinel\NetSentinel.csproj") `
    -c Release -r win-x64 --self-contained -o $publish --nologo -v q
if ($LASTEXITCODE) { throw "dotnet publish failed" }

Write-Host "==> WiX payload fragment" -ForegroundColor Cyan
python (Join-Path $inst "gen-payload.py")
if ($LASTEXITCODE) { throw "gen-payload.py failed" }

Write-Host "==> branding bitmaps" -ForegroundColor Cyan
python (Join-Path $root "tools\make-branding.py")
if ($LASTEXITCODE) { throw "make-branding.py failed" }

Write-Host "==> wix build ($msiName)" -ForegroundColor Cyan
dotnet build (Join-Path $inst "NetSentinel.wixproj") -c Release -v m `
    -p:NetSentinelVersion=$Version -p:OutputName=$($msiName -replace '\.msi$', '')
if ($LASTEXITCODE) { throw "wix build failed" }

New-Item -ItemType Directory -Force -Path $out | Out-Null
$built = Get-Item (Join-Path $inst "bin\x64\Release\$msiName")
Copy-Item $built.FullName (Join-Path $out $msiName) -Force

$size = [math]::Round((Get-Item (Join-Path $out $msiName)).Length / 1MB, 1)
Write-Host "==> $out\$msiName ($size MB)" -ForegroundColor Green
