# Environment setup

**[Home](../Readme.md)** - [Fundamentals](00-fundamentals.md) - [Challenge 1](../challenges/challenge-01.md)

Complete every step before Challenge 1. Steps 1 and 2 involve tenant administrators and can take days; start early.

## 1. Verify subscription permissions

You need **Contributor or Owner** on the subscription (or at least on a resource group, plus the ability to create the Catalyst project) and permission to **register Microsoft Entra applications**.

Check your role assignments:

```bash
az login
az account show --query "{subscription:name, id:id, tenant:tenantId}" -o table
az role assignment list --assignee "$(az ad signed-in-user show --query id -o tsv)" --include-inherited --query "[].{role:roleDefinitionName, scope:scope}" -o table
```

Check whether non-admin users may register apps (Microsoft Entra admin center → **Users** → **User settings** → *Users can register applications*). If this is **No** and you are not an application developer or admin, ask an admin to either grant the permission or **pre-create the Catalyst project** for you and assign you the Azure Migrate built-in roles on it.

## 2. Verify the Azure Catalyst agent is available

1. Open the [Azure portal](https://portal.azure.com) and select **Copilot** in the top bar.
2. Select **New chat**. The agent picker should list **Catalyst agent**.
3. If it is missing, Azure Copilot or the agent has not been enabled for your tenant or your account. An administrator must enable it under Azure Copilot access management. See [Manage access to Azure Copilot](https://learn.microsoft.com/azure/copilot/manage-access).

> ⚠️ This is the most common day-of blocker. Verify with a **participant** account, not an admin account, the day before the event.

## 3. Create the resource group and Azure Catalyst project

### Option A: Portal (recommended for first-timers)

1. Search for **Catalyst** (or **Azure Migrate**) in the portal and open the service.
2. Select **Create project**.
3. Choose your subscription, create a resource group such as `rg-catalyst-microhack`, name the project `catalyst-microhack-<yourname>`, and pick a **geography** close to you. The geography controls where project metadata is stored.
4. Select **Create** and wait a few minutes.

### Option B: Script

From the `labautomation` folder, with Azure CLI logged in:

```powershell
./deploy-lab.ps1 -SubscriptionId <id> -ParticipantName <yourname> -Location westeurope
```

The script creates the resource group, deploys `templates/main.bicep` (the Azure Catalyst project), generates the Contoso inventory CSV, and prints next steps. Run with `-WhatIf` first to preview.

> ℹ️ The Bicep template compiles and lints clean, but the portal **Create project** flow is the fully exercised path. The portal also registers the Discovery and assessment tool; if a project created by the script prompts you to add that tool on first open, accept it. If the script path gives you any trouble, fall back to Option A.

## 4. Get the inventory dataset

Use the bundled **`templates/inventory/contoso-50.csv`** (about 50 servers across eight applications), or generate your own variant:

```bash
python labautomation/generate-inventory.py --servers 50 --seed 42 --out my-inventory.csv
```

The generator always emits the exact 27-column header of the [official Azure Migrate CSV template](https://go.microsoft.com/fwlink/?linkid=2109031), supported OS name strings, hypervisor, utilization, disk, and network data, so imports succeed without warnings and business cases can right-size.

> ℹ️ Servers imported from CSV can be **assessed but not migrated**. That is expected for this lab.

## 5. Optional: extra exports for the AI import bonus

Challenge 1 has a bonus that uses the **AI inventory-export import** (preview). It accepts CMDB-style exports in their native shape. The generator can emit a ServiceNow-like export for this purpose:

```bash
python labautomation/generate-inventory.py --servers 50 --seed 42 --format servicenow --out contoso-servicenow.csv
```

Your organization must permit the exported inventory data to be processed by AI in Azure Catalyst.

To also get **web apps** into inventory (required for the GitHub Copilot modernization code insights flow), generate the matching web app export and upload it in the same AI import:

```bash
python labautomation/generate-inventory.py --servers 50 --seed 42 --format webapps --out contoso-webapps.csv
```

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| **Create project** fails with an authorization error | Missing Contributor/Owner or Entra app-registration permission | Have an admin grant the role or pre-create the project |
| Catalyst agent missing from Copilot's agent picker | Azure Copilot or the agent not enabled | Admin enables under Azure Copilot access management |
| CSV import status **Failed** | Header altered, unsupported OS name, non-numeric values | Download the error CSV from the import blade, fix, re-upload. Compare your header row to the official template |
| Import completes with **warnings** | Optional fields missing | Acceptable; fill utilization columns for better right-sizing |
| Business case shows servers as **Unknown** utilization | No CPU/memory utilization in the import | Use the bundled dataset or regenerate; it includes utilization |
| Portal still says **Azure Migrate** | Rename transition | Same service; proceed |
