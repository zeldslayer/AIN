[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$Python,
 [Parameter(Mandatory=$true)][string]$Repo,
 [Parameter(Mandatory=$true)][string]$Properties,
 [Parameter(Mandatory=$true)][string]$Addons,
 [Parameter(Mandatory=$true)][string]$Inventory,
 [Parameter(Mandatory=$true)][string]$Work,
 [switch]$ConfirmPrivate
)
$ErrorActionPreference = 'Stop'
if (-not $ConfirmPrivate) { throw 'Confirma carpeta privada local fuera de repositorio, sincronización y producción; red desconectada si viable.' }
if ($env:CI -or $env:GITHUB_ACTIONS) { throw 'No ejecutar en CI.' }
& $Python -I -B (Join-Path $PSScriptRoot 'AIN_T11B_AUDIT.py') --repo $Repo --properties $Properties --addons $Addons --inventory $Inventory --work $Work --provenance (Join-Path $PSScriptRoot 'AIN_T11B_PROVENANCE.json') --confirm-private
if ($LASTEXITCODE -ne 0) { throw "Cotejo no certificado. Revisa informe privado, no repares ni repitas sobre la misma BD." }
