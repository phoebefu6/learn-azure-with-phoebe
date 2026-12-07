# learn-azure-with-phoebe - official course map (source map)

Azure for Data & AI Teams, by Phoebe Fu. Two tracks: Leader a1-a6 (no account), Builder b1-b8 (Azure
free account + Fabric trial + a laptop). Built 2026-12-07. Every fact a page states lives here with its tier.

**Tiers.** `S` = read at source on 2026-12-07 (quote or number copied from the primary page). `R` =
reported (secondary source, or a primary page whose wording we could not read verbatim). `C` =
constructed (Brackenmoor Clinics and everything about it). `M` = modelled (our own model, labelled on
the page). Deeper quotes with URLs for every `S` line: `sources-azure-docs.md` (same folder).

**Fast-moving products: re-verify the changelog before delivery.** Fabric (trial terms changed within
the last month), Microsoft Foundry (renamed from Azure AI Foundry), the certification line-up (AI-900
retired 2026-06-30) and prices change without notice.

---

## 0. Decisions, palette, running case

- Palette (Phoebe-approved 2026-12-07, Azure blue + cyan): primary `#0078D4`, deep `#003E73`, mid
  `#2B88D8`, soft `#71AFE5`, 50-tint `#EFF6FC`, cyan `#50E6FF` (wash/fill only, ink text), cyan-50
  `#E5FAFF`, ink `#201F1E`, muted `#605E5C`, faint `#C8C6C4`, hairline `#EDEBE9`, warm `#FFB900` (fill
  only, ink text), warm ink `#7A4F00`, warm tint `#FFF4CE`.
- Contrast checked before page 1: white on `#0078D4` 4.53; white on `#003E73` 10.84; white on `#2B88D8`
  3.74 FAILS (mid never carries white text); `#0078D4` text on `#EFF6FC` 4.15 FAILS, so blue TEXT is
  `#003E73` (9.94 on the tint); ink on cyan 11.05; deep on cyan 7.28; ink on warm 9.55; warm ink on
  white 7.13, on warm tint 6.48; muted on white 6.46, on tint 5.92, on cyan-50 5.98.
- Nearest sibling `--indigo` (CIEDE2000, 2026-12-07): learn-sql and learn-text-to-sql `#0F80CC` 3.54,
  learn-python-data-analysis `#3776AB` 4.14, **learn-gcp `#1A73E8` 4.30**, learn-prompt-engineering
  `#1B72AB` 5.36; **learn-aws `#183177` 25.91**. Below the estate's 10 target; Phoebe named the hue.
  The cyan wash (masthead base band, level chip, agenda a4, figure accents) is what separates it from GCP.
- Running case `C`: **Brackenmoor Clinics**, a constructed regional network of outpatient clinics moving
  appointments, billing and lab-result data onto Azure; a small AI team wants Azure OpenAI for
  clinic-letter summaries. Patient data is sensitive: one honest line where it matters, no medical claims.
  Tenant `brackenmoor.example` (Entra ID) > Tenant root group > management groups `platform`, `data`,
  `sandbox` > subscriptions `bm-data-prod` and `bm-bi-prod` (under `data`), `bm-data-dev` (under
  `sandbox`) > resource groups `rg-lake`, `rg-sql`, `rg-ai` (prod) and `rg-lake` (dev) > resources:
  storage account `bmlakeprod` (containers `raw`, `curated`, `phi`), `bmlakedev`, Azure SQL `bm-appts`,
  Key Vault `bm-kv`, Azure OpenAI `bm-aoai` (deployment `letters-gpt`). Fabric capacity `bm-fabric-f64`
  with workspaces `clinic-ops`, `finance-bi`, and `finance-close` (the month-end job).
  People: amara (platform-admins), jonah (data-eng), lena (bi-analysts, lake-readers), kofi (ai-team,
  which is itself a member of lake-readers), ravi (contractors); managed identities `mi-ingest`
  (user-assigned, the ingest pipeline) and `mi-letters` (system-assigned, the letter-summary app).
