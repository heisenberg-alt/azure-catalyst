# Prove It Will Work — Assess Readiness and Right-Size

[Previous Challenge Solution](../challenge-02/solution-02.md) - **[Home](../../Readme.md)** - [Next Challenge Solution](../challenge-04/solution-04.md)

**Duration:** 45 minutes

## Goal

Create two assessments against different Azure targets, understand readiness and sizing, and produce a readiness report that names every blocker.

## Actions

### Azure VM assessment

1. In the project, select **Assess** (or **Create assessment** from the Discovery and assessment tool) and choose **Azure VM** as the target.
2. Assessment settings:
   - **Target location**: same region as the business case.
   - **Sizing criterion**: **Performance-based**. With imported data the CPU, memory, and disk values from the CSV are used directly; there is no performance history or percentile to choose.
   - **Comfort factor**: leave the default (1.3) for the first run.
   - **Pricing**: pay-as-you-go, with **Azure Hybrid Benefit** on for Windows to match the business case.
3. **Select servers**: create a group `contoso-all` containing all imported servers, or reuse the application groups from Challenge 1 and assess them separately.
4. Name it `contoso-vm-perf` and create. Wait for completion, then open it.

### Second target: Azure VMware Solution

1. Create another assessment with target **Azure VMware Solution**.
2. Scope it to the **VMware-hosted** servers (filter on hypervisor = VMware; exclude Hyper-V and physical).
3. For imported servers the AVS assessment uses CPU utilization, memory utilization, and **Storage in use (GB)** for node sizing. Name it `contoso-avs`.

### Read the Azure VM assessment

1. **Readiness**: expect most servers **Ready**. Watch for:
   - **Ready with conditions / Not ready**: Windows Server 2012 R2 servers (out of support; Azure requires an upgrade or ESU), Red Hat Enterprise Linux 7 (out of mainstream support), BIOS-boot servers with large disks, and any disk larger than supported limits (the 4 TB file and backup volumes are at the edge of standard disk sizes).
   - Physical servers assess fine for VM sizing but remember they cannot be migrated agentlessly.
2. **Sizing**: open the server list and sort by recommended SKU versus current cores. Expect the **most downsized** to be dev, test, print, and domain controllers (single-digit CPU) and the **least downsized or upsized** to be ERP SQL, BI, and SAP (high utilization with a 1.3 comfort factor).
3. **Cost**: record monthly compute and storage. Storage will be a visible share because of the file and backup servers.

### Sizing comparison

Create `contoso-vm-asonprem` with **sizing criterion = As on-premises**. Compare the monthly cost with `contoso-vm-perf`. Model explanation: as-on-premises maps allocated cores and memory one to one, so idle servers get large SKUs; performance-based applies measured utilization times the comfort factor, so the under-utilized half of Contoso's estate shrinks. The difference is the right-sizing saving that the business case counted.

### Compare targets

- **AVS favors**: fast datacenter exit with minimal change for the VMware estate, especially the ERP, SAP, and HR servers where OS and application changes are risky; it also sidesteps the per-server readiness blockers because the guest OS does not need to be Azure-certified.
- **Azure VMs favor**: cost for right-sized, low-utilization workloads, and anything you intend to modernize later; AVS node pricing is coarse (whole nodes) and Contoso's estate may not fill nodes efficiently.
- **Azure SQL (if assessed)**: webstore, intranet, and BI databases are candidates for Azure SQL Managed Instance or Database; HR and ERP SQL may have feature or version blockers.

### Cross-check with the agent

- `What is the readiness of my workloads for migrating to Azure VMs?`
- `Show me the top five insights from this assessment.`
- `List the not ready servers and their blockers.`
- `Which servers were downsized the most in the recommendation?`
- `Tell me about the readiness of server contoso-hr-sql-01.contoso.local.`

The agent typically adds a **remediation narrative** (upgrade path, ESU option, alternative target) that the portal lists only as a code or short reason.

### Readiness report (one page, model layout)

| Server | Readiness | Blocker | Remediation |
|---|---|---|---|
| contoso-hr-app-0x, contoso-hr-sql-01 | Conditional / Not ready | Windows Server 2012 R2 end of support | In-place upgrade to 2019/2022 before migration, or migrate with ESU and upgrade post-migration |
| contoso-lnx-api-0x on RHEL 7 | Conditional | RHEL 7 end of maintenance | Upgrade to RHEL 8/9; consider Azure Marketplace RHEL images with pay-as-you-go |
| contoso-infra-file/backup | Ready, physical | Agent-based migration only; very large disks | Replication appliance, or replace with Azure Files / Azure Backup; consider Data Box for seeding |
| Others | Ready | — | — |

## Success criteria

- ✅ `contoso-vm-perf` and `contoso-avs` (or Azure SQL) completed
- ✅ Every not-ready or conditional server listed with blocker and remediation
- ✅ Performance-based versus as-on-premises difference explained with numbers
- ✅ One-page readiness report written
