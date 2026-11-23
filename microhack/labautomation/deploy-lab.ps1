#Requires -Version 7.0
<#
.SYNOPSIS
    Provisions the Azure Catalyst MicroHack lab for one participant.

.DESCRIPTION
    Creates a resource group, deploys templates/main.bicep (an Azure Catalyst project),
    generates the Contoso inventory CSV with labautomation/generate-inventory.py,
    and prints the next steps. Idempotent: re-running updates in place.

    Azure Catalyst is a free service; the only billable artifact is negligible
    metadata storage inside the project.

.PARAMETER SubscriptionId
    Target subscription. Defaults to the current az CLI context.

.PARAMETER ParticipantName
    Short lowercase identifier appended to resource names (for example "team01").

.PARAMETER Location
    Azure region for the resource group and project. Overrides lab-defaults.json.

.PARAMETER SkipInventory
    Do not (re)generate the inventory CSV.

.EXAMPLE
    ./deploy-lab.ps1 -ParticipantName team01 -Location westeurope -WhatIf
    ./deploy-lab.ps1 -ParticipantName team01 -Location westeurope
#>
[CmdletBinding(SupportsShouldProcess)]
param(
    [string]$SubscriptionId,
    [Parameter(Mandatory)][ValidatePattern('^[a-z0-9]{2,12}$')][string]$ParticipantName,
    [string]$Location,
    [switch]$SkipInventory
)

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $here
$defaults = Get-Content (Join-Path $here 'lab-defaults.json') -Raw | ConvertFrom-Json

if (-not $Location) { $Location = $defaults.location }
$rgName = "$($defaults.resourceGroupPrefix)-$ParticipantName"
$projectName = "$($defaults.projectPrefix)-$ParticipantName"
$bicep = Join-Path $root 'templates/main.bicep'
$inventoryDir = Join-Path $root 'templates/inventory'
$inventoryCsv = Join-Path $inventoryDir "contoso-$($defaults.inventoryServers).csv"

function Assert-Tool($name, $hint) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) { throw "$name not found. $hint" }
}
Assert-Tool az 'Install Azure CLI: https://aka.ms/installazurecli'
Assert-Tool python 'Install Python 3: https://www.python.org/downloads/'

if ($SubscriptionId) { az account set --subscription $SubscriptionId | Out-Null }
$ctx = az account show --query '{name:name,id:id,user:user.name}' -o json | ConvertFrom-Json
Write-Host "Subscription : $($ctx.name) ($($ctx.id))"
Write-Host "Signed in as : $($ctx.user)"
Write-Host "Resource grp : $rgName in $Location"
Write-Host "Project      : $projectName"

$tagArgs = ($defaults.tags.PSObject.Properties | ForEach-Object { "$($_.Name)=$($_.Value)" })

if ($PSCmdlet.ShouldProcess($rgName, 'Create resource group')) {
    az group create --name $rgName --location $Location --tags @tagArgs --only-show-errors -o none
}

if ($PSCmdlet.ShouldProcess($projectName, 'Deploy Azure Catalyst project (Bicep)')) {
    az deployment group create `
        --resource-group $rgName `
        --name "catalyst-microhack-$(Get-Date -Format yyyyMMddHHmmss)" `
        --template-file $bicep `
        --parameters projectName=$projectName location=$Location `
        --only-show-errors -o table
}

if (-not $SkipInventory -and $PSCmdlet.ShouldProcess($inventoryCsv, 'Generate inventory CSV')) {
    New-Item -ItemType Directory -Force -Path $inventoryDir | Out-Null
    python (Join-Path $here 'generate-inventory.py') --servers $defaults.inventoryServers --seed $defaults.inventorySeed --out $inventoryCsv
    python (Join-Path $here 'generate-inventory.py') --servers $defaults.inventoryServers --seed $defaults.inventorySeed --format servicenow --out (Join-Path $inventoryDir 'contoso-servicenow.csv')
}

Write-Host ''
Write-Host 'Next steps' -ForegroundColor Green
Write-Host "  1. Portal > search 'Catalyst' > open project '$projectName'."
Write-Host "  2. Start discovery > Using file import > upload $inventoryCsv"
Write-Host '  3. Azure Copilot > New chat > Catalyst agent. If the agent is missing, a tenant admin must enable it.'
Write-Host '  4. Begin challenges/challenge-01.md'
