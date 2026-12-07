"""Writes index.html. Session cards, paths and the knowledge map data come from one list;
the map data is serialised with json.dumps (never an f-string). Run: python build-index.py index-style.txt"""
import json, os, sys, html
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1] if len(sys.argv) > 1 else "index-style.txt")).read()

LEADER = [
  ("a1-what-azure-is-to-a-data-team.html", "🗺️", "What Azure is to a data team", "#34D399",
   "The Entra ID tenant, management groups, subscriptions and resource groups, where the bill and access meet, regions and zones, the one cross-cloud name map, and the meters.",
   "start", ["Scope tree", "The meters"]),
  ("a2-entra-id-is-the-front-door.html", "🚪", "Entra ID is the front door", "#34D399",
   "Users, groups, service principals and managed identities, MFA and Conditional Access, and why Entra roles and Azure roles are two separate systems.",
   None, ["Managed identities", "Two role systems"]),
  ("a3-who-can-do-what-and-where.html", "🔐", "Who can do what, and where", "#FBBF24",
   "Azure RBAC: assignments down the scope tree, the additive union, NotActions that are not a deny, deny assignments first, control plane against data plane, and what Azure Policy is not.",
   None, ["Deny first", "Data plane"]),
  ("a4-where-the-data-lives.html", "🗄️", "Where the data lives", "#FBBF24",
   "OLTP against analytics, the Azure SQL family, Cosmos DB and its partition key, and a storage account with the hierarchical namespace switched on.",
   None, ["SQL or Cosmos DB", "Partition key"]),
  ("a5-fabric-in-one-picture.html", "🧩", "Fabric in one picture", "#FB923C",
   "OneLake, workspaces and items, capacity units as the one meter, smoothing and throttling, and where Synapse and Azure Databricks still sit.",
   None, ["OneLake", "Capacity units"]),
  ("a6-the-bill-behind-every-choice.html", "🧾", "The bill behind every choice", "#F87171",
   "Budgets that alarm but never stop, tags that do not inherit, reservations and savings plans, Fabric pay-as-you-go and pausing, and the constructed clinic network's platform on one page.",
   "capstone", ["Budgets and tags", "Platform on a page"]),
]
BUILDER = [
  ("b1-adls-gen2-layout-and-parquet.html", "🧱", "ADLS Gen2 layout and Parquet", "#34D399",
   "Storage accounts, the hierarchical namespace, access tiers, lifecycle rules and redundancy, with hive-style Parquet folders written to Azurite on a laptop.",
   "start", ["Access tiers", "Hive layout"]),
  ("b2-rbac-as-azure-evaluates-it.html", "🛂", "RBAC as Azure evaluates it", "#34D399",
   "Built-in role JSON read line by line, a data-plane role against Contributor, a custom role, and the resolver run on a laptop.",
   None, ["Role JSON", "Custom roles"]),
  ("b3-managed-identities-and-key-vault.html", "🗝️", "Managed identities and Key Vault", "#FBBF24",
   "No secrets in code: the DefaultAzureCredential chain walked on a laptop, managed identities to storage and Key Vault, and RBAC over access policies.",
   None, ["Credential chain", "Key Vault RBAC"]),
  ("b4-azure-sql-and-cosmos-db-by-hand.html", "🗃️", "Azure SQL and Cosmos DB by hand", "#FBBF24",
   "The same 20,000 constructed appointments as rows and as documents, run in DuckDB, and three partition keys measured against each other.",
   None, ["Rows vs documents", "Hot partitions"]),
  ("b5-a-fabric-lakehouse-in-the-trial.html", "🏞️", "A Fabric lakehouse in the trial", "#FB923C",
   "The Fabric trial as it stands, a lakehouse, shortcuts and the read-only SQL endpoint, and a Delta table written and time-travelled locally.",
   None, ["Delta log", "Shortcuts"]),
  ("b6-data-factory-or-a-function.html", "⚙️", "Data Factory or a Function", "#FB923C",
   "Pipelines, activities and triggers against an Azure Function in the Python v2 model, with the function's HTTP handler called locally.",
   None, ["Triggers", "Python v2 model"]),
  ("b7-microsoft-foundry-for-data-teams.html", "🤖", "Microsoft Foundry for data teams", "#FB923C",
   "Microsoft Foundry (formerly Azure AI Foundry), deployment types and where data is processed, default content filters, and keyless calls with a managed identity.",
   None, ["Deployment types", "Keyless calls"]),
  ("b8-the-rbac-and-capacity-bench.html", "🎛️", "The RBAC and capacity bench", "#F87171",
   "An Azure RBAC resolver checked against 33 cases, with an Owner anti-lever and three break buttons, beside a Fabric capacity simulator on a constructed clinic day.",
   "capstone", ["RBAC resolver", "Capacity ladder"]),
]

def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, flag, _) in enumerate(rows, 1):
        label = f"{track} session {i}" + (" · start here" if flag == "start" else "")
        meta = ""
        if flag == "start":
            meta = '\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        elif flag == "capstone":
            meta = f'\n        <span class="meta"><span class="pill amber">the {track.lower()} capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{label}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)

SHORT = {"What Azure is to a data team": "What Azure is", "Entra ID is the front door": "Entra ID",
         "Who can do what, and where": "Who can do what", "Where the data lives": "Where data lives",
         "Fabric in one picture": "Fabric", "The bill behind every choice": "The bill",
         "ADLS Gen2 layout and Parquet": "Lake layout", "RBAC as Azure evaluates it": "RBAC evaluated",
         "Managed identities and Key Vault": "Identity + Key Vault", "Azure SQL and Cosmos DB by hand": "SQL + Cosmos DB",
         "A Fabric lakehouse in the trial": "Lakehouse", "Data Factory or a Function": "Factory or Function",
         "Microsoft Foundry for data teams": "Foundry", "The RBAC and capacity bench": "The bench"}
