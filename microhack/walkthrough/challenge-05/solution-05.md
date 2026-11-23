# Commit the Plan — Migration Waves

[Previous Challenge Solution](../challenge-04/solution-04.md) - **[Home](../../Readme.md)** - [Finish](../../challenges/finish.md)

**Duration:** 30 minutes

## Goal

Generate a wave plan with the agent, adjust it in the portal to Contoso's constraints, commit it, and brief the steering committee.

> ⚠️ Wave planning via the agent is **preview**. If generation fails or produces an unusable plan, build the waves manually in the portal wave planning experience; the learning objective is the sequencing rationale, not the button.

## Actions

### Generate the plan

In the Catalyst agent with the project selected:

1. `What is a wave plan?`
2. `Generate a wave plan for this assessment.` (name the Azure VM assessment if asked)
3. `How are applications grouped and sequenced?`

Expect grouping by application with sequencing influenced by dependencies (where known), readiness, criticality, and size. With imported data the agent lacks network dependencies, so expect it to lean on tags, criticality, and readiness. That is exactly why Challenge 1's enrichment mattered.

### Review in the portal

1. Open the proposed plan in the project's **wave planning** area (see [Configure a wave plan](https://learn.microsoft.com/azure/migrate/how-to-configure-wave-plan)).
2. For each wave, check: membership, order, and listed prerequisites.

### Adjust to Contoso's constraints (model plan)

| Wave | Content | Why |
|---|---|---|
| **0 – Foundation** | Landing zone deployment; domain controllers (`contoso-infra-dc-*`) extended to Azure; connectivity | Everything that authenticates needs identity in Azure first |
| **1 – Pilot** | Development and test servers (`contoso-dev-*`, `contoso-test-*`) | Low risk, idle, validates the runbook; auto-shutdown saves cost immediately |
| **2 – Low-criticality production** | Intranet, print replacement, file services to Azure Files, backup to Azure Backup | Low criticality; replaces physical servers with platform services |
| **3 – Digital platform** | Linux API and web (`contoso-lnx-api/web-*`), Webstore web and app tiers, Webstore SQL | Customer-facing but modern OS; RHEL 7 remediation scheduled inside this wave |
| **4 – HR with remediation** | HR app and SQL on 2012 R2 | OS upgrade or ESU inside the wave; low criticality, high exposure |
| **5 – ERP** | ERP app and SQL | Highest risk and utilization; moves alone in its own window |
| **6 – Analytics and SAP** | BI app and SQL; SAP | Separate from ERP per constraint; SAP often needs its own runbook |

Document every change from the agent's proposal with a reason, for example: *"Moved BI out of wave 5 because the steering committee forbids ERP and analytics in the same window."*

### Commit

Select **Commit** on the plan. Note the documented boundary: wave planning **ends at commitment**; migration method selection, replication prerequisites, and execution tracking are separate activities performed per wave in the portal.

### Execution questions (conceptual with imported data)

- `Which migration method should I use?` Expect: **agentless** replication for VMware (same appliance as discovery), **provider-based** for Hyper-V, **agent-based with a replication appliance** for physical servers.
- `What are the prerequisites for enabling replication?` Expect: appliance or replication appliance deployed and registered, target resource group, VNet and subnet, storage/cache account, permissions, and for agentless VMware a snapshot-capable vCenter account.
- `How do I know when my server is ready for migration?` Expect: initial replication complete, delta replication healthy, a successful **test migration** into an isolated VNet, and application validation.
- `Replication is taking longer than expected. Help me identify what's slowing it down.` Expect: bandwidth, churn, snapshot and datastore performance, and appliance scaling guidance.

Remind participants: **imported servers cannot be replicated**. In the engagement, the appliance replaces the imported records and the committed waves drive **Server replication** and **Jobs/Events** tracking in the project.

### Steering committee briefing (model structure, five minutes)

1. The seven waves and their dates on a twelve-month line.
2. Sequencing rationale: identity first, risk ascending, ERP isolated, analytics separate.
3. Wave 1 prerequisites: landing zone deployed, DCs in Azure, appliance discovery replacing imported data, replication prerequisites met.
4. Risks carried: Hybrid Benefit dependency, physical storage volume, 2012 R2 remediation effort, agent features in preview.

Typical challenge and answer: *"Why is ERP not in wave one if it saves the most money?"* Because the saving is realized whenever ERP moves, but the risk of moving it before the runbook is proven, before identity is in place, and before the team has migration experience is unacceptable for the system of record.

## Success criteria

- ✅ Committed wave plan with at least three waves
- ✅ Deviations from the agent's proposal documented with reasons
- ✅ Wave 1 prerequisites and migration method stated
- ✅ Briefing delivered and one challenge answered
