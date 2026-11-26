# Migration planning with Azure Catalyst

- [**MicroHack introduction**](#microhack-introduction)
- [**MicroHack context**](#microhack-context)
- [**Objectives**](#objectives)
- [**Environment setup**](#environment-setup)
- [**MicroHack challenges**](#microhack-challenges)

# MicroHack introduction

This MicroHack guides you through the full **decide → plan → execute** lifecycle of a datacenter migration using **Azure Catalyst** (formerly Azure Migrate) and the **Azure Catalyst agent** in Azure Copilot. You take a fictional retailer from an unknown server estate to a committed, defensible migration wave plan and a deployable landing zone, without touching a single on-premises server.

The lab builds up progressively: you discover an estate from inventory exports, build a CFO-ready business case, assess Azure readiness and right-sizing, then hand the whole project to the Catalyst agent to compare strategies, generate a landing zone, and propose migration waves.

# MicroHack context

Most migration programs stall before they start: nobody has a trustworthy inventory, the business case lives in a spreadsheet nobody believes, and planning happens in slide decks disconnected from the real estate. Azure Catalyst is Microsoft's free, unified service that discovers workloads, quantifies the business case, assesses readiness, and executes migrations in coordinated waves. The Catalyst agent adds a conversational layer that interprets all of that data and produces planning artifacts on demand.

Across the challenges you work with **Contoso Retail**, a fictional company with roughly 50 servers across web, application, database, ERP, analytics, and infrastructure tiers, several of them on end-of-support operating systems, and a board mandate to exit the datacenter within twelve months.

# Objectives

After completing this MicroHack you will:

- Understand the Azure Catalyst discovery methods (appliance, collector, CSV template, RVTools, AI inventory import) and when to use each.
- Be able to import an inventory, enrich it with business context, and identify risk such as end-of-support operating systems.
- Know how to build and interpret a multi-strategy **business case**, including Azure Hybrid Benefit and CapEx-to-OpEx effects.
- Be able to create **assessments** for multiple Azure targets and explain readiness blockers, right-sizing, and cost.
- Know how to drive the **Azure Catalyst agent** to analyze inventory, compare 6R strategies, and generate a **landing zone** template.
- Be able to generate, review, and commit a **wave plan** and explain the sequencing rationale.

# Environment setup

## General prerequisites

This MicroHack has a few but important prerequisites. Several of them involve tenant administrators, so start **at least one week** before the event.

- An **Azure subscription** where you have **Contributor or Owner** rights, plus permission to **register Microsoft Entra applications**. Creating an Azure Catalyst project registers an app; if app registration is restricted, an admin must pre-create the project.
- **Azure Copilot enabled for the tenant**, with access to the **Azure Catalyst agent**. Administrators control agent access; if the agent does not appear when you start a new Copilot chat, it has not been enabled.
- A modern browser. Everything in this MicroHack runs in the Azure portal; no local tooling is required.
- Optional, for the lab automation scripts: **Azure CLI**, **PowerShell 7**, and **Python 3**.

Azure Catalyst itself is a **free service**. The only Azure cost in this lab is negligible storage for project metadata.

Complete the [environment setup guide](docs/environment-setup.md) before starting the challenges. It covers:

- verifying subscription roles and Entra app-registration permission,
- verifying that the Azure Catalyst agent is visible in Azure Copilot,
- creating the Azure Catalyst project (portal or script),
- obtaining the Contoso inventory dataset, and
- troubleshooting access, agent visibility, and import errors.

> 📖 New to Azure Catalyst? Read [docs/00-fundamentals.md](docs/00-fundamentals.md) first (~15 min). It gives you the mental model: *discover → decide → plan → execute*, and where the Catalyst agent fits.

> 🧪 A live demo environment deployed from this kit, including the **GitHub Copilot modernization code insights** flow, is documented in [docs/live-demo-environment.md](docs/live-demo-environment.md).

# MicroHack challenges

## Challenges

* [Challenge 1 - Know the Estate: Import and Enrich the Inventory](challenges/challenge-01.md)  **<- Start here**
* [Challenge 2 - Make the CFO Say Yes: Build the Business Case](challenges/challenge-02.md)
* [Challenge 3 - Prove It Will Work: Assess Readiness and Right-Size](challenges/challenge-03.md)
* [Challenge 4 - Plan with the Catalyst Agent: Strategy and Landing Zone](challenges/challenge-04.md)
* [Challenge 5 - Commit the Plan: Migration Waves](challenges/challenge-05.md)
* [Finish](challenges/finish.md)

## Solutions - Spoilerwarning

* [Solution 1 - Know the Estate](./walkthrough/challenge-01/solution-01.md)
* [Solution 2 - Make the CFO Say Yes](./walkthrough/challenge-02/solution-02.md)
* [Solution 3 - Prove It Will Work](./walkthrough/challenge-03/solution-03.md)
* [Solution 4 - Plan with the Catalyst Agent](./walkthrough/challenge-04/solution-04.md)
* [Solution 5 - Commit the Plan](./walkthrough/challenge-05/solution-05.md)

## Duration

Half day, about 4.5 hours including a 20-minute kickoff and a 15-minute wrap-up. Suggested timings are in each challenge.

## Related MicroHack

Azure Catalyst covers the **infrastructure and planning** half of migration. For the **code modernization** half, continue with [App modernization with GitHub Copilot](https://github.com/microsoft/MicroHack/tree/main/03-Azure/01-01-App%20Innovation/03_GHCPAppModernization), which takes the applications Catalyst identifies as modernization candidates and upgrades and deploys them.
