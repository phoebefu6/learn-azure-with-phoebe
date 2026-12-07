<!-- learn-with-phoebe hub banner -->
> ### 📚 Part of [**Learn with Phoebe**](https://phoebefu6.github.io/learn-with-phoebe/)
> The shelf of 183 free, hands-on courses on AI, data, and the craft around them. **[Browse every course ↗](https://phoebefu6.github.io/learn-with-phoebe/)**
<!-- /learn-with-phoebe hub banner -->

# Learn Azure with Phoebe

**Azure for Data & AI Teams**, by Phoebe Fu. Fourteen 45-minute sessions in two tracks:

- **Leader track (6 sessions, no code, no account):** the scope tree under an Entra ID tenant, Entra ID
  as the front door, Azure RBAC down the tree, where the data lives, Microsoft Fabric in one picture,
  and the bill behind every choice, all on a constructed regional clinic network, Brackenmoor Clinics.
- **Builder track (8 sessions, Azure free account + Fabric trial + a laptop):** ADLS Gen2 layout and
  Parquet against Azurite, RBAC as Azure evaluates it, managed identities and Key Vault, Azure SQL and
  Cosmos DB by hand in DuckDB, a Fabric lakehouse with a local Delta table, Data Factory or a Function,
  Microsoft Foundry (formerly Azure AI Foundry) for data teams, ending in a bench.

**The bench** (`courses/b8-the-rbac-and-capacity-bench.html`): an Azure RBAC resolver following
Microsoft's documented evaluation order (deny assignments first, then role assignments unioned down the
scope tree), checked against 33 cases, with an Owner anti-lever and three break buttons; and a Fabric
capacity simulator that runs a constructed clinic day through smoothing and throttling on four capacity
rungs. Python twins of both engines live in `materials/` (`rbac_eval.py`, `cu_ref.py`) and
`materials/compare-canon.py` checks that they agree with the browser engines on every number.

Static site: open `index.html`. No build step for the pages; `materials/build-index.py` writes the
landing page. Fabric prices come from the Azure Retail Prices API on 7 December 2026 and change;
re-verify before relying on them. Brackenmoor Clinics, its tenant, people and workload are constructed.
