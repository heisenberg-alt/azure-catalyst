# 4. Plan with the Catalyst Agent — Strategy and Landing Zone

[Previous Challenge](challenge-03.md) - **[Home](../Readme.md)** - [Next Challenge](challenge-05.md)

**Suggested duration:** 45 minutes

## Goal

Use the **Azure Catalyst agent** as your planning analyst. Have it interpret everything you built in Challenges 1 to 3, recommend a migration strategy per application, and generate a landing zone configuration you could actually deploy.

## Scenario

Contoso's architecture board meets tomorrow. They want, per application, a recommended 6R strategy with reasoning, and they want to know what the Azure foundation looks like: subscriptions, networking, policy, identity. Contoso operates only in one region, requires a third-party firewall for compliance, and wants hub-and-spoke connectivity.

## Actions

* Open **Azure Copilot → New chat → Catalyst agent** and select your project. Confirm it can see your inventory, business case, and assessments by asking it to summarize the project.
* **Inventory and applications.** Ask the agent to summarize the discovered applications, show those with high criticality, and list workloads on end-of-support operating systems. Compare with your Challenge 1 answers.
* **Strategy.** For at least three applications, ask the agent to compare migration paths and recommend one of the 6R strategies, given Contoso's goals: datacenter exit in twelve months, minimize risk for the ERP, modernize customer-facing web where cheap to do so. Record the recommendation and the agent's reasoning for each.
* **Readiness.** Ask for the readiness breakdown, the not-ready servers and blockers, and the most downsized servers. Note any discrepancy with your Challenge 3 report and decide who is right.
* **Landing zone.** Tell the agent Contoso's constraints (single region, hub-and-spoke, third-party firewall requirement, separate management and connectivity subscriptions) and ask it to generate a landing zone configuration. **Download the generated template** (for example Terraform) and open it.
* Review the template: identify the management group or subscription structure, the hub network and firewall placement, the policies applied, and the monitoring and identity setup. Write down **one thing you would change** and why.
* **Prompt log.** Keep a list of every prompt you used and rate each response: accurate, partially accurate, or wrong. This becomes your team's prompt playbook.

## Success criteria

* The agent has summarized your project and you have per-application strategy recommendations with reasoning for at least three applications.
* You downloaded a landing zone template and can explain its structure.
* You have one concrete, justified change to the generated landing zone.
* You have a prompt log with at least eight rated prompts.

> Need the detailed, step-by-step walkthrough? See the [Challenge 4 Solution](../walkthrough/challenge-04/solution-04.md).

## Learning resources

* [Azure Catalyst agent](https://learn.microsoft.com/azure/migrate/azure-copilot-migration-agent)
* [Plan and analyze VMware migrations using the Catalyst agent](https://learn.microsoft.com/azure/migrate/how-to-plan-analyze-migration-with-agent)
* [Azure Catalyst agent in Azure Copilot](https://learn.microsoft.com/azure/copilot/migration-agent)
* [What is an Azure landing zone?](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/)
* [Cloud Adoption Framework: migration strategies (the R's)](https://learn.microsoft.com/azure/cloud-adoption-framework/adopt/migrate-or-modernize)
