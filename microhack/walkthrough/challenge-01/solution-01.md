# Know the Estate — Import and Enrich the Inventory

**[Home](../../Readme.md)** - [Next Challenge Solution](../challenge-02/solution-02.md)

**Duration:** 45 minutes

## Goal

Import Contoso's 50-server estate through the CSV template, verify it, and enrich it with environment tags and application groups so that later business cases, assessments, and the Catalyst agent have business context to work with.

> ℹ️ Portal labels are still transitioning from "Azure Migrate" to "Azure Catalyst". Where this guide names a blade, accept either name.

## Actions

### Choose the discovery method

1. Re-read the discovery method table in [docs/00-fundamentals.md](../../docs/00-fundamentals.md).
2. Model answer: *"Contoso already has a CMDB export and we need facts within the hour, so file import is the fastest credible start; in the engagement we would deploy the appliance for continuous performance data and dependency analysis, and keep the imported servers for the business case until then."*

### Import the CSV

1. Open your Catalyst project. On the project overview, select **Start discovery** (in older layouts: **Servers, databases and web apps** → **Discover**).
2. Choose **Using file import** → **Import using CSV** (not RVTools, not the AI inventory-export option).
3. Upload `templates/inventory/contoso-50.csv` and select **Import**.
4. Watch the import status. It should reach **Completed**. Expected result: **50 servers**, **0 errors**. Warnings may appear for servers without a second disk; they are harmless.
5. If the status is **Failed**, select **Download error details**, open the CSV, and look at the added error column. The two most common causes are an edited header row and an OS name that is not in the supported list. Fix and re-upload; re-importing a row with the same **Server name** updates it.

### Verify

1. On the project overview select the **Discovered servers** count, then the **Import based** tab.
2. Confirm 50 servers. Spot-check `contoso-erp-sql-01.contoso.local` (24 cores, 128 GB, Windows Server 2016) and `contoso-infra-backup-01.contoso.local` (physical).

### Explore the inventory

Use the portal filters, or open **Azure Copilot → New chat → Catalyst agent**, select the project, and ask:

| Question | Prompt | Expected answer with seed 42 |
|---|---|---|
| End-of-support OS | `Show workloads that are running end-of-support operating systems.` | All **Windows Server 2012 R2** servers (HR app and SQL, some infra file/print servers) and **Red Hat Enterprise Linux 7** servers. Count them; the exact number depends on the random pool but is typically 8 to 12. |
| Physical servers | `List the physical servers in my inventory.` | The backup server, most file servers (physical chance 80%). Usually 2 to 3. |
| Utilization outliers | `Which servers have the highest CPU utilization? Which are nearly idle?` | Highest: BI app and SQL, ERP SQL, SAP. Idle: dev, test, print, domain controllers. |

The generator prints the end-of-support and physical counts to the console when you run it, so coaches can check participants' answers exactly for a given seed.

### Enrich the inventory

Naming convention: `contoso-<application>-<tier>-NN`. Applications: `webstore`, `erp`, `hr`, `bi`, `intranet`, `lnx` (Linux API and web platform, plus `sap`), `infra`, `dev`, `test`.

1. In the inventory view, multi-select servers by name filter (for example `contoso-webstore-`) and apply tags. Tag **Environment**: `dev-*` → Development, `test-*` → Test, everything else → Production.
2. Create **application groups** for at least: Webstore (web + app + sql), ERP (app + sql), HR (app + sql), BI (app + sql), Intranet (web + sql), Infra (dc + file + print + backup). The Linux API and web servers can be one "Digital platform" application and SAP its own.
3. Alternatively ask the agent: `I want to enrich my inventory. How does tagging work?` and follow its guidance; the agent can also propose application groupings (`Show all applications discovered in my data center.`), though with imported data (no dependency information) its confidence will be low. Discuss why.

### Risk findings (model answers)

1. **End-of-support exposure in a system of record.** The HR application and its SQL Server run on Windows Server 2012 R2, which is out of support; they need an OS upgrade or an Azure target with Extended Security Updates before or during migration.
2. **Physical servers block agentless migration.** The backup and file servers are physical; they need agent-based replication with a replication appliance, and their multi-terabyte volumes make them candidates for Azure Data Box or a storage-first approach (Azure Files, Azure Backup) rather than lift-and-shift.
3. **Over-provisioned low-utilization tier.** Development, test, intranet, print, and domain controller servers run at single-digit CPU; performance-based right-sizing will shrink them substantially, which is a saving in the business case and an argument for retiring some entirely.

### Bonus: AI inventory-export import

1. Start discovery → **Using file import** → the inventory exports (ServiceNow, Dynatrace, Ansible and others) option.
2. Upload `templates/inventory/contoso-servicenow.csv`. Optionally add a context file explaining that `ram` is in GB and `virtual=false` means physical.
3. Review the AI proposal. Typical corrections: RAM unit, the `virtual` boolean → Server type, `u_application` → application grouping. Confirm, then save. Each saved import **adds** to the project inventory; if you also imported the template CSV, servers with the same name are updated rather than duplicated.

## Success criteria

- ✅ 50 servers on the Import based tab, no failed rows
- ✅ End-of-support and physical servers identified by name
- ✅ At least five application groups and Environment tags on every server
- ✅ Three written, evidence-backed risk findings
- ✅ One-sentence justification for file import today and the appliance in the engagement
