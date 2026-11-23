# Make the CFO Say Yes — Build the Business Case

[Previous Challenge Solution](../challenge-01/solution-01.md) - **[Home](../../Readme.md)** - [Next Challenge Solution](../challenge-03/solution-03.md)

**Duration:** 45 minutes

## Goal

Build a multi-strategy business case over the imported estate, understand its structure and its savings drivers, and deliver a finance-grade recommendation.

## Actions

### Build the business case

1. In the project, select **Build business case** (under **Decide** on the overview, or from the Discovery and assessment tool).
2. Name it `contoso-bc-multistrategy`. Choose the **multi-strategy** option so the case compares **Azure recommended approach**, **migrate to Azure IaaS**, and **modernize to Azure PaaS**.
3. Target location: pick the region you will use in Challenge 4 (for example West Europe). Currency and discount: leave defaults unless your coach specifies.
4. Scope: all discovered servers (the imported ones).
5. Select **Build**. Generation takes several minutes. Use the time for the reading step below.

### While it generates

Read [business case concepts](https://learn.microsoft.com/azure/migrate/concepts-business-case-calculation). On-premises cost components modelled include: server hardware (depreciation), software licensing (Windows Server, SQL Server), virtualization software, storage, network, security, facilities (power, cooling, floor space), and labor. Azure side: compute (with right-sizing), storage, network, licensing (with or without Azure Hybrid Benefit), management and security services.

Because Contoso's servers were **imported from CSV**, note two documented limits: performance-history duration settings do not apply, and servers with no utilization data would be classed as *Unknown* and sized as-is. The bundled dataset includes utilization, so Contoso's servers should be classified normally. Servers without a hypervisor value (the physical ones) are *Not applicable* in the virtualization distribution.

### Read the result

1. Open the business case. The overview shows **total cost of ownership** on-premises versus Azure over the horizon and the headline **savings**.
2. **Cash flow** view: find the year in which cumulative Azure spend drops below on-premises. Record it.
3. **Savings drivers**: expect right-sizing (idle dev/test/infra), Azure Hybrid Benefit on Windows and SQL licenses, decommissioned datacenter facilities, and avoided hardware refresh.
4. **Utilization insights**: Contoso's estate should show a large block of under-utilized servers (dev, test, intranet, print, DCs), a medium block (web, app), and a small high-utilization block (SQL, BI, SAP, ERP).
5. **Strategy comparison**: the PaaS strategy typically shows the highest long-run saving but the highest migration effort; IaaS the fastest; the recommended mix moves PaaS-eligible web and SQL workloads to App Service and Azure SQL while rehosting the rest.

### Azure Hybrid Benefit sensitivity

Open the business case **assumptions / settings** and switch Azure Hybrid Benefit off (or build a second case `contoso-bc-noahb` with it off). Record the difference. Model answer: a material share of the Windows and SQL saving depends on reusing existing licenses with Software Assurance; if Contoso does not have Software Assurance, the recommendation must either budget for it or shift SQL workloads to Azure SQL where licensing is included in vCore pricing.

### Use the agent as a sparring partner

In the Catalyst agent (project selected):

- `Summarize my business case.`
- `Compare the migration strategies in my business case side by side.`
- `Which strategy provides the best return on investment?`
- `What are the biggest drivers of savings in this business case?`
- `How does Azure Hybrid Benefit affect my Azure costs?`
- `What business value will I gain beyond cost savings?` (expect the **Azure value uplift** narrative: productivity, resiliency, agility)

### The pitch (model structure)

1. **The number**: TCO on-premises vs Azure over the horizon, headline saving, payback year.
2. **The drivers**: right-sizing of the under-utilized half of the estate, Azure Hybrid Benefit, avoided hardware refresh and facilities.
3. **The recommendation**: the recommended mix; rehost ERP, SAP, and HR now (with OS remediation for HR), modernize webstore and intranet web tiers to App Service and their databases to Azure SQL in a second phase, retire or consolidate print, test, and part of dev.

Typical CFO objections and answers:

- *"What if we modernize nothing?"* Show the IaaS strategy: still positive, lower saving, fastest exit; modernization is upside, not a precondition.
- *"How much of this is license accounting?"* Show the Hybrid Benefit sensitivity you recorded.
- *"These are estimates from a spreadsheet import."* Agree, and explain the appliance deployment that will replace imported data with measured performance before the final investment decision.

## Success criteria

- ✅ Multi-strategy business case completed in the project
- ✅ Headline saving, payback point, and top three drivers recorded
- ✅ Azure Hybrid Benefit dependency quantified
- ✅ Pitch delivered and one objection answered