- Session titles (grep 2026-12-07: AWS owns "Who can touch what", so a3 differs):
  a1 What Azure is to a data team · a2 Entra ID is the front door · a3 Who can do what, and where ·
  a4 Where the data lives · a5 Fabric in one picture · a6 The bill behind every choice ·
  b1 ADLS Gen2 layout and Parquet · b2 RBAC as Azure evaluates it · b3 Managed identities and Key Vault ·
  b4 Azure SQL and Cosmos DB by hand · b5 A Fabric lakehouse in the trial · b6 Data Factory or a Function ·
  b7 Microsoft Foundry for data teams · b8 The RBAC and capacity bench.

## 1. Seams (teach only our side; link the rest)

| Sibling | They own | We own |
|---|---|---|
| learn-aws-with-phoebe, learn-gcp-with-phoebe | AWS / GCP services, IAM and cost theory on their clouds | Azure; the one-table name map lives only in a1 |
| learn-terraform-with-phoebe | infrastructure as code | portal / az CLI; Bicep one line max, link Terraform |
| learn-data-warehouse-with-phoebe | warehouse modelling (star schema etc.) | Fabric Warehouse / Synapse as products only |
| learn-databricks-with-phoebe | lakehouse + Delta in depth, Azure Databricks | where Databricks sits on Azure, one card |
| learn-data-access-control-with-phoebe | RBAC/ABAC concepts in general | RBAC as Azure implements it |
| learn-data-engineering / -pipelines / -orchestration / -streaming-data | pipeline design | Azure service choice |
| learn-ai-infra-with-phoebe, learn-claude-with-phoebe | model serving infra, Claude | Foundry as a platform only |