mm = {"title": "Azure for\nData & AI Teams", "centerColor": "#003E73", "sessions": []}
for rows in (LEADER, BUILDER):
    for f, icon, title, diff, blurb, flag, concepts in rows:
        mm["sessions"].append({"label": SHORT.get(title, title), "href": "courses/" + f, "color": diff,
                               "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})

L = lambda i: "courses/" + LEADER[i - 1][0]
B = lambda i: "courses/" + BUILDER[i - 1][0]
def path(name, steps, note):
    parts = []
    for i, (href, lab) in enumerate(steps):
        if i: parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="{href}">{lab}</a>')
    return f'      <div class="path"><b>{name}</b>\n' + "\n".join(parts) + f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on Microsoft Azure for data and AI teams: the scope tree and Entra ID, Azure RBAC as Microsoft evaluates it, where the data lives, Microsoft Fabric and its capacity meter, the bill, and Microsoft Foundry, ending in a bench with an RBAC resolver and a Fabric capacity simulator.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Azure for Data &amp; AI Teams - Learn with Phoebe">
<meta property="og:description" content="Owner on a subscription takes an analyst from 1 to 13 of 22 operations and still cannot read one blob. A month-end close on a shared F64 rejects 1,379 report queries.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-azure-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-azure-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Azure for Data &amp; AI Teams - Learn with Phoebe">
<meta name="twitter:description" content="Entra ID, Azure RBAC, ADLS, Azure SQL, Cosmos DB, Fabric and Foundry for data teams, with a bench that computes access and capacity.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-azure-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Azure with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=6">
{STYLE}
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data Engineering</div>
    <h1>Azure for <span class="accent">Data &amp; AI Teams</span></h1>
    <p class="sub">Azure is a tree of scopes under one Entra ID tenant, where the subscription carries the bill and every role assignment flows down, and Microsoft Fabric bills a whole data platform through one capacity meter. Six leader sessions teach a data leader to read that in every proposal and every bill, with no code and no account. Eight builder sessions do the work with an Azure free account, the Fabric trial and a laptop, on the constructed Brackenmoor Clinics, and end in a bench that resolves access the way Microsoft documents it and simulates a Fabric capacity through a month-end close.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="33">33</b><span>RBAC cases on the bench</span></div>
      <div class="stat"><b data-count="10">10</b><span>built-in roles, verbatim</span></div>
      <div class="stat"><b data-count="7">7</b><span>build-alongs really run</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code, no account</span></h2>
      <p class="plede">For data and AI leaders, managers and architects who sign off on cloud plans and bills. Which subscription the work lives in, who may touch it, where the data sits, what Fabric is, and where the bill comes from.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔬 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, free account, Fabric trial and a laptop</span></h2>
      <p class="plede">Python run locally against Azurite, DuckDB and Delta, with the bench's own engines. Anything that needs an Azure subscription or the Fabric trial is shown and labelled, never assumed.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Builder")}
    </div>
    <p class="bench-link"><a href="courses/b8-the-rbac-and-capacity-bench.html#bench">🎛️ Open the RBAC and capacity bench →</a></p>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same platform. Each track starts at its own session 1, because the scope tree and the meters are what make the rest arguable.</p>
{path("💼 I sign off on the cloud plan", [(L(1), "L1"), (L(3), "L3"), (L(5), "L5"), (L(6), "L6")], "the tree, who can do what, Fabric, then the bill")}
{path("🤖 I am putting AI on Azure", [(L(1), "L1"), (L(2), "L2"), (B(3), "B3"), (B(7), "B7"), (B(8), "B8")], "the tree, identities, keyless access, Foundry, then the bench")}
{path("🔬 I build the lake", [(B(1), "B1"), (B(2), "B2"), (B(4), "B4"), (B(5), "B5"), (B(8), "B8")], "layout, RBAC, SQL and documents, the lakehouse, then the bench")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">Pages about cloud bills and permissions should be exact about which of their own numbers are computed, which are priced, and which are modelled.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>Role definitions</td><td>Microsoft's own JSON for ten built-in roles, copied verbatim from the built-in roles reference on 7 December 2026</td></tr>
      <tr><td>The RBAC resolver</td><td>Written to Microsoft's documented evaluation order, deny assignments first, then the union of role assignments down the scope tree; checked against 33 cases in the browser and in Python, and shown failing when deliberately broken</td></tr>
      <tr><td>The capacity simulator</td><td>Follows Microsoft's documented Fabric smoothing and throttling rules; a Python reference reproduces every ladder number. Interactive smoothing is modelled at the 5-minute minimum</td></tr>
      <tr><td>Every price</td><td>Fabric capacity pay-as-you-go in East US from the Azure Retail Prices API on 7 December 2026, with the date on the widget. Prices change: re-verify before relying on them</td></tr>
      <tr><td>Builder outputs</td><td>Laptop steps (Azurite, the Azure Storage and Identity SDKs, DuckDB, deltalake, azure-functions) were really run, versions named. Anything that needs a subscription or the Fabric trial is marked "expected, your numbers will differ"</td></tr>
      <tr><td>Brackenmoor Clinics</td><td>Constructed: a fictional regional network of outpatient clinics, its tenant, people, data and Fabric workload</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-azure-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-aws-with-phoebe/">AWS ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-gcp-with-phoebe/">GCP ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-databricks-with-phoebe/">Databricks ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-data-access-control-with-phoebe/">Data Access Control ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=2, ensure_ascii=False)};
</script>
<script src="assets/app.js?v=3"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w").write(PAGE)
print("index.html written", len(PAGE))
