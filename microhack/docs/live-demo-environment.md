# Live demo environment

**[Home](../Readme.md)** - [Environment setup](environment-setup.md)

This page records the live Azure Catalyst demo environment deployed from this kit on 2026-11-26 and the remaining portal steps that complete it, including the **GitHub Copilot modernization code insights** flow.

## What is deployed

| Item | Value |
|---|---|
| Subscription | `ME-MngEnvMCAP420287-sankalgi-1` (`e8da3f1f-d5ec-4a6e-8cca-5cbef3e557db`) |
| Tenant | `22160f2d-f7a0-4f0f-b25e-ce5b8f2b98ab` |
| Resource group | `rg-catalyst-demo` (West Europe) |
| Azure Catalyst project | `catalyst-demo-sankalgi` (deployed from `templates/main.bicep`, provisioning state **Succeeded**) |
| Resource providers | `Microsoft.Migrate` and `Microsoft.OffAzure` registered |
| Portal link | [Open the project](https://portal.azure.com/#@22160f2d-f7a0-4f0f-b25e-ce5b8f2b98ab/resource/subscriptions/e8da3f1f-d5ec-4a6e-8cca-5cbef3e557db/resourceGroups/rg-catalyst-demo/providers/Microsoft.Migrate/migrateProjects/catalyst-demo-sankalgi) |

Redeploy or recreate at any time:

```powershell
./labautomation/deploy-lab.ps1 -SubscriptionId e8da3f1f-d5ec-4a6e-8cca-5cbef3e557db -ParticipantName sankalgi -Location westeurope
```

## Datasets prepared

All files are in `templates/inventory/` and are regenerated deterministically by `labautomation/generate-inventory.py` with `--seed 42`.

| File | Import path | Purpose |
|---|---|---|
| `contoso-50.csv` | **Start discovery → Using file import → Import using CSV** | 50 servers in the official 27-column template. Servers only. |
| `contoso-servicenow.csv` | **Start discovery → Using file import → Inventory exports from ServiceNow, Dynatrace, Ansible, etc.** | Same 50 servers as a CMDB-style export. |
| `contoso-webapps.csv` | Upload **together with** `contoso-servicenow.csv` in the same AI import | 18 web app instances (ASP.NET Core, ASP.NET Framework 4.8, Java Spring Boot on Tomcat) linked to their host servers. This is what makes **web apps** appear in inventory, which is a prerequisite for code insights. |
| `contoso-ai-import.zip` | **Start discovery → Using file import → Inventory exports from ServiceNow, Dynatrace, Ansible, etc.** | The two files above plus `context.txt`, bundled because the upload control accepts one file. **Use this one.** |

> Use **either** the template CSV **or** the AI import for the servers, not both, unless you want to demonstrate that re-imports update servers by name. For the code insights demo the AI import with both files is the recommended path.

## Portal steps to finish the demo

These steps run in the portal. Portal labels are still transitioning from "Azure Migrate" to "Azure Catalyst".

### 1. Import inventory with web apps

1. Open the project and select **Start discovery → Using file import**.
2. Choose **Inventory exports from ServiceNow, Dynatrace, Ansible, etc.**
3. The upload control takes **one file**, so upload the bundle `templates/inventory/contoso-ai-import.zip`. It contains `contoso-servicenow.csv`, `contoso-webapps.csv`, and `context.txt` (the mapping hints below). Azure Catalyst unpacks the ZIP and interprets the files together, which is what links web apps to their host servers. Rebuild the bundle after regenerating the CSVs:

   ```bash
   cd templates/inventory && python -c "import zipfile; z=zipfile.ZipFile('contoso-ai-import.zip','w',zipfile.ZIP_DEFLATED); [z.write(f) for f in ('contoso-servicenow.csv','contoso-webapps.csv','context.txt')]; z.close()"
   ```

   The context file in the bundle tells the AI mapper that the web app rows must be linked to existing servers (matching `name`, `fqdn`, and `ip_address`, which are identical columns in both files), that `virtualization_platform` describes the server rather than a hypervisor host, and what units the numeric columns use. The column headers themselves carry units (`cpu_cores`, `memory_gb`, `storage_used_gb`, `total_disk_gb`).

   **Expected review summary:** about 50 servers (shown as VMware VMs, Hyper-V VMs, and physical servers), 8 IIS and 10 Tomcat web applications, 18 records correlated, no missing CPU, memory, OS, or storage. If you instead see extra "Servers" with no CPU or memory, or "VMware Hosts: 1", the web app rows were not correlated or the platform column was read as a host. Either **Retry with new files** using the current bundle, or use **Review with Copilot** and say: *"The web app rows are not new servers. Link each to the existing server whose name, fqdn, and ip_address match. Remove the VMware host record; virtualization_platform describes the VM itself."*

4. Review the proposal. Check that every web app row shows a host in the **Server** column, that RAM was read as GB, and that physical servers are not virtual. Fix via the review files or **Review with Copilot**.
5. **Save to inventory**. Confirm in **All inventory** that servers = 50 and web apps = 18.

### 2. Business case and assessments

> ℹ️ **Observed in the live project (Nov 2026):** after inventory is saved, the project Overview switches to a staged **Discover → Decide → Plan → Execute** view and the **Decide** stage starts generating artifacts on its own: an `Inventory-Snapshot` (downloadable immediately), an `Estate-BusinessCase`, and an `AzureCatalyst-Briefing`. The banner says this can take up to 4 hours; in practice it is usually much faster. You do **not** have to wait: Discover → **Applications** and **Web apps**, code insights upload, and Plan → **Assessments** all work while Decide is generating. The "Review business case" and "Review assessment" best-practice items light up when the artifacts are ready. You can still create a named multi-strategy business case manually if you want specific settings.


Follow [Challenge 2](../challenges/challenge-02.md) and [Challenge 3](../challenges/challenge-03.md). For the code insights flow also create an **application assessment** (Decide and Plan → Assessments → Create assessment) scoped to the `Contoso WEBSTORE`, `Contoso INTRANET`, and `Contoso LNX` applications so that web apps are evaluated against App Service, Container Apps, and AKS targets.

### 3. Add code insights from GitHub Copilot modernization

Code insights attach a GitHub Copilot modernization or AppCAT code assessment report to each web app, so the assessment can show required code changes, effort, and a refined App Service / AKS / Container Apps recommendation. Three documented routes:

| Route | When | What you need |
|---|---|---|
| **At-scale with the modernize CLI** (recommended) | Many web apps, repos accessible | `modernize` CLI, `gh auth login`, `az login`, **Decide and Plan Expert** role on the project |
| **ZIP upload** | You already have `report.json` files | Reports generated by the GitHub Copilot modernization VS Code extension or AppCAT CLI |
| **GitHub issue request** | You cannot access the code | A GitHub App with Issues read/write installed on a repo |

**At-scale route:**

1. In the project go to **Explore Applications → Applications** (or **Explore inventory → Web apps**), select the web apps, then **Add code insights → GitHub Copilot modernization**.
2. Keep **At scale code assessment with automated report upload** selected and **Download** the configuration JSON.
3. Edit the JSON: in `apps`, map each web app to a repo name; in `repos`, point those names at the sample repositories:
   - ASP.NET web apps (`ContosoWebStore`, `ContosoIntranet`) → `https://github.com/Azure-Samples/PhotoAlbum.git`
   - Java web apps (`ContosoCatalogApi`, `ContosoPhotoAlbum`) → `https://github.com/Azure-Samples/PhotoAlbum-Java.git`
4. Run:

   ```bash
   gh auth login
   az login
   modernize assess --source ./catalyst-config.json
   ```

   Expect `Distribution complete: m/n app(s) distributed`. Reports are pushed into the project automatically.
5. Back in the portal, the **Code changes** column shows **Available**. Existing assessments are marked outdated; select **Recalculate**, then open **View details** to see Issues, Warnings, and Information with remediation guidance and effort estimates (Copilot effort is estimated at about 40% of manual effort).

**ZIP route, ready to use.** `templates/code-insights/contoso-code-insights.zip` contains real reports generated on 2026-11-26 from the [Azure-Samples/PhotoAlbum](https://github.com/Azure-Samples/PhotoAlbum) ASP.NET sample and the [Azure-Samples/PhotoAlbum-Java](https://github.com/Azure-Samples/PhotoAlbum-Java) Spring Boot sample:

| File in ZIP | Producer | Targets | Findings |
|---|---|---|---|
| `photoalbum-dotnet-copilot-modernization.report.json` | `modernize assess` (GitHub Copilot modernization CLI 1.0.95) | All (App Service Windows/Linux, AKS, Container Apps) | 7 issues, 10 incidents, 24 story points; 1 mandatory (Windows AD identity); recommends App Service (Linux) and a .NET 10 upgrade |
| `photoalbum-java-copilot-modernization.report.json` | `modernize assess` (GitHub Copilot modernization CLI 1.0.95) | App Service, AKS, Container Apps | 10 issues, 31 incidents, 196 story points; 13 mandatory across framework upgrade, database migration, local credentials, Jakarta and Spring migration |
| `photoalbum-dotnet-appservice-linux.report.json` | AppCAT .NET 1.0.1127 | App Service (Linux) | Same 7 .NET issues, scoped to one target |
| `photoalbum-dotnet-aks-linux.report.json` | AppCAT .NET 1.0.1127 | AKS (Linux) | Same 7 .NET issues, scoped to one target |

Upload it with **Add code insights → GitHub Copilot modernization → Single code assessment with manual report upload → Upload a ZIP file**, then map the .NET Copilot modernization report to **ContosoWebStore** and **ContosoIntranet** and the Java report to **ContosoCatalogApi** and **ContosoPhotoAlbum**, select **Add**, and **Recalculate** the application assessment. The contrast is the demo point: the .NET app is a modest replatform, while the Java app carries an order of magnitude more effort. Rebuild the bundle after adding more `*.report.json` files with `python templates/code-insights/build-zip.py`.

Reproduce the reports (PowerShell):

```powershell
# GitHub Copilot modernization CLI: multi-target report.json, markdown summary, wave plan
modernize assess --source C:\azure-catalyst-samples\PhotoAlbum --output-path .\assessment-dotnet --format markdown
modernize assess --source C:\azure-catalyst-samples\PhotoAlbum-Java --output-path .\assessment-java --format markdown
# AppCAT .NET: one target per run
appcat analyze .\PhotoAlbum.sln --source Solution --target AppService.Linux --serializer json --report .\report.json --code --binaries --privacyMode Unrestricted --non-interactive
```

**Generating your own ZIP** (if the CLI cannot reach your repos): generate `report.json` with the GitHub Copilot modernization extension (**Run Assessment**) or AppCAT, zip the JSON files (under 100 files, under 50 MB), then **Add code insights → GitHub Copilot modernization → Single code assessment with manual report upload → Upload a ZIP file**, map each report to a web app, and **Add**.

### 4. Catalyst agent and wave plan

Continue with [Challenge 4](../challenges/challenge-04.md) and [Challenge 5](../challenges/challenge-05.md). With code insights attached, ask the agent: `Which of my web apps are candidates to replatform to App Service, and what code changes are required?`

## Local tooling notes

- `modernize` CLI 1.0.95, GitHub Copilot CLI, .NET 10 SDK, and Java 25 are installed on the demo workstation.
- The .NET CLI needs `APPDATA`, `LOCALAPPDATA`, and `PROGRAMDATA` set in whatever shell runs it; a shell without them fails every NuGet operation with `Value cannot be null (Parameter 'path1')`, which also breaks the modernize CLI's automatic AppCAT install.
- Sample applications are cloned to `C:\azure-catalyst-samples\PhotoAlbum` and `C:\azure-catalyst-samples\PhotoAlbum-Java`.
- This workstation blocks `api.nuget.org`. Install .NET tools through the Microsoft package feed proxy with an isolated NuGet config that lists only `https://packagefeedproxy.microsoft.io/nuget/v3/index.json`, for example `dotnet tool install --global --configfile nuget.proxy.config dotnet-appcat`. The modernize CLI looks for AppCAT in `%LOCALAPPDATA%\Microsoft\VisualStudio\AppModernizationExtension\Tools`; install there with `--tool-path` so its automatic pre-assessment step succeeds.

## Clean up

```bash
az group delete -n rg-catalyst-demo --yes --no-wait
```
