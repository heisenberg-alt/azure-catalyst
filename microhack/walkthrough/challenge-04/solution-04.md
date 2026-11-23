# Plan with the Catalyst Agent — Strategy and Landing Zone

[Previous Challenge Solution](../challenge-03/solution-03.md) - **[Home](../../Readme.md)** - [Next Challenge Solution](../challenge-05/solution-05.md)

**Duration:** 45 minutes

## Goal

Drive the Azure Catalyst agent end to end over the project data: inventory, strategy per application, readiness cross-check, and landing zone generation.

> ⚠️ The agent is in **preview**. Responses vary between runs and tenants. Coach by outcome (did the participant get a reasoned recommendation and a template?), not by exact wording.

## Actions

### Open the agent against the project

1. Azure portal → **Copilot** → **New chat** → **Catalyst agent**.
2. Select your existing project when prompted.
3. Prompt: `Summarize my project: inventory, business case, and assessments.` The agent should reflect the 50 servers, the multi-strategy business case, and the two assessments. If it cannot see them, confirm you selected the right project, and that assessments finished.

Alternative entry point: in the Catalyst service, **All projects** → your project → **View summary**, then chat from there.

### Inventory and applications

- `Show all applications discovered in my data center.`
- `Show applications with high criticality.`
- `Show workloads that are running end-of-support operating systems.`
- `List workloads tagged as Environment: Production.`

Compare with Challenge 1. With imported data the agent's application discovery relies on names and metadata rather than network dependencies; expect it to say so or to show **low confidence scores** (`Show applications with low confidence scores.`). Good discussion point: what the appliance would add.

### Strategy per application

Give the agent Contoso's goals first, then ask per application:

```text
Contoso's goals: exit the datacenter within 12 months, minimize risk for the ERP,
modernize customer-facing web where it is cheap to do so, and reduce cost.
For the Webstore application, compare the migration paths and recommend one of the
6R strategies with your reasoning.
```

Repeat for ERP and HR (and BI or the Linux platform if time allows). Model recommendations:

| Application | Likely recommendation | Reasoning to look for |
|---|---|---|
| Webstore | **Replatform**: web tier to App Service, SQL to Azure SQL; or rehost first then replatform | Customer-facing, modern Windows versions, cost benefit from PaaS, low blocker count |
| ERP | **Rehost** to Azure VMs (or AVS if a VMware estate exit is the priority) | Risk minimization, high utilization, large SQL; modernization later |
| HR | **Rehost with remediation** or **retire/replace** | Windows Server 2012 R2 end of support; low criticality; consider SaaS replacement |
| Dev/Test | **Rehost right-sized** or **retire** | Idle utilization; candidates for auto-shutdown or elimination |
| Infra file/print/backup | **Replace** with Azure Files, Universal Print, Azure Backup | Physical servers, large storage, platform services exist |

Ask follow-ups: `Which migration path should I choose?` and `Show me details of all migration paths and help me compare them.`

### Readiness cross-check

- `Show me the readiness breakdown.`
- `List the not ready servers and their blockers.`
- `Which servers were downsized the most in the recommendation?`

Reconcile with the Challenge 3 report. If the agent and the portal differ (for example, on a conditional versus not-ready classification), the portal assessment is the system of record; the agent interprets it.

### Landing zone generation

Documented flow: concept → subscriptions → requirements → recommendation and template.

1. `What is an Azure landing zone?`
2. `Help me set up an Azure landing zone.` The agent asks for subscription details. Provide placeholders if you have none:
   `Here are my subscription IDs: 11111111-1111-1111-1111-111111111111 for management and identity, 22222222-2222-2222-2222-222222222222 for connectivity.`
3. State constraints: `Our workloads are deployed only in the West Europe region. We require hub-and-spoke networking with a third-party firewall for compliance. Separate management and connectivity subscriptions.`
4. `Generate a landing zone based on my region and compliance requirements.`
5. **Download** the template (Terraform is the documented example) and open it.

Reviewing the template, look for and discuss:

- **Management group / subscription structure**: platform (management, identity, connectivity) versus landing zone (corp, online) groups aligned to the Cloud Adoption Framework.
- **Hub network**: hub VNet with a firewall subnet; with a third-party firewall requirement, expect a network virtual appliance placeholder or Azure Firewall with a note to substitute.
- **Policies**: allowed locations (West Europe only), diagnostic settings, denied public IPs or similar guardrails.
- **Monitoring and identity**: Log Analytics workspace, Defender for Cloud, identity subscription for domain controllers (relevant to Contoso's DCs).

Model "one thing I would change": add a **second region for backup and site recovery** even though workloads are single-region, or **replace the generic firewall placeholder** with the specific vendor image and a managed identity for licensing, or **add a dedicated landing zone subscription per application tier** (ERP, Webstore) for blast-radius isolation.

### Prompt log

Keep a table: prompt, response quality (accurate / partial / wrong), note. Eight-plus entries. This is the team's reusable playbook and is a deliverable in the hackathon version of this content.

## Success criteria

- ✅ Project summary obtained from the agent
- ✅ 6R recommendations with reasoning for at least three applications
- ✅ Landing zone template downloaded and its structure explained
- ✅ One justified change to the generated landing zone
- ✅ Prompt log with at least eight rated prompts
