# Sources - Azure primary docs (read 2026-12-07)

Research file for learn-azure-with-phoebe. Every fact below was read on 2026-12-07 unless marked otherwise.

Legend:
- S = read at source on the page cited, quoted (under 30 words) or tightly paraphrased.
- R = reported: secondary source, summarizer output, inferred from a table, or not stated verbatim on the page.
- NOT READ = page could not be read; reason given.

Rules followed: no number is used unless it appeared on a page read. Page dates are the page's own `ms.date` or `updated_at` metadata.

---

## 1. Certifications (AZ-900, DP-900, AI-900 / AI-901, related)

- S: AZ-900 study guide states "Skills measured as of July 20, 2026" (page updated 2026-11-30). [https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900]
- S: AZ-900 domains - Describe cloud concepts (25-30%); Describe Azure architecture and services (35-40%); Describe Azure management and governance (30-35%). [same URL]
- S: AZ-900 passing score 700. [same URL]
- S: AZ-900 cert page (redirects to azure-fundamentals) shows Last Updated 07/20/2026, exam length 45 minutes, no retirement notice. [https://learn.microsoft.com/en-us/credentials/certifications/exams/az-900/]
- S: AZ-900 course is AZ-900T00-A "Introduction to Cloud Infrastructure". [https://learn.microsoft.com/en-us/training/courses/az-900t00]
- R: AZ-900 learning path titles "Microsoft Azure Fundamentals: Describe cloud concepts / Describe Azure architecture and services / Describe Azure management and governance" - only the path uids rendered (JS-loaded list), titles inferred from uids. [same URL]
- S: DP-900 study guide states "Skills measured as of July 21, 2026". [https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-900]
- S: DP-900 domains - core data concepts (25-30%); relational data on Azure (20-25%); non-relational data on Azure (15-20%); analytics workload (25-30%). [same URL]
- S: DP-900 analytics domain names "Azure Databricks and Microsoft Fabric". [same URL]
- S: DP-900 cert page Last Updated 07/21/2026, still schedulable, no retirement banner. [https://learn.microsoft.com/en-us/credentials/certifications/exams/dp-900/]
- S: DP-900 course is DP-900T00-A "Introduction to Microsoft Azure Data". [https://learn.microsoft.com/en-us/training/courses/dp-900t00]
- NOT READ: DP-900T00-A learning path names - list is loaded by JavaScript and did not render.
- S: AI-900 study guide warning - "This exam was retired on June 30, 2026, at 11:59 PM Central Standard Time." [https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-900]
- S: AI-900 last skills outline (as of May 2, 2025) - AI workloads 15-20%; ML principles 15-20%; computer vision 15-20%; NLP 15-20%; generative AI 20-25%. [same URL]
- S: AI-901 is titled "Microsoft Azure AI Fundamentals", skills as of April 15, 2026. [https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901]
- S: AI-901 domains - Identify AI concepts and capabilities (40-45%); Implement AI solutions by using Microsoft Foundry (55-60%). [same URL]
- S: AI-901 expects Python knowledge and names "Azure Speech in Foundry Tools" and "Azure Content Understanding in Foundry Tools". [same URL]
- R: Retirement-and-replacement list (Tech Community blog, Mar 03 2026, updated May 28 2026, read via summarizer): AI-900 to AI-901 (June 30 2026); AI-102 to AI-103 (June 30 2026); DP-100 to AI-300 (June 1 2026); AZ-204 to AI-200 (July 31 2026); AZ-500 to SC-500 (Aug 31 2026); AZ-800/AZ-801 to AZ-802 (planned Sept 2026). [https://techcommunity.microsoft.com/blog/skills-hub-blog/the-ai-job-boom-is-here-are-you-ready-to-showcase-your-skills/4494128]
- R: Same blog - "Retirement does not revoke or invalidate Certifications that were earned." [same URL]
- S: The same blog does not list DP-900 or AZ-900 among retirements. [same URL]
- S: DP-600 skills as of October 19, 2026 - Maintain a data analytics solution (25-30%); Prepare data (45-50%); Implement and manage semantic models (25-30%). No retirement notice. [https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600]
- S: DP-700 domains - Implement and manage an analytics solution (30-35%); Ingest and transform data (30-35%); Monitor and optimize an analytics solution (30-35%). No retirement notice. [https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700]

## 2. Resource hierarchy, regions, zones

- S: "A single directory can support 10,000 management groups." [https://learn.microsoft.com/en-us/azure/governance/management-groups/overview] (ms.date 2024-07-18)
- S: Management group tree supports "up to six levels of depth. This limit doesn't include the root level or the subscription level." [same URL]
- S: "Each management group and subscription can support only one parent." [same URL]
- S: Root management group default name is "Tenant root group", ID equals the tenant ID; it "can't be moved or deleted". [same URL]
- S: "No one has default access to the root management group." [same URL]
- S: New subscriptions default to the root management group; ARM caches the hierarchy for up to 30 minutes. [same URL]
- S: ARM scope levels are management groups, subscriptions, resource groups, resources. [https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview] (ms.date 2026-08-04)
- S: "Each resource can exist in only one resource group." [same URL]
- S: Resource group stores metadata, so its location matters; deleting a resource group deletes its resources; 800 instances of a resource type per resource group. [same URL]
- S: Subscriptions "help you organize access to Azure resources. They also help you control how resource usage is reported, billed, and paid for." [https://learn.microsoft.com/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles]
- S: "Each subscription is associated with a Microsoft Entra directory." [same URL]
- S: Availability zones are "separated groups of datacenters within a region" with "independent power, cooling, and networking". [https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview] (ms.date 2026-02-11)
- S: Zones "usually are within 100 kilometers"; inter-zone round trip "less than approximately 2 milliseconds". [same URL]
- S: No data transfer charge between zones; logical-to-physical zone mapping differs per subscription. [same URL]
- R: "Minimum of three zones" is not stated as a rule on the page; its region table shows 3 zones for listed regions, with East US 2 showing 4. [same URL]
- S: "many regions aren't paired, and instead use availability zones". [https://learn.microsoft.com/en-us/azure/reliability/regions-paired]
- S: Paired regions get sequential platform updates; GRS replicates to the paired region. [same URL]
- S: Nonpaired examples include Austria East, Belgium Central, Chile Central, Denmark East, Indonesia Central, Israel Central, Italy North, Malaysia West, Mexico Central, New Zealand North, Poland Central, Qatar Central, Spain Central. [same URL]
- S: Some pairs are asymmetric, for example Brazil South paired with South Central US. [same URL]

## 3. Microsoft Entra ID and identities

- S: Entra ID is "a cloud-based identity and access management service that provides authentication, policy enforcement, and protection for users, devices, apps, and resources." [https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra] (updated 2026-09-08)
- R: Former name Azure Active Directory (rename July 2023) - not stated on the page read; widely reported.
- S: System-assigned managed identity - "Shared life cycle... When the parent resource is deleted, the managed identity is deleted as well." [https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview] (updated 2026-06-15)
- S: User-assigned - "Independent life cycle. Must be explicitly deleted." and "Can be shared". [same URL]
- S: User-assigned identities "are the recommended managed identity type for Microsoft services." [same URL]
- S: Managed identities are available "at no extra cost". [same URL]
- S: Service principal types - Application, Managed identity, Legacy; application object is the "template or blueprint", service principal the "local representation". [https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals]
- S: Conditional Access is the "Zero Trust policy engine" using "if-then statements", enforced after first-factor authentication; requires Entra ID P1. [https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview]
- S: "Azure roles control permissions to manage Azure resources, while Microsoft Entra roles control permissions to manage Microsoft Entra resources." [https://learn.microsoft.com/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles] (updated 2026-11-26)
- S: Over 100 built-in Azure roles; fundamental ones: Owner, Contributor, Reader, Role Based Access Control Administrator, User Access Administrator. [same URL]
- S: Global Administrator "by default... doesn't have access to Azure resources." [same URL]
- S: Classic administrator roles retired Aug 31 2024; "As of May 2026, classic administrator roles are fully retired". [same URL]
- S: Elevate access assigns "the User Access Administrator role in Azure at root scope (/)"; "You should remove this elevated access once you have made the changes". Toggle name "Access management for Azure resources", per user. [https://learn.microsoft.com/en-us/azure/role-based-access-control/elevate-access-global-admin]

## 4. RBAC, Azure Policy, ABAC

- S: Role assignment = security principal + role definition + scope; principal is "user, group, service principal, or managed identity". [https://learn.microsoft.com/en-us/azure/role-based-access-control/overview]
- S: "Azure RBAC is an additive model, so your effective permissions are the sum of your role assignments." [same URL]
- S: "If a deny assignment applies, access is blocked." Effective permissions = Actions minus NotActions. Azure RBAC is free. [same URL]
- S: "Azure Policy ensures that resource state is compliant to your business rules without concern for who made the change". [https://learn.microsoft.com/en-us/azure/governance/policy/overview] (updated 2026-07-08)
- S: "Azure RBAC focuses on managing user actions at different scopes"; "The combination of Azure RBAC and Azure Policy provides full scope control in Azure." [same URL]
- S: Policy effects named include audit, auditIfNotExists, deny, modify, deployIfNotExists, DenyAction; standard compliance evaluation every 24 hours; "Azure Policy is an explicit deny system." [same URL]
- S: ABAC "conditions can be added to built-in or custom role assignments that have blob storage or queue storage data actions". [https://learn.microsoft.com/en-us/azure/role-based-access-control/conditions-overview]
- S: ABAC attributes include container name, blob path, blob prefix, blob index tags, is private link; visual editor limit 5 expressions. [same URL]
- S: "You cannot explicitly deny access to specific resources using conditions." [same URL]

## 5. Storage, Data Lake, Azurite

- S: Account types - Standard general-purpose v2 ("Recommended for most scenarios"), Premium block blobs, Premium file shares, Premium page blobs. [https://learn.microsoft.com/en-us/azure/storage/common/storage-account-overview] (updated 2026-10-16)
- S: Account names 3-24 characters, numbers and lowercase letters only; endpoints `blob.core.windows.net`, `dfs.core.windows.net`. [same URL]
- S: Account type can't be changed after creation; default 250 accounts per region per subscription (up to 1,000 by request); default max capacity 5 PiB. [same URL]
- S: General-purpose v1 accounts are retired or retiring; Azure DNS zone endpoints (preview) retiring March 2027. [same URL]
- S: Page now titled "Azure Data Lake Storage"; it "isn't a dedicated service or account type" - enabled by hierarchical namespace on a storage account; ABFS driver; `dfs.core.windows.net`; atomic directory rename/delete. [https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction] (updated 2026-07-03)
- S: Access tiers - hot; cool (min 30 days); cold (min 90 days); archive (min 180 days, "offline"); rehydrate up to 15 hours. [https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview] (updated 2026-11-17)
- S: New Smart tier and Turbo tier (Preview) listed; archive not supported for ZRS, GZRS, RA-GZRS; early deletion charge prorated; default tier for new GPv2 is hot. [same URL]
- S: Lifecycle policy changes take "up to 24 hours for changes to go into effect"; lifecycle policies are free. [https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview]
- S: Policy JSON shape `{"rules":[{"name","enabled","type":"Lifecycle","definition":{"filters","actions"}}]}`; up to 100 rules; filters blobTypes (blockBlob, appendBlob), prefixMatch (up to 10, must start with container name), blobIndexMatch. [https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-policy-structure]
- S: Actions TierToCool, TierToCold, TierToArchive, enableAutoTierToHotFromCool, Delete; conditions daysAfterModificationGreaterThan, daysAfterCreationGreaterThan, daysAfterLastAccessTimeGreaterThan, daysAfterLastTierChangeGreaterThan. [same URL]
- R: Teaching sketch built from those field names (not copied from the page): `{"rules":[{"name":"cool-raw","enabled":true,"type":"Lifecycle","definition":{"filters":{"blobTypes":["blockBlob"],"prefixMatch":["raw/"]},"actions":{"baseBlob":{"tierToCool":{"daysAfterModificationGreaterThan":30}}}}}]}` - verify casing against the page before publishing.
- S: LRS = single datacenter, 11 nines; ZRS = "three or more Azure availability zones", 12 nines; GRS/GZRS 16 nines with LRS in secondary; RA-GRS/RA-GZRS add read access to secondary; ZRS recommended for Data Lake workloads. [https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy] (updated 2026-12-01)
- R: Copy counts ("three copies" for LRS, "six copies" for GRS) are NOT stated on the current redundancy page; older wording. Do not quote as current.
- S: "Azurite supports only the Blob, Queue, and Table storage services. It doesn't support Azure Files or Azure Data Lake Storage Gen2"; Table support is preview; Azurite supersedes Azure Storage Emulator. [https://learn.microsoft.com/en-us/azure/storage/common/storage-use-azurite]
- S: Install `npm install -g azurite` (Node 8.0+) or Docker image `mcr.microsoft.com/azure-storage/azurite`; default ports blob 10000, queue 10001, table 10002. [https://learn.microsoft.com/en-us/azure/storage/common/storage-install-azurite]
- S: Account `devstoreaccount1` uses the "well-known account and key used by the legacy Azure Storage Emulator" (key not reproduced here; link to page); shortcut `UseDevelopmentStorage=true`; SDK OAuth needs HTTPS plus `--oauth basic`. [https://learn.microsoft.com/en-us/azure/storage/common/storage-connect-azurite]

## 6. Azure SQL, Cosmos DB, OLTP vs analytics

- S: Azure SQL Database = PaaS DBaaS, up to 128 TB; Managed Instance = PaaS, "almost 100% feature parity", "Best for most migrations", up to 16 TB; SQL Server on Azure VMs = IaaS, "100% SQL Server compatibility and operating system-level access", up to 256 TB. [https://learn.microsoft.com/en-us/azure/azure-sql/azure-sql-iaas-vs-paas-what-is-overview?view=azuresql] (updated 2026-11-18)
- S: SQL Database from $5/month (Basic); SQL database in Fabric is a distinct offering. [same URL]
- S: "Each logical partition can store up to 20 GB of data."; physical partition up to 10,000 RU/s and 50 GB. [https://learn.microsoft.com/en-us/azure/cosmos-db/partitioning] (redirected from partitioning-overview; ms.date 2026-02-02)
- S: Partition key can't be changed; choose high cardinality that spreads RU evenly; hierarchical partition keys up to three levels. [same URL]
- S: "reading a single item by its ID and partition key uses one request unit. The item should be about 1 KB in size." [https://learn.microsoft.com/en-us/azure/cosmos-db/request-units]
- S: Throughput modes - provisioned (increments of 100 RU/s), serverless, autoscale. [same URL]
- S: Cosmos DB APIs - "NoSQL, MongoDB, PostgreSQL, Apache Cassandra, Apache Gremlin, and Table"; Azure DocumentDB is a separate service recommended first for MongoDB-compatible apps; "Azure Cosmos DB for MongoDB (RU)" remains. [https://learn.microsoft.com/en-us/azure/cosmos-db/] (choose-api URL redirected here)
- S: "The work performed by transactional systems is often referred to as Online Transactional Processing (OLTP)." ACID explained. [https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/5-transactional-data-processing]
- S: Analytical systems are "read-only (or read-mostly) systems that store vast volumes of historical data"; OLAP model "today more commonly called a semantic model"; medallion bronze/silver/gold; Fabric a "unified software as a service (SaaS) analytics platform"; Databricks uses Delta Lake by default. [https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/6-analytical-processing]

## 7. Microsoft Fabric, OneLake, Synapse, Databricks

- S: Fabric is "delivered as a software-as-a-service (SaaS) platform"; "Each tenant gets one unified OneLake"; OneLake "built on ADLS (Azure Data Lake Storage) Gen2". [https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview] (ms.date 2026-03-18)
- S: "You don't need an Azure account to use Fabric." [same URL]
- S: Workloads listed - Power BI, Databases, Data Factory, Industry Solutions, Real-Time Intelligence, Data Engineering, Data Science, Data Warehouse, Fabric IQ (preview). [same URL]
- S: "Every Fabric tenant comes with a single OneLake instance. You can't delete OneLake or create multiple OneLakes". [https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview] (updated 2026-11-02)
- S: OneLake stores tables in "Delta Parquet or Iceberg format"; hierarchy tenant > workspace > items; workspace sits in a capacity tied to a region; soft delete 7 days by default. [same URL]
- S: Lakehouse stores tables in Delta Lake format; auto-generated SQL analytics endpoint is "read-only"; Tables and Files folders; only Delta tables appear in the SQL endpoint. [https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview] (ms.date 2026-05-07)
- S: Default semantic models no longer auto-created for new lakehouses since Sept 5 2025. [same URL]
- S: Shortcuts are "objects in OneLake that point to other storage locations" and behave like symbolic links. [https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts]
- S: External shortcut targets - Amazon S3, S3 compatible, ADLS Gen2, Azure Blob, Dataverse, Google Cloud Storage, Iceberg, OneDrive and SharePoint; shortcut caching 1-28 days; 100,000 shortcuts per item. [same URL]
- S: Fabric trial - "free access for 60 days"; "configured as either an F4 capacity (4 capacity units) or an F64 capacity (64 capacity units)". [https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-trial] (updated 2026-12-03)
- S: Trial - eligible users can request increase from 4 to 64; up to 1 TB OneLake storage; Copilot and AI experiences not supported; Private Link disabled; no autoscale; up to three SQL databases; new tenants may be limited to F4; content kept 14 days after expiry. [same URL]
- S: Conflict to flag: licenses page still lists "Trial | 64" CUs and says trial "includes F64 capacity equivalent". Trial page (newer, 2026-12-03) is the authority: F4 or F64. [https://learn.microsoft.com/en-us/fabric/enterprise/licenses] (updated 2026-11-10)
- S: F SKUs F2 (2 CU) through F8192 (8192 CU); F64 maps to P1. [same URL]
- S: F capacities - "Azure bills you per second with no commitment, with the option of a yearly capacity reservation"; "Azure bills per second with a one-minute minimum." [same URL]
- S: On F SKUs below F64, Power BI viewers need Pro, PPU or individual trial; F64+ lets Free-license viewers see content. Power BI Premium P SKUs are being retired in favour of F SKUs. [same URL]
- S: Pausing a capacity sums remaining smoothed operations and overages onto the bill; "Resuming your capacity also resumes billing." [https://learn.microsoft.com/en-us/fabric/enterprise/pause-resume] (ms.date 2026-04-20)
- R: "Pause stops compute billing but storage still bills" - pause page does not say storage explicitly; inferred from reservation page below, which says reservation "doesn't cover storage or networking charges".
- S: Fabric reservation - "one or three years"; bought "in one CU increments"; "doesn't cover storage or networking charges"; discount applied hourly, unused hours don't carry over; Synapse dedicated SQL pool reservations can be exchanged for Fabric. [https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/fabric-capacity] (ms.date 2026-09-30)
- R: Licenses page says "yearly" reservation while the reservation page says "one or three years" - cite the reservation page.
- S: Capacity purchase needs the `Microsoft.Fabric` resource provider registered; capacity overage is enabled by default at creation. [https://learn.microsoft.com/en-us/fabric/enterprise/buy-capacity] (ms.date 2026-11-19)
- S: Dataflow Gen2 is low-code Power Query with 300+ transformations; since April 2026 new Gen2 items have CI/CD by default. [https://learn.microsoft.com/en-us/fabric/data-factory/dataflows-gen2-overview]
- S: Ingestion choices - copy activity (50+ connectors), Copy job, Dataflow Gen2 (150+ connectors), Eventstream, Spark (code). [https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-pipeline-dataflow-spark]
- S: Synapse overview page (updated 2025-09-09) carries no retirement banner. [https://learn.microsoft.com/en-us/azure/synapse-analytics/overview-what-is]
- S: Fabric migration page lists Migration Assistant for Fabric Data Warehouse (from Synapse dedicated SQL pools), Synapse Spark migration, Synapse Data Explorer to Eventhouse (preview). [https://learn.microsoft.com/en-us/fabric/fundamentals/migration]
- R: Synapse Data Explorer scheduled retirement Oct 7 2025 (search result only).
- NOT READ: Fabric blog "Microsoft Fabric explained for existing Synapse users" - HTTP 403. [https://blog.fabric.microsoft.com/en-us/blog/microsoft-fabric-explained-for-existing-synapse-users/]
- S: Azure Databricks is "a unified, open analytics platform for building, deploying, sharing, and maintaining enterprise-grade data, analytics, and AI solutions at scale"; Delta Lake, MLflow, Unity Catalog created by Databricks; Lakebase Postgres for OLTP. [https://learn.microsoft.com/en-us/azure/databricks/introduction/]

## 8. Data Factory and Azure Functions (Python)

- S: ADF tip - "Data Factory in Microsoft Fabric is the next generation of Azure Data Factory"; "If you're new to data integration, start with Fabric Data Factory". [https://learn.microsoft.com/en-us/azure/data-factory/introduction] (updated 2026-11-26)
- S: Pipeline is "a logical grouping of activities that performs a unit of work"; activity types: data movement, data transformation, control; components: pipelines, activities, datasets, linked services, data flows, integration runtimes, triggers. [same URL]
- S: "three types of triggers" - Schedule, Tumbling window ("retaining state"), Event-based (storage event, custom event via Event Grid); tumbling window supports backfill, concurrency 1-50, one-to-one with a pipeline. [https://learn.microsoft.com/en-us/azure/data-factory/concepts-pipeline-execution-triggers]
- S: Python model 2.x uses "a decorator-based approach"; functions live in a `function_app.py` file or blueprint; "This model version is recommended for new Python apps." 1.x uses `function.json` and "supports legacy apps". [https://learn.microsoft.com/en-us/azure/azure-functions/functions-reference-python] (ms.date 2026-09-10)
- S: v2 code pattern - `app = func.FunctionApp()` then decorators such as `@app.route`, `@app.timer_trigger`, `@app.schedule`, `@app.blob_input`, `@app.queue_output`; blueprints via `func.Blueprint()` and `app.register_functions(bp)`. [same URL]
- S: Page timer example uses `@app.schedule(schedule="0 */10 * * * *", arg_name="mytimer")` (six-field NCRONTAB, every 10 minutes). [same URL]
- S: SDK type bindings for Python "only available in the Python v2 programming model"; agent bindings in preview. [same URL]
- S: Run locally with `func start` from the project root; local URL shape `http://localhost:7071/api/<function>`. `local.settings.json` is local-only, never published. [same URL]
- S: Core Tools project init for Python v2 - `func init MyProjFolder --worker-runtime python --model V2`; add function `func new --template "<template>" --name <name>`. [https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local] (updated 2026-11-09)
- S: Core Tools v4 is GA; a new "Azure Functions CLI" (func v5) is in Preview. [same URL]
- R: `AzureWebJobsStorage` set to `UseDevelopmentStorage=true` with Azurite for local triggers - the setting name appears on the Core Tools page; the Azurite pairing is from the Azurite connect page; not one verbatim sentence.
- S: Hosting options - Flex Consumption plan (GA), Premium plan, Dedicated plan, Container Apps, Consumption plan (legacy; Windows GA, Linux "Retired"). [https://learn.microsoft.com/en-us/azure/azure-functions/functions-scale] (ms.date 2026-11-09)
- S: "The Consumption plan is a legacy hosting plan. For new serverless function apps, use the Flex Consumption plan." [same URL]
- S: "The option to host function apps on Linux in a Consumption plan is retiring on 30 September 2028." v3 runtime apps on Linux Consumption "stop running after September 30, 2026". [same URL]
- R: Inconsistency on page - table marks Linux Consumption "Retired" while prose gives a 30 September 2028 retirement date. Teach "legacy, use Flex Consumption".
- S: Linux is the only supported OS for the Python stack; Flex Consumption is Linux only, memory sizes 512 MB, 2,048 MB or 4,096 MB, scales out up to 1,000 instances. [same URL]
- S: Timeouts (minutes) - Flex/Premium/Dedicated/Container Apps default 30, max unbounded; Consumption default 5, max 10. HTTP-triggered functions max 230 seconds to respond. [same URL]
- S: Flex Consumption billing "based on number of executions, the memory of instances when they're actively executing functions, plus the cost of any always ready instances". [same URL]

## 9. Key Vault and Python authentication

- S: Key Vault covers Secrets Management, Key Management, Certificate Management. [https://learn.microsoft.com/en-us/azure/key-vault/general/overview] (updated 2026-11-17)
- S: Tiers - Standard "Encrypts data using software libraries validated to FIPS 140 Level 1"; Premium "Offers HSM-protected keys" on "FIPS 140-3 Level 3 validated" HSMs. [same URL]
- S: "Authentication is done via Microsoft Entra ID. Authorization may be done via Azure role-based access control (Azure RBAC) or Key Vault access policy." [same URL]
- NOT READ: soft-delete retention days - not on the overview page; not fetched separately.
- S: "Azure RBAC is the recommended authorization system for the Azure Key Vault data plane." [https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-access-policy] (updated 2026-06-12)
- S: "Starting with API version 2026-02-01, Azure RBAC is also the default access control model for new key vaults". [same URL]
- S: "The access policy model is a legacy authorization system, native to Key Vault". [same URL]
- S: Risk with access policies - Contributor or any role with `Microsoft.KeyVault/vaults/write` "can grant themselves data plane access by configuring a Key Vault access policy." [same URL]
- S: RBAC advantages listed - unified model, centralized, grant right limited to Owner or User Access Administrator, PIM integration, deny assignments. [same URL]
- S: DefaultAzureCredential order (Python): 1 Environment, 2 Workload Identity, 3 Managed Identity, 4 Shared Token Cache (Windows only), 5 Visual Studio Code, 6 Azure CLI, 7 Azure PowerShell, 8 Azure Developer CLI, 9 Interactive browser (off by default), 10 Broker. [https://learn.microsoft.com/en-us/azure/developer/python/sdk/authentication/credential-chains] (ms.date 2026-01-15)
- S: `AZURE_TOKEN_CREDENTIALS` set to `prod` or `dev` excludes developer-tool or deployed-service credentials (azure-identity 1.23.0+); set to a single credential name (1.24.0+). [same URL]
- S: Guidance - once deployed, "replace DefaultAzureCredential with a specific TokenCredential implementation, such as ManagedIdentityCredential." Reasons: debugging, performance, unpredictable behavior. [same URL]

## 10. Microsoft Foundry, Azure OpenAI, Claude in Foundry

- S: Brand evolution table - "Azure AI Studio / Azure AI Foundry" is now "Microsoft Foundry"; "Azure AI Services" is now "Foundry Tools"; portal "Foundry (classic)" vs new "Foundry". [https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry] (updated 2026-12-03)
- S: Also on that table - Assistants API to Responses API (Agents v2); monthly `api-version` to v1 stable routes `/openai/v1/`; hub plus Azure OpenAI plus AI Services to single Foundry resource with projects. [same URL]
- R: Date of the Azure AI Foundry to Microsoft Foundry rename is not stated on the page (reported as Ignite, November 2025).
- S: Foundry offers "more than 10,000 models from Microsoft, OpenAI, Anthropic, Meta, and others". [same URL]
- S: Deployment categories - standard (pay-per-token), provisioned (reserved capacity), batch (discounted async), plus Developer for fine-tuned evaluation. [https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types] (ms.date 2026-08-06)
- S: SKUs - GlobalStandard, GlobalProvisionedManaged, GlobalBatch, DataZoneStandard, DataZoneProvisionedManaged, DataZoneBatch, Standard, ProvisionedManaged, DeveloperTier. [same URL]
- S: "Data stored at rest remains in the designated Azure geography." Global types "May be processed in any Azure region"; Data Zone types process "only within the Microsoft-specified data zone (US, EU, or Asia Pacific (APAC))". [same URL]
- S: "For most workloads, start with Global Standard." Batch is 50% less than Global Standard with 24-hour target turnaround. [same URL]
- S: Default content filter categories - hate, sexual, violence, self-harm across severity levels safe, low, medium, high; "safe" is annotated but not filtered. [https://learn.microsoft.com/en-us/azure/foundry-classic/foundry-models/concepts/content-filter] (ms.date 2026-08-04)
- S: Filtered prompt returns HTTP 400; filtered completion has `finish_reason` = `content_filter`. Turning filters off needs approval (modified content filters form). [same URL]
- S: "For the four core-harm categories, the default Medium blocking level blocks content classified at medium or high severity." User prompt attack detection on by default; document attack detection off by default. [https://learn.microsoft.com/en-us/azure/foundry/guardrails/default-safety-policies] (ms.date 2026-10-08)
- S: Cognitive Services OpenAI User can view resource and deployments, use playgrounds and "Make inference API calls with Microsoft Entra ID"; cannot create or edit deployments, fine-tune, or view keys. [https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/role-based-access-control] (updated 2026-11-17)
- S: Cognitive Services OpenAI Contributor adds create/edit deployments, fine-tuning, dataset upload, stored completions; still cannot view or regenerate keys. [same URL]
- S: Cognitive Services Contributor can view/regenerate keys but cannot make inference calls with Entra ID. [same URL]
- S: Keyless pattern (Python) - `get_bearer_token_provider(DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default")` passed as `api_key` to `OpenAI(base_url=f"{endpoint}/openai/v1/")`. [https://learn.microsoft.com/en-us/azure/developer/ai/get-started-azure-openai-starter-kit] (updated 2026-11-03; old keyless-connections URL redirected here)
- S: For hosted apps, grant the managed identity "Cognitive Services OpenAI User" at the resource scope; "Your developer account's role assignment doesn't automatically grant the hosted app access." [same URL]
- S: Claude models come in two versions - "Hosted on Anthropic infrastructure" and "Hosted on Azure" (all Hosted on Azure models GA). [https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models] (updated 2026-11-24)
- S: Claude in Foundry requires "an Azure Marketplace subscription and bill through Claude Consumption Units (CCU)". [same URL]
- S: Deployment types - Global Standard for all Claude models; Data Zone Standard (US) for selected Hosted on Azure models. [same URL]
- S: Endpoint shape `https://<resource-name>.services.ai.azure.com/anthropic/v1/messages`; Messages and token-counting APIs. [same URL]
- S: "Foundry doesn't provide built-in content filtering for Claude models at deployment time." [same URL]
- R: Model list on the page changes often (it listed Opus, Sonnet, Haiku and newer families on 2026-12-07); do not hard-code model names in the course.

## 11. Cost management

- S: Budgets - "Notifications are triggered when the budget thresholds are exceeded. Resources aren't affected, and your consumption isn't stopped." [https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets] (updated 2026-11-18)
- S: "Cost and usage data is typically available within 8-24 hours and budgets are evaluated against these costs every 24 hours." [same URL]
- S: Up to five thresholds and five emails per budget; actual and forecasted alerts; action groups (subscription and resource group scopes) can trigger automation. [same URL]
- S: Tags are key-value pairs; apply to resources, resource groups, subscriptions, not management groups. [https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources] (ms.date 2025-09-15)
- S: "Resources don't inherit the tags you apply to a resource group or a subscription." Use tag policies to inherit. [same URL]
- S: Use tags to group billing data, for example by cost center; max 50 tag name-value pairs per resource; "Tags are stored as plain text. Do not add sensitive values to tags." [same URL]
- S: Reservations - "one-year or three-year plans"; "up to 72% from pay-as-you-go prices"; "provide a billing discount and don't affect the runtime state of your resources"; pay up front or monthly, same total. [https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/save-compute-costs-reservations] (ms.date 2026-07-17)
- S: Reservation refunds up to $50,000 USD in a 12-month rolling window. [same URL]
- S: Savings plan - fixed hourly spend "for a one-year or three-year term"; "Unused commitment for an hour expires and doesn't roll over"; two types: compute and databases. [https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/savings-plan-overview] (ms.date 2026-10-29)
- S: Savings plans flex across services and regions; reservations "lock in savings for a specific resource, size, and region" with deeper discounts. "Savings plan purchases can't be canceled or refunded." [same URL]
- S: TCO calculator URL now 301-redirects to a Tech Community FinOps blog, which recommends "Azure Migrate business case feature should be the preferred approach" (post June 6 2025, updated April 1 2026). [https://azure.microsoft.com/en-us/pricing/tco/calculator/] -> [https://techcommunity.microsoft.com/blog/finopsblog/understanding-the-total-cost-of-ownership/4419195/]
- R: Whether the TCO calculator is officially retired - the blog does not say; a commenter asks. Teach "use Azure Migrate business case; old TCO link redirects".
- NOT READ: pricing calculator description - page body is JavaScript; only the title "Pricing Calculator | Microsoft Azure" rendered. [https://azure.microsoft.com/en-us/pricing/calculator/]
- S: Fabric PAYG vs reserved - see topic 7 (per-second billing, one-minute minimum; reservation one or three years, CU increments, no storage coverage).

## 12. Azure free account

- S: Free account credit $200 "to use on Azure services within 30 days". [https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account] (read via fetch summarizer; page has no date)
- S: "Free monthly amounts of 20+ popular services for 12 months (new Azure customers only)." [same URL]
- S: "Free monthly amounts of 65+ always-free services." [same URL]
- S: "Move to pay-as-you-go pricing to continue beyond 30 days or after credit is used up"; otherwise "your account and services will be disabled". [same URL]
- R: Pay-as-you-go keeps the free monthly amounts but has no $200 credit (summarizer paraphrase).
- R: No 2025-2026 restructuring of the free account is mentioned on the page; could not confirm any change.
- S: DP-900 module text says "try Azure free for up to 30 days", consistent with the above. [https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/]

---

## Renames and status changes

| Old name | Current name | Evidence | Date |
|---|---|---|---|
| Azure Active Directory | Microsoft Entra ID | R - not stated on what-is-entra page | July 2023 (R) |
| Azure AI Studio / Azure AI Foundry | Microsoft Foundry | S - what-is-foundry brand table | date not on page (R: Nov 2025) |
| Azure AI Services | Foundry Tools | S - what-is-foundry brand table | not stated |
| Foundry portal (hub-based) | Foundry (classic) portal; new Foundry portal | S - what-is-foundry | not stated |
| Assistants API (Agents v0.5/v1) | Responses API (Agents v2) | S - what-is-foundry | not stated |
| AI-900 Azure AI Fundamentals | AI-901 Microsoft Azure AI Fundamentals | S - AI-900 study guide retirement warning; AI-901 guide | 2026-06-30 |
| AI-102 | AI-103 | R - Tech Community blog | 2026-06-30 |
| DP-100 | AI-300 | R - Tech Community blog | 2026-06-01 |
| AZ-204 | AI-200 | R - Tech Community blog | 2026-07-31 |
| AZ-500 | SC-500 | R - Tech Community blog | 2026-08-31 |
| AZ-800 / AZ-801 | AZ-802 | R - Tech Community blog | Sept 2026 (planned) |
| Azure Data Lake Storage Gen2 | Azure Data Lake Storage (Gen2 dropped from page title; a storage account capability) | S - data-lake-storage-introduction | page 2026-07-03 |
| Azure Data Factory | Data Factory in Microsoft Fabric ("next generation") | S - ADF introduction tip | page 2026-11-26 |
| Synapse Data Explorer | Fabric Eventhouse (migration preview) | S - Fabric migration page; R - retirement date | R: 2025-10-07 |
| Classic administrator roles | Azure RBAC roles (fully retired) | S - rbac-and-directory-admin-roles | May 2026 |
| Key Vault access policies (default) | Azure RBAC default for new vaults | S - rbac-access-policy | API version 2026-02-01 |
| Functions Consumption plan | Flex Consumption plan (Consumption = legacy) | S - functions-scale | Linux Consumption retires 2028-09-30 |
| Functions Python v1 model (function.json) | Python v2 decorator model (function_app.py) | S - functions-reference-python | page 2026-09-10 |
| Power BI Premium P SKUs | Fabric F SKUs | S - Fabric licenses page | being retired, date not on page |
| OLAP model / cube | Semantic model | S - DP-900 module unit 6 | not dated |
| Azure Cosmos DB for MongoDB (vCore) | Azure DocumentDB | R - cosmos-db hub names DocumentDB as separate service | not dated |
| Azure Storage Emulator | Azurite | S - storage-use-azurite | not dated |
| TCO calculator | Azure Migrate business case (URL redirects to blog) | S - redirect observed; R - official status | blog updated 2026-04-01 |

## Certification status

As of 2026-12-07:

- **AZ-900 Microsoft Azure Fundamentals - CURRENT.** S: skills measured as of July 20, 2026; cert page last updated 07/20/2026; no retirement notice; course AZ-900T00-A "Introduction to Cloud Infrastructure". Domains 25-30 / 35-40 / 30-35.
- **DP-900 Microsoft Azure Data Fundamentals - CURRENT.** S: skills measured as of July 21, 2026; cert page last updated 07/21/2026; no retirement notice; still schedulable; analytics domain now names Azure Databricks and Microsoft Fabric. Not on the 2026 retirement list (S, blog checked).
- **AI-900 - RETIRED 2026-06-30, 11:59 PM CST.** S: banner on study guide. Replacement **AI-901 "Microsoft Azure AI Fundamentals"** (S: skills as of April 15, 2026), 40-45% AI concepts, 55-60% implementing with Microsoft Foundry, expects Python. R: earned AI-900 certifications stay valid.
- **DP-600 and DP-700 - CURRENT.** S: no retirement notice; DP-600 skills as of October 19, 2026.
- Course design consequence (R, my inference): an "AI fundamentals" module should map to AI-901 and Microsoft Foundry, not AI-900 and "Azure AI Foundry".
