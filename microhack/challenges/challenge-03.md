# 3. Prove It Will Work — Assess Readiness and Right-Size

[Previous Challenge](challenge-02.md) - **[Home](../Readme.md)** - [Next Challenge](challenge-04.md)

**Suggested duration:** 45 minutes

## Goal

Move from "it saves money" to "it will run". Create assessments for at least two Azure targets, find every server that is not ready and why, and understand how Catalyst arrives at its sizing and cost recommendations.

## Scenario

The CFO is convinced; now the architects want proof. Which servers can move to Azure VMs as they are? Which ones have blockers, and what is the fix? Would Contoso's VMware estate be better served by Azure VMware Solution? And is the sizing credible, or has somebody just mapped on-premises cores one to one?

## Actions

* Create an **Azure VM assessment** for all imported servers. Use **performance-based** sizing so that the utilization data in the import drives right-sizing, and pick the same region as your business case.
* Create a second assessment for a different target. Recommended: **Azure VMware Solution** for the VMware-hosted servers. Alternative: an **Azure SQL** assessment if your coach has provided a SQL-enriched dataset.
* Open the Azure VM assessment and record:
  * the **readiness breakdown** (ready, ready with conditions, not ready, unknown),
  * every **not ready** or conditionally ready server with its blocker and remediation,
  * the three servers that were **downsized the most** and the three that were upsized, with the reason,
  * the estimated **monthly compute and storage cost**.
* Switch the sizing criterion to **as on-premises** and compare the cost. Explain the difference in one paragraph.
* Compare the two targets. Which workloads favor AVS (or SQL PaaS) and which favor Azure VMs?
* Use the Catalyst agent to cross-check: ask for the top insights of the assessment, the not-ready servers and blockers, and the most downsized servers. Note any place where the agent's explanation added something the portal did not show.
* Produce a one-page **readiness report** naming every not-ready server and its fix.

## Success criteria

* Two assessments exist for different targets, both completed.
* You can name every not-ready server, its blocker, and a remediation.
* You can explain performance-based versus as-on-premises sizing and the cost difference it made.
* You have a written readiness report.

> Need the detailed, step-by-step walkthrough? See the [Challenge 3 Solution](../walkthrough/challenge-03/solution-03.md).

## Learning resources

* [Assessment overview](https://learn.microsoft.com/azure/migrate/concepts-overview)
* [Tutorial: assess VMware servers for Azure VMware Solution](https://learn.microsoft.com/azure/migrate/tutorial-assess-vmware-azure-vmware-solution)
* [Azure Catalyst agent: readiness interpretation prompts](https://learn.microsoft.com/azure/migrate/azure-copilot-migration-agent#migration-sample-prompts)
