# 5. Commit the Plan — Migration Waves

[Previous Challenge](challenge-04.md) - **[Home](../Readme.md)** - [Next Challenge](finish.md)

**Suggested duration:** 30 minutes

## Goal

Turn analysis into an execution plan. Generate a wave plan with the Catalyst agent, review and adjust it in the portal, commit it, and defend the sequencing to a steering committee.

## Scenario

The steering committee wants a dated plan, not a strategy. Which applications move first, which last, and why? What has to be true before wave one can start? Contoso cannot migrate the ERP and the analytics platform in the same window, the domain controller must be in place before anything that authenticates against it, and the development servers are the obvious guinea pigs.

## Actions

* In the Catalyst agent, ask it to **generate a wave plan** for your assessment. Ask how the applications were grouped and sequenced, and which dependencies, risks, and other factors influenced the order.
* Open the proposed plan in the **portal wave planning** experience. Review each wave: membership, sequencing, and any prerequisites it lists.
* **Adjust the plan** to honor Contoso's constraints: development first, infrastructure (domain controller, file services) before dependents, ERP and analytics in separate waves, the end-of-support servers scheduled with their OS remediation. Record every change you made and why.
* **Commit** the wave plan. Note where wave planning ends and execution begins: migration method selection, replication prerequisites, and tracking happen after commitment.
* Ask the agent about execution: which migration method it would use for the VMware servers, what the prerequisites for enabling replication are, and how you would know a server is ready to cut over. You cannot replicate imported servers, so this is conceptual; map the answers onto what you would do with an appliance-based project.
* Prepare a **five-minute steering committee briefing**: the waves, the sequencing rationale, the prerequisites for wave one, and the risks you are carrying.

## Success criteria

* A committed wave plan exists in your project with at least three waves.
* Every deviation from the agent's proposal is documented with a reason.
* You can state the prerequisites for wave one and the migration method you would use.
* You have delivered the briefing and answered at least one challenge from the committee (for example, "why is ERP not in wave one if it saves the most money?").

> Need the detailed, step-by-step walkthrough? See the [Challenge 5 Solution](../walkthrough/challenge-05/solution-05.md).

## Learning resources

* [Wave migrations overview](https://learn.microsoft.com/azure/migrate/wave-migrations-overview)
* [Wave planning overview](https://learn.microsoft.com/azure/migrate/wave-plan-overview)
* [Configure a wave plan](https://learn.microsoft.com/azure/migrate/how-to-configure-wave-plan)
* [Server migration overview](https://learn.microsoft.com/azure/migrate/server-migrate-overview)
* [Azure Catalyst agent: wave planning prompts](https://learn.microsoft.com/azure/migrate/azure-copilot-migration-agent#migration-sample-prompts)
