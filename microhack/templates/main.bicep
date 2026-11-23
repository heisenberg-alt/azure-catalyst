// Azure Catalyst (formerly Azure Migrate) project for the MicroHack.
// Deploy at resource-group scope:
//   az deployment group create -g <rg> -f main.bicep -p projectName=<name> location=<region>
//
// Azure Catalyst is a free service. The project stores discovery, assessment,
// and business case metadata only; no compute is provisioned.
//
// Validation status: compiles and lints clean with `az bicep build`. The portal
// "Create project" flow additionally registers the Discovery and assessment tool;
// if the portal prompts you to add that tool when you first open a project created
// from this template, accept the prompt. Resource tags are applied to the resource
// group by deploy-lab.ps1 because this resource type does not accept tags.

targetScope = 'resourceGroup'

@description('Name of the Azure Catalyst project. 3-63 chars, letters, numbers, hyphens.')
@minLength(3)
@maxLength(63)
param projectName string

@description('Azure region for the project (controls metadata residency). Must be a supported Azure Migrate geography region.')
param location string = resourceGroup().location

resource project 'Microsoft.Migrate/migrateProjects@2020-05-01' = {
  name: projectName
  location: location
  properties: {}
}

@description('Resource ID of the Azure Catalyst project.')
output projectId string = project.id

@description('Portal deep link to the project.')
output portalUrl string = 'https://portal.azure.com/#@/resource${project.id}'
