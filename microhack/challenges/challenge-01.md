# 1. Know the Estate — Import and Enrich the Inventory

**[Home](../Readme.md)** - [Next Challenge](challenge-02.md)

**Suggested duration:** 45 minutes

## Goal

Get Contoso Retail's server estate into your Azure Catalyst project without deploying anything on-premises, then turn a flat list of servers into an inventory with business meaning: environments, applications, and risk.

> ⚙️ Complete the [environment setup](../docs/environment-setup.md) first. You need a Catalyst project, the Catalyst agent visible in Azure Copilot, and the Contoso dataset.

## Scenario

Contoso's infrastructure team has handed you a CMDB export of about 50 servers. Nobody can say with confidence which servers belong to which application, which ones are production, or how many are running operating systems that are already out of support. The board wants a datacenter exit in twelve months and the CIO wants the first facts within the hour.

## Actions

* Review the **discovery methods** in [docs/00-fundamentals.md](../docs/00-fundamentals.md) and decide, in one sentence, why file import is the right choice for Contoso *today* and what you would deploy in a real engagement.
* In your Catalyst project, start discovery **using file import** and upload `templates/inventory/contoso-50.csv`. Resolve any errors; warnings are acceptable but note what they are.
* Verify the servers appear under discovered servers on the **import based** tab, and confirm the count matches the file.
* Explore the inventory. Using portal filters or the Catalyst agent, answer:
  * How many servers run an **end-of-support** Windows Server version, and which ones?
  * How many servers are **physical** versus virtual?
  * Which servers have the **highest CPU utilization**, and which are nearly idle?
* **Enrich the inventory.** Tag servers with an `Environment` (Production, Development, Test) and group them into **applications** using the naming convention in the dataset. Aim for at least five applications with correct membership.
* Write down three **risk findings** a CIO would want to hear, each backed by a specific server or group.
* **Bonus:** import the ServiceNow-style export (`contoso-servicenow.csv`, generated per the setup guide) through the **AI inventory-export import** (preview). Review the AI-generated proposal before saving and note one mapping you had to correct or confirm.

## Success criteria

* Your project shows the imported servers with the expected count and no failed rows.
* You can list the end-of-support servers and the physical servers by name.
* At least five application groups exist with correct membership, and every server has an `Environment` tag.
* You have three written risk findings with supporting evidence from the inventory.
* You can explain when you would use the appliance, the collector, or an import.

> Need the detailed, step-by-step walkthrough? See the [Challenge 1 Solution](../walkthrough/challenge-01/solution-01.md).

## Learning resources

* [Discovery methods in Azure Catalyst](https://learn.microsoft.com/azure/migrate/discovery-methods-modes)
* [Tutorial: build a business case or assess servers using an imported CSV](https://learn.microsoft.com/azure/migrate/tutorial-discover-import)
* [Discover servers and workloads by importing inventory exports (preview)](https://learn.microsoft.com/azure/migrate/how-to-import-inventory-exports-file-import)
* [Azure Catalyst agent: inventory analysis prompts](https://learn.microsoft.com/azure/migrate/azure-copilot-migration-agent#migration-sample-prompts)
