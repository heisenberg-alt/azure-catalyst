# 2. Make the CFO Say Yes — Build the Business Case

[Previous Challenge](challenge-01.md) - **[Home](../Readme.md)** - [Next Challenge](challenge-03.md)

**Suggested duration:** 45 minutes

## Goal

Turn the inventory into money. Build a multi-strategy business case in Azure Catalyst, understand what drives the savings, and deliver a three-minute pitch that a finance leader would accept.

## Scenario

Contoso's CFO has seen cloud business cases before and distrusts them. They want to see on-premises cost versus Azure cost side by side, how the cash flow changes year over year, what happens if Contoso simply lifts and shifts versus modernizing to platform services, and exactly how much of the saving depends on licensing benefits.

## Actions

* In your Catalyst project, **build a business case** for the imported servers. Choose a **multi-strategy** business case so that you can compare rehost (Azure VMs) against PaaS modernization and a recommended mix. Set the target location and currency to match Contoso (pick a region you will reuse in Challenge 4).
* While it generates, read [business case concepts](https://learn.microsoft.com/azure/migrate/concepts-business-case-calculation) and list the on-premises cost components Catalyst models.
* Open the completed business case and record:
  * total cost of ownership on-premises versus Azure,
  * year-over-year cash flow and the point at which Azure becomes cheaper,
  * the **savings drivers** (right-sizing, Azure Hybrid Benefit, retired datacenter and licensing cost),
  * how the utilization insights classify Contoso's servers.
* Toggle **Azure Hybrid Benefit** assumptions (or compare with and without) and quantify how much of the saving depends on it.
* Compare the strategies and decide which one you would recommend to the CFO and why. Use the Catalyst agent to challenge your reasoning: ask it which strategy gives the best return and what business value exists beyond cost savings.
* Prepare a **three-slide, three-minute pitch**: the number, the drivers, the recommendation. Deliver it to a coach playing the CFO.

## Success criteria

* A multi-strategy business case exists in your project and you can navigate its sections.
* You can state the headline saving, the payback point, and the top three savings drivers.
* You can quantify the Azure Hybrid Benefit dependency.
* You have delivered a recommendation and defended it against at least one CFO objection (for example, "what if we modernize nothing?").

> Need the detailed, step-by-step walkthrough? See the [Challenge 2 Solution](../walkthrough/challenge-02/solution-02.md).

## Learning resources

* [Business case overview](https://learn.microsoft.com/azure/migrate/concepts-business-case-calculation)
* [Azure Hybrid Benefit](https://azure.microsoft.com/pricing/hybrid-benefit/)
* [Azure Catalyst agent: business case and ROI prompts](https://learn.microsoft.com/azure/migrate/azure-copilot-migration-agent#migration-sample-prompts)