URLs: https://phoebefu6.github.io/learn-aws-with-phoebe/ · https://phoebefu6.github.io/learn-gcp-with-phoebe/ ·
https://phoebefu6.github.io/learn-terraform-with-phoebe/ · https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/ ·
https://phoebefu6.github.io/learn-databricks-with-phoebe/ · https://phoebefu6.github.io/learn-data-access-control-with-phoebe/ ·
https://phoebefu6.github.io/learn-data-engineering-with-phoebe/ · https://phoebefu6.github.io/learn-data-pipelines-with-phoebe/ ·
https://phoebefu6.github.io/learn-data-orchestration-with-phoebe/ · https://phoebefu6.github.io/learn-streaming-data-with-phoebe/ ·
https://phoebefu6.github.io/learn-ai-infra-with-phoebe/ · https://phoebefu6.github.io/learn-claude-with-phoebe/
(learn-claude session 68 covers Claude on Bedrock and Vertex: https://phoebefu6.github.io/learn-claude-with-phoebe/courses/68-bedrock-vertex.html ; no learn-claude session covers Foundry, so b7 links the course home.)

## 2. Renames and status changes to state correctly

| Old name | Current name | Tier, evidence |
|---|---|---|
| Azure Active Directory | Microsoft Entra ID | R (rename widely reported July 2023; not on the page read) |
| Azure AI Studio / Azure AI Foundry | **Microsoft Foundry** | S, what-is-foundry brand table; rename date not on page (R: Nov 2025) |
| Azure AI Services | Foundry Tools | S, same table |
| AI-900 Azure AI Fundamentals | **AI-901** Microsoft Azure AI Fundamentals | S, AI-900 study guide: retired 2026-06-30 |
| Azure Data Factory | Data Factory in Microsoft Fabric is "the next generation" | S, ADF introduction tip (ADF itself still runs) |
| Data Lake Storage Gen2 | "Azure Data Lake Storage", a capability of a storage account with hierarchical namespace | S, page title |
| Functions Consumption plan | Flex Consumption recommended; Consumption is "legacy" | S, functions-scale |
| Key Vault access policies | Azure RBAC is the recommended model and the default for new vaults from API version 2026-02-01 | S |
| Classic subscription administrator roles | fully retired as of May 2026 | S |
| Power BI Premium P SKUs | Fabric F SKUs | S, Fabric licenses page |
| Azure Storage Emulator | Azurite | S |
| TCO calculator | old URL redirects to a FinOps blog recommending the Azure Migrate business case | S redirect, R official status |

Pages say "Microsoft Foundry (formerly Azure AI Foundry)" on first use. Never "Azure AI Foundry" alone.

## 3. Certification status (read 2026-12-07)

- AZ-900 Microsoft Azure Fundamentals: **current** (`S` skills measured as of July 20, 2026; domains
  cloud concepts 25-30%, architecture and services 35-40%, management and governance 30-35%).
- DP-900 Microsoft Azure Data Fundamentals: **current** (`S` skills as of July 21, 2026; core data
  concepts 25-30%, relational 20-25%, non-relational 15-20%, analytics 25-30%; the analytics domain now
  names Azure Databricks and Microsoft Fabric).
- AI-900: **retired 2026-06-30** (`S`). Successor **AI-901** Microsoft Azure AI Fundamentals (`S` skills
  as of April 15, 2026: AI concepts 40-45%, implement AI solutions with Microsoft Foundry 55-60%,
  expects Python). Earned AI-900 certifications stay valid (`R`, Tech Community blog).
- DP-600 and DP-700: current (`S`), not covered beyond a name.
- Official routes: Microsoft Learn learning paths and the instructor-led courses AZ-900T00-A
  ("Introduction to Cloud Infrastructure") and DP-900T00-A ("Introduction to Microsoft Azure Data")
  (`S`). Learning-path titles render by JavaScript; we name the course codes only.

## 4. Per-session coverage and facts

### a1 What Azure is to a data team (Leader, Foundations) - AZ-900 architecture domain
- `S` Four scope levels: management group, subscription, resource group, resource (ARM overview; RBAC overview).
- `S` "A single directory can support 10,000 management groups"; up to six levels of depth, "This limit
  doesn't include the root level or the subscription level"; "Each management group and subscription
  can support only one parent"; root is "Tenant root group", it "can't be moved or deleted"; "No one has
  default access to the root management group"; new subscriptions land under the root.
- `S` "Each resource can exist in only one resource group"; deleting a resource group deletes its resources.
- `S` Subscriptions "help you organize access to Azure resources. They also help you control how
  resource usage is reported, billed, and paid for." "Each subscription is associated with a Microsoft Entra directory."
- `S` Availability zones are "separated groups of datacenters within a region" with "independent power,
  cooling, and networking"; zones "usually are within 100 kilometers". `R` "minimum three zones" is not
  stated as a rule (the region table shows 3, East US 2 shows 4): say "typically three".
- `S` "many regions aren't paired, and instead use availability zones"; GRS replicates to the paired region.
- Name map (the ONLY cross-cloud table): S3 / Cloud Storage -> Blob Storage / ADLS; Athena + Redshift /
  BigQuery -> Synapse / Fabric Warehouse; Glue / Dataflow -> Data Factory; Lambda / Cloud Run -> Functions
  / Container Apps; Bedrock / Vertex AI -> Microsoft Foundry. (`M`: our mapping, rough equivalents.)

### a2 Entra ID is the front door (Leader, Foundations)
- `S` Entra ID is "a cloud-based identity and access management service that provides authentication,
  policy enforcement, and protection for users, devices, apps, and resources."
- `S` Security principal = "user, group, service principal, or managed identity".
- `S` System-assigned identity: "Shared life cycle... When the parent resource is deleted, the managed
  identity is deleted as well." User-assigned: "Independent life cycle. Must be explicitly deleted", "Can
  be shared"; user-assigned "are the recommended managed identity type for Microsoft services"; "at no extra cost".
- `S` Conditional Access is the "Zero Trust policy engine" using "if-then statements"; requires Entra ID P1. MFA named.
- `S` "Azure roles control permissions to manage Azure resources, while Microsoft Entra roles control
  permissions to manage Microsoft Entra resources." Global Administrator "by default... doesn't have access to Azure resources."
- `S` Elevate access assigns "the User Access Administrator role in Azure at root scope (/)"; "You should
  remove this elevated access once you have made the changes".
- `S` "Role assignments are transitive for groups" (RBAC overview).

### a3 Who can do what, and where (Leader, Core)
- `S` Role assignment = security principal + role definition + scope. "Azure RBAC is an additive model,
  so your effective permissions are the sum of your role assignments."
- `S` The nine-step evaluation ("How Azure RBAC determines if a user has access to a resource"): token
  with transitive groups; ARM "retrieves all the role assignments and deny assignments"; "If a deny
  assignment applies, access is blocked"; `Actions - NotActions = Effective management permissions`;
  `DataActions - NotDataActions = Effective data permissions`; then conditions.
- `S` NotActions: "NotActions is not a deny rule - it is simply a convenient way to create a set of
  allowed actions" (the page uses an en dash; we write a hyphen). Same for NotDataActions.
- `S` "Control plane access is not inherited to your data plane" (when the container auth method is Entra);
  Reader on a subscription "can view the storage account, but by default they can't view the underlying data".
  Owner example: Alice, Owner at subscription, "cannot read the blobs inside a container" without the keys.
- `S` Deny assignments: "Customer-managed deny assignments are currently in private preview"; for GA,
  "Azure creates and manages deny assignments" (deployment stacks, managed apps); properties include
  ExcludePrincipals and DoNotApplyToChildScopes; "All Principals" = zero GUID.
- `S` Deployment-stack deny settings: `none`, `denyDelete`, `denyWriteAndDelete`; "only applies to the
  control plane operations and not the data plane operations"; up to five excluded principals, 200 excluded actions.
- `S` Azure Policy: "ensures that resource state is compliant to your business rules without concern for
  who made the change"; "Azure RBAC focuses on managing user actions at different scopes"; "Azure Policy is
  an explicit deny system"; compliance evaluated every 24 hours.
- `S` ABAC: conditions only on role assignments with blob or queue storage data actions; "You cannot
  explicitly deny access to specific resources using conditions." Built-in roles list "over 100" (`S`).

### a4 Where the data lives (Leader, Core) - DP-900 domains 1-3
- `S` OLTP: "The work performed by transactional systems is often referred to as Online Transactional
  Processing (OLTP)"; analytical systems are "read-only (or read-mostly) systems that store vast volumes of
  historical data"; "semantic model" is today's name for the OLAP model.
- `S` Azure SQL family: SQL Database (PaaS, up to 128 TB), Managed Instance ("almost 100% feature
  parity", "Best for most migrations", up to 16 TB), SQL Server on Azure VMs (IaaS, "100% SQL Server
  compatibility and operating system-level access", up to 256 TB).
- `S` Cosmos DB APIs: "NoSQL, MongoDB, PostgreSQL, Apache Cassandra, Apache Gremlin, and Table"; "Each
  logical partition can store up to 20 GB of data"; partition key can't be changed; RU: "reading a single
  item by its ID and partition key uses one request unit. The item should be about 1 KB in size."
  Throughput: provisioned (increments of 100 RU/s), serverless, autoscale.
- `S` Storage account: Standard general-purpose v2 "Recommended for most scenarios"; names 3-24
  lowercase letters and numbers. Data Lake Storage "isn't a dedicated service or account type": it is a
  storage account with hierarchical namespace (`dfs.core.windows.net`, atomic directory rename).

### a5 Fabric in one picture (Leader, Applied) - DP-900 analytics + Fabric
- `S` Fabric is "delivered as a software-as-a-service (SaaS) platform"; "Each tenant gets one unified
  OneLake"; OneLake "built on ADLS (Azure Data Lake Storage) Gen2"; "You don't need an Azure account to use Fabric."
- `S` OneLake hierarchy tenant > workspace > items; tables in "Delta Parquet or Iceberg format"; a
  workspace sits in a capacity tied to a region.
- `S` Lakehouse: Delta tables; auto-generated SQL analytics endpoint is "read-only"; shortcuts "point to
  other storage locations" (ADLS Gen2, Amazon S3, Google Cloud Storage, Dataverse and others).
- `S` F SKUs F2 to F8192; CU = SKU number; F64 maps to P1; below F64 Power BI viewers need Pro, PPU or a trial.
- `S` Synapse overview page carries no retirement banner (2025-09-09); Fabric migration page lists a
  Migration Assistant from Synapse dedicated SQL pools. `R` Synapse Data Explorer retirement (search only).
  The disagreement to teach: Microsoft publishes migration paths into Fabric and calls Fabric Data Factory
  the "next generation", yet Synapse still runs and has no retirement date; Azure Databricks stays a
  first-party Azure service. Never resolve it; give the "when you would still pick them" table.

### a6 The bill behind every choice (Leader, Capstone)
- `S` Budgets: "Resources aren't affected, and your consumption isn't stopped"; data "typically available
  within 8-24 hours"; budgets "evaluated ... every 24 hours"; up to five thresholds.
- `S` Tags: key-value; not on management groups; "Resources don't inherit the tags you apply to a resource
  group or a subscription"; "Tags are stored as plain text. Do not add sensitive values to tags."
- `S` Reservations "one-year or three-year plans", "up to 72% from pay-as-you-go prices", billing discount
  only. Savings plan: fixed hourly spend, one or three years, "can't be canceled or refunded".
- `S` Fabric F capacity: "Azure bills per second with a one-minute minimum"; reservation one or three
  years in one-CU increments, "doesn't cover storage or networking charges"; pausing sums remaining
  smoothed usage onto the bill, "Resuming your capacity also resumes billing."
- `S` Price (Azure Retail Prices API, East US, retrieved 2026-12-07): Fabric capacity pay-as-you-go
  **0.18 USD per CU hour**, so F64 = 11.52 USD/hour, F32 = 5.76. `R` (derived): 730 hours a month gives
  F64 ~ 8,409.60 USD/month. The API lists 938 USD "1 Year" and 2,814 USD "3 Years" reservation items with
  unit "1 Hour"; reading them as per CU per term is ours (`R`). Re-verify before delivery.
- `S` TCO: the old calculator URL redirects to a FinOps blog that recommends the Azure Migrate business case.
- Brackenmoor platform on one page (`C`): who owns which subscription; reference architecture.

### b1 ADLS Gen2 layout and Parquet (Builder, Foundations)
- `S` Account types, GPv2 recommended; hierarchical namespace; access tiers hot / cool (min 30 days) /
  cold (min 90) / archive (min 180, "offline", rehydrate up to 15 hours); archive not on ZRS/GZRS;
  default tier hot.
- `S` Lifecycle policy JSON shape (rules > definition > filters + actions); up to 100 rules;
  prefixMatch must start with the container name; changes take "up to 24 hours".
- `S` Redundancy: LRS single datacenter; ZRS "three or more Azure availability zones"; GRS / GZRS copy to
  the secondary; RA- variants add read access; ZRS recommended for Data Lake workloads. `R` copy counts
  ("three copies") are not on the current page: do not quote them.
- `S` Azurite "supports only the Blob, Queue, and Table storage services. It doesn't support Azure Files
  or Azure Data Lake Storage Gen2"; default ports 10000/10001/10002; `UseDevelopmentStorage=true`.
- Build-along: `buildalong/b1_lake.py` REALLY RUN (Azurite 3.38.0 via npm, azure-storage-blob 12.31.1,
  azure-storage-file-datalake 12.26.1, pyarrow 26.0.1, Python 3.11.11). Port 10000 was taken on the build
  machine, so it ran with `--blobPort 10010` and `AZURITE_BLOB_PORT=10010`. Output in `outputs/b1_lake.txt`;
  the directory rename through the dfs client FAILED against Azurite, as the doc says it would.
  `az storage account create --hns true ...` is shown, needs an Azure subscription.

### b2 RBAC as Azure evaluates it (Builder, Foundations)
- Built-in role JSON from `roles-2026-12-07.json` (verbatim, ten roles). Contributor's live NotActions has
  11 entries (the role-definitions page example shows an older 8-entry copy): quote the built-in page.
- Build-along `b2_rbac.py` REALLY RUN against the bench's Python twin (`rbac_eval.py`). Output
  `outputs/b2_rbac.txt`. `az role assignment create --assignee ... --role "Storage Blob Data Reader" --scope ...` shown.

### b3 Managed identities and Key Vault (Builder, Core)
- `S` DefaultAzureCredential order (Python docs): Environment, Workload Identity, Managed Identity,
  Shared Token Cache, Visual Studio Code, Azure CLI, Azure PowerShell, Azure Developer CLI, Interactive
  browser (off by default), Broker. `AZURE_TOKEN_CREDENTIALS=dev|prod` (azure-identity 1.23.0+). Once
  deployed, "replace DefaultAzureCredential with a specific TokenCredential implementation, such as ManagedIdentityCredential."
- `S` Key Vault: "Azure RBAC is the recommended authorization system for the Azure Key Vault data plane";
  RBAC default for new vaults from API version 2026-02-01; access policy model "is a legacy authorization
  system"; with access policies, Contributor (vaults/write) "can grant themselves data plane access".
- Build-along `b3_identity.py` REALLY RUN (azure-identity 1.27.1, nothing signed in). Real output lists the
  credentials the chain tried on macOS (SharedTokenCacheCredential WAS attempted on macOS, though the doc
  lists it as Windows-only: say "on this run"). Key Vault `SecretClient` call shown, needs a subscription.

### b4 Azure SQL and Cosmos DB by hand (Builder, Core) - DP-900 domains 2-3
- Facts from a4 plus the RU and partition facts. Build-along `b4_tables_vs_docs.py` REALLY RUN
  (DuckDB 2.0.1): 20,000 constructed appointments; partition-key comparison. Cosmos DB and Azure SQL
  steps shown, need a subscription (Cosmos DB free tier / serverless named, not priced).

### b5 A Fabric lakehouse in the trial (Builder, Applied)
- `S` Trial: "free access for 60 days"; "configured as either an F4 capacity (4 capacity units) or an F64
  capacity (64 capacity units)"; up to 1 TB OneLake storage; Copilot and AI experiences not supported;
  new tenants may get only F4; content kept 14 days after expiry. `S` conflict: the licenses page still
  says the trial is F64; the trial page (updated 2026-12-03) is newer and wins.
- `S` Default semantic models no longer auto-created for new lakehouses since 5 September 2025.
- Build-along `b5_delta.py` REALLY RUN (deltalake 1.7.0, pyarrow 26.0.1). Fabric steps shown, need the Fabric trial.

### b6 Data Factory or a Function (Builder, Applied)
- `S` ADF: pipelines, activities, datasets, linked services, data flows, integration runtimes, triggers;
  "three types of triggers": schedule, tumbling window, event-based (storage, custom).
- `S` Functions Python v2: decorators in `function_app.py`, "recommended for new Python apps"; run locally
  with `func start`; `func init MyProjFolder --worker-runtime python --model V2`; Flex Consumption
  recommended, Consumption "legacy"; HTTP functions must respond within 230 seconds.
- `S` Fabric: Data Factory in Fabric "is the next generation of Azure Data Factory"; pipeline operations
  are background on a Fabric capacity.
- Build-along: Core Tools 4 did NOT install on the build machine (npm install script failed on Node 22.6
  with ERR_REQUIRE_ESM). So `b6_run_locally.py` loads `function_app.py` with azure-functions 1.26.0 and
  calls the HTTP function directly: REALLY RUN, output `outputs/b6_run_locally.txt`. `func start` output is
  shown "expected, your numbers will differ".

### b7 Microsoft Foundry for data teams (Builder, Applied) - AI-901 mapping
- `S` Brand table: Azure AI Foundry -> Microsoft Foundry; Foundry offers "more than 10,000 models".
- `S` Deployment types and residency: "Data stored at rest remains in the designated Azure geography";
  Global "May be processed in any Azure region"; Data Zone "only within the Microsoft-specified data zone
  (US, EU, or Asia Pacific (APAC))"; Standard and Regional Provisioned "within the customer-specified Azure
  geography"; "For most workloads, start with Global Standard"; Batch 50% less with 24-hour target.
- `S` Default content filters: hate, sexual, violence, self-harm; default Medium blocks medium and high;
  a filtered prompt returns HTTP 400, a filtered completion has `finish_reason` = `content_filter`.
- `S` Cognitive Services OpenAI User can "Make inference API calls with Microsoft Entra ID", cannot create
  deployments or view keys; OpenAI Contributor adds deployments, fine-tuning; Cognitive Services
  Contributor can see keys but not call with Entra ID. Hosted apps need their managed identity granted;
  "Your developer account's role assignment doesn't automatically grant the hosted app access."
- `S` Keyless pattern: `get_bearer_token_provider(DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default")`.
- `S` Claude in Foundry: hosted on Anthropic infrastructure or on Azure; billed through Claude Consumption
  Units with an Azure Marketplace subscription; "Foundry doesn't provide built-in content filtering for
  Claude models at deployment time." One line only, link learn-claude.
- Build-along `b7_foundry_plan.py` REALLY RUN (bench engine). The chat call itself shown, needs an Azure subscription.

### b8 The RBAC and capacity bench (Builder, Capstone)
See section 5. Every number on b8 and in other pages' bench references comes from there.

## 5. Bench canon (python == node, compare-canon.py exit 0, plant self-test fails as it should)

**RBAC resolver** (`assets/azure-rbac.js`, `materials/rbac_eval.py`, fixture `rbac-fixture.json` `C`,
roles `roles-2026-12-07.json` `S`). 33 test cases built from documented rules.
- Correct engine: **33 of 33**.
- Break "treat NotActions as a deny": **29 of 33**, fails c07 c08 c18 c28.
- Break "ignore inheritance": **20 of 33**, fails 13 (c01 c04 c08 c09 c11 c18 c19 c20 c24 c30 c31 c32 c33).
- Break "ignore deny assignments": **30 of 33**, fails c05 c11 c20.
- Anti-lever "grant Owner on bm-data-prod to lena": c13 (lena reads bmlakeprod) **not granted -> allowed**;
  lena holds **1 -> 13 of 22** modelled operations; c15 (lena reads blobs in raw) **still not granted**
  (Owner has no DataActions); deleting bmlakeprod **still denied** (lake-guard deny assignment).
- ABAC modelled faithfully for one case: Storage Blob Data Reader for mi-letters with container name
  `phi` AND blob path starting `letters/` (c24 allow, c25 and c26 not granted).

**Fabric capacity simulator** (`assets/azure-fabric-cu.js`, `materials/cu_ref.py`, workload
`fabric-workload.json` `C`, seeded). Three simulated days, the third reported; month-end close on day 3.
Interactive smoothing modelled at the 5-minute minimum (`M`).

| Rung | Capacity | Max stage | Minutes: none / delay / int. reject / bg reject | Delayed / rejected int. / rejected bg | Peak timepoint | USD/hour, USD/month |
|---|---|---|---|---|---|---|
| normal: F64, a normal clinic day | F64 | none | 1440 / 0 / 0 / 0 (71.5 min in overage protection) | 0 / 0 / 0 | 110.1% | 11.52, 8,409.60 |
| monthend: F64 + the month-end close | F64 | interactive rejection | 774 / 541.5 / 124.5 / 0 | 3340 / 1379 / 0 | 135.4% | 11.52, 8,409.60 |
| shrink: F32 to save money | F32 | background rejection | 30.5 / 0 / 1096 / 313.5 | 0 / 4995 / 3 | 161.4% | 5.76, 4,204.80 |
| split: close on a close-day F32, keep F64 | F64 + F32 (24 h) | none | F64 1440 / 0 / 0 / 0; F32 1440 / 0 / 0 / 0 | 0 / 0 / 0 | 110.1% and 75.0% | 17.28 while both run, 8,547.84 |

Anti-lever "turn off smoothing" (bill each operation in its own timepoint): the normal F64 day shows a
**30000.0%** peak timepoint and reaches **interactive rejection** (299 minutes) with 169 rejected queries,
which is the misleading view: Fabric smooths background work over 24 hours, so the real normal day
throttles nothing. Month-end unsmoothed peak 108000.0%; shrink 216000.0%.
The monthly figure assumes 730 hours (`R`, convention); the close-day F32 runs 24 hours and is paused.

## 6. Build-along outputs: run vs shown

| Page | Really run here (tool, version) | Shown, labelled |
|---|---|---|
| b1 | Azurite 3.38.0, azure-storage-blob 12.31.1, azure-storage-file-datalake 12.26.1, pyarrow 26.0.1 | `az storage account create --hns true`, lifecycle policy apply: "shown, needs an Azure subscription" |
| b2 | rbac_eval.py (Python 3.11.11) | `az role assignment create`, `az role definition create`: needs a subscription |
| b3 | azure-identity 1.27.1 (chain walk, nothing signed in) | Key Vault SecretClient, managed identity on an App Service: needs a subscription |
| b4 | DuckDB 2.0.1 | Azure SQL / Cosmos DB create + query: needs a subscription, expected outputs |
| b5 | deltalake 1.7.0, pyarrow 26.0.1 | lakehouse, shortcut, SQL endpoint: "shown, needs the Fabric trial" |
| b6 | azure-functions 1.26.0 (Core Tools would not install on Node 22.6) | `func start`, Fabric pipeline: expected |
| b7 | rbac_eval.py | chat completion with keyless auth: needs a subscription, expected |

## 7. Not covered (honest list)

AKS; networking, VNets and Private Link beyond one mention; Purview in depth; Power BI authoring; Event
Hubs and Stream Analytics beyond a name; Synapse dedicated pools in depth; Entra ID Governance and PIM
beyond a name; DP-600 / DP-700 exam depth; Bicep beyond one line (learn-terraform owns IaC); the
interactive-smoothing stretch to 64 minutes; capacity overage billing (3x rate) beyond one line;
surge protection; the Fabric 10-minute rule details for Real-Time Intelligence beyond one line.

## 8. Citation appendix (form used on pages: "Page title, Microsoft Learn, read 7 December 2026")

- What is Azure role-based access control (Azure RBAC)? - learn.microsoft.com/azure/role-based-access-control/overview
- Understand Azure role definitions - .../role-based-access-control/role-definitions
- List Azure deny assignments - .../role-based-access-control/deny-assignments
- Azure built-in roles (privileged, general, storage, security, ai-machine-learning) - .../role-based-access-control/built-in-roles/*
- Azure role assignment condition format and syntax - .../role-based-access-control/conditions-format
- Create and deploy Azure deployment stacks in Bicep - .../azure-resource-manager/bicep/deployment-stacks
- Management groups overview - .../governance/management-groups/overview
- Azure Resource Manager overview - .../azure-resource-manager/management/overview
- Azure roles, Microsoft Entra roles, and classic subscription administrator roles - .../role-based-access-control/rbac-and-directory-admin-roles
- Elevate access to manage all Azure subscriptions and management groups - .../role-based-access-control/elevate-access-global-admin
- What is Microsoft Entra? - learn.microsoft.com/entra/fundamentals/what-is-entra
- Application and service principal objects in Microsoft Entra ID - learn.microsoft.com/entra/identity-platform/app-objects-and-service-principals (title as cited on a2; quotes in sources-azure-docs.md)
- Managed identities for Azure resources - learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview
- What is Conditional Access? - learn.microsoft.com/entra/identity/conditional-access/overview
- Azure Policy overview - .../governance/policy/overview
- Storage account overview; Azure Data Lake Storage introduction; Access tiers; Lifecycle management; Azure Storage redundancy; Use Azurite - learn.microsoft.com/azure/storage/...
- Azure SQL IaaS vs PaaS; Cosmos DB partitioning; Request Units - learn.microsoft.com/azure/azure-sql/..., /azure/cosmos-db/...
- DP-900 module "Explore core data concepts" - learn.microsoft.com/training/modules/explore-core-data-concepts/
- What is Microsoft Fabric; OneLake overview; Lakehouse overview; OneLake shortcuts; Fabric trial; Fabric licenses; Pause and resume; Understand capacity throttling and smoothing (updated 2026-11-20); Fabric operations; Capacity Metrics app compute page - learn.microsoft.com/fabric/...
- Save costs with Fabric capacity reservations - .../cost-management-billing/reservations/fabric-capacity
- Azure Data Factory introduction; Pipeline execution and triggers - learn.microsoft.com/azure/data-factory/...
- Azure Functions Python developer reference; Run functions locally; Hosting options - learn.microsoft.com/azure/azure-functions/...
- Key Vault overview; Azure RBAC vs access policies - learn.microsoft.com/azure/key-vault/general/...
- Credential chains in the Azure Identity library for Python - learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains
- What is Microsoft Foundry; Deployment types; Content filtering; Default safety policies; Azure OpenAI RBAC; Claude models in Foundry - learn.microsoft.com/azure/foundry/...
- Create budgets; Tag resources; Reservations; Savings plans - learn.microsoft.com/azure/cost-management-billing/..., /azure-resource-manager/management/tag-resources
- Azure Retail Prices API (prices.azure.com, no key), retrieved 2026-12-07, snapshot `fabric-prices-2026-12-07.json`
- Azure free account page: azure.microsoft.com/pricing/purchase-options/azure-account (`S` 200 USD credit
  "within 30 days", 20+ services free for 12 months for new customers, 65+ always-free; page undated)
- Study guides AZ-900, DP-900, AI-900 (retired), AI-901, DP-600, DP-700 - learn.microsoft.com/credentials/certifications/resources/study-guides/<code>
- `R` Tech Community "The AI job boom is here" blog (certification retirements), read via summarizer.
