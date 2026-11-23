# Azure Catalyst fundamentals

**[Home](../Readme.md)** - [Environment setup](environment-setup.md)

Read this before Challenge 1. It takes about 15 minutes.

## What Azure Catalyst is

**Azure Catalyst is the November 2026 name for Azure Migrate.** It is a free Azure service that helps you **decide on, plan, and execute** migration and modernization to Azure. The rename signals a broader scope: intelligent, agent-powered modernization across infrastructure, applications, and data. Existing Azure Migrate projects, appliances, and workflows are unaffected, and during the transition you will still see "Azure Migrate" in parts of the portal and documentation.

## The mental model: discover → decide → plan → execute

| Phase | Question it answers | Catalyst capability |
|---|---|---|
| **Discover** | What do we have? | Appliance, Collector, CSV template, RVTools XLSX, AI inventory-export import; software inventory; dependency analysis |
| **Decide** | Is it worth moving, and how? | **Business case**: on-prem vs Azure TCO, year-over-year cash flow, CapEx→OpEx, multi-strategy comparison (IaaS vs PaaS vs mixed), Azure Hybrid Benefit |
| **Plan** | Will it work, and what does it cost? | **Assessments** per target (Azure VM, AVS, Azure SQL, App Service, AKS): readiness, blockers, right-sizing, monthly cost; application grouping |
| **Execute** | How do we move with minimal downtime? | **Wave migrations** (grouped, sequenced) or **direct server migration**; agentless/agent-based replication; test migration; cutover; Confidential VM targets |

## Discovery methods compared

| Method | Fidelity | Can migrate afterwards? | Use when |
|---|---|---|---|
| **Appliance** (recommended) | Continuous config + performance, software inventory, dependencies | Yes | Real engagements |
| **Collector** | Point-in-time snapshot, no continuous connectivity | Via appliance later | Air-gapped or restricted networks |
| **CSV template** | What you type; up to 20,000 servers | **No** (assess and business case only) | Quick start, labs, no-credential environments |
| **RVTools XLSX** (preview) | VMware inventory export | No | Pre-appliance VMware quick assessment |
| **AI inventory-export import** (preview) | CMDB / ServiceNow / Dynatrace / Ansible exports as-is; AI maps columns; you review before saving; servers, databases, web apps | No | Inventory already lives in other tools |

This MicroHack uses the **CSV template** path so that no on-premises environment is required. Everything you learn transfers directly to appliance-based projects; the only thing you cannot do with imported servers is replicate them.

## The Azure Catalyst agent

The **Azure Catalyst agent** (formerly Azure Copilot Migration Agent, in preview) is a conversational planning assistant available in two places: **Azure Copilot → New chat → Catalyst agent**, and inside a Catalyst project via **View summary**. It reasons over your project's inventory, assessments, and business cases and can:

1. Explore and enrich inventory in natural language ("show workloads on end-of-support operating systems").
2. Group workloads into applications and classify criticality and complexity (preview).
3. Summarize and compare business case strategies and explain savings drivers (preview).
4. Interpret assessments, evaluate the **6R strategies** (rehost, replatform, refactor, rearchitect, retire, retain) against your goals, and explain sizing and cost rationale.
5. Propose a **wave plan** with grouping and sequencing rationale, and summarize execution status (preview).
6. Generate an **Azure landing zone** configuration from your region, compliance, and connectivity requirements, with downloadable templates such as Terraform.

Two boundaries to remember: the agent **plans but does not execute**, so replication and cutover always happen in the Catalyst portal, and full end-to-end agent support is **VMware-first**, with task-level help for Hyper-V and physical servers.

## Roles and permissions

- Creating a project needs **Contributor or Owner** on the subscription **and** permission to **register Microsoft Entra apps**.
- After creation, the **Azure Migrate built-in roles** govern who can run discovery, assessments, and migrations.
- Agent access is controlled by tenant administrators through Azure Copilot settings.

## Vocabulary

- **Project**: the container for discovery data, assessments, business cases, and migration state. Created in a *geography* that determines metadata residency.
- **Business case**: the financial comparison. Multi-strategy variants compare rehost, PaaS modernization, and a recommended mix.
- **Assessment**: a readiness, sizing, and cost report for a set of servers against one Azure target.
- **Application group**: servers tagged as belonging to one application, derived manually or from dependency analysis.
- **Wave**: a set of applications or servers migrated together; waves are sequenced by dependency, risk, and business priority.

## Further reading

- [What is Azure Catalyst?](https://learn.microsoft.com/azure/migrate/migrate-services-overview)
- [Discovery methods](https://learn.microsoft.com/azure/migrate/discovery-methods-modes)
- [Azure Catalyst agent](https://learn.microsoft.com/azure/migrate/azure-copilot-migration-agent)
- [Business case concepts](https://learn.microsoft.com/azure/migrate/concepts-business-case-calculation)
- [Wave migrations](https://learn.microsoft.com/azure/migrate/wave-migrations-overview)
- [What's new](https://learn.microsoft.com/azure/migrate/whats-new)
