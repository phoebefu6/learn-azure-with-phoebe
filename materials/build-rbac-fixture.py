"""Builds materials/rbac-fixture.json: the constructed Brackenmoor Clinics tenant for the RBAC bench.
Everything here is CONSTRUCTED except the role definitions (roles-2026-12-07.json, Microsoft's).
Deny assignments use the documented deployment-stack shape (Actions */delete, All Principals,
ExcludePrincipals, DoNotApplyToChildScopes) from the deny-assignments page, read 2026-12-07."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = "Microsoft.Storage/storageAccounts"
OP = {
 "SA_READ": S + "/read", "SA_WRITE": S + "/write", "SA_DELETE": S + "/delete", "SA_LISTKEYS": S + "/listKeys/action",
 "CT_READ": S + "/blobServices/containers/read", "CT_DELETE": S + "/blobServices/containers/delete",
 "BLOB_READ": S + "/blobServices/containers/blobs/read", "BLOB_WRITE": S + "/blobServices/containers/blobs/write",
 "BLOB_DELETE": S + "/blobServices/containers/blobs/delete",
 "RA_WRITE": "Microsoft.Authorization/roleAssignments/write",
 "RG_READ": "Microsoft.Resources/subscriptions/resourceGroups/read",
 "SQL_READ": "Microsoft.Sql/servers/read", "SQL_DB_WRITE": "Microsoft.Sql/servers/databases/write",
 "KV_READ": "Microsoft.KeyVault/vaults/read", "KV_SECRET_GET": "Microsoft.KeyVault/vaults/secrets/getSecret/action",
 "AOAI_CHAT": "Microsoft.CognitiveServices/accounts/OpenAI/deployments/chat/completions/action",
 "AOAI_STORED": "Microsoft.CognitiveServices/accounts/OpenAI/stored-completions/read",
 "AOAI_DEPLOY_WRITE": "Microsoft.CognitiveServices/accounts/deployments/write",
 "AOAI_DEPLOY_DELETE": "Microsoft.CognitiveServices/accounts/deployments/delete",
}
DATA = {"BLOB_READ", "BLOB_WRITE", "BLOB_DELETE", "KV_SECRET_GET", "AOAI_CHAT", "AOAI_STORED"}
nodes = [
 ("root", None, "Tenant root group (brackenmoor.example)", "mg"),
 ("mg-platform", "root", "management group platform", "mg"),
 ("mg-data", "root", "management group data", "mg"),
 ("mg-sandbox", "root", "management group sandbox", "mg"),
 ("sub-data-prod", "mg-data", "subscription bm-data-prod", "sub"),
 ("sub-bi-prod", "mg-data", "subscription bm-bi-prod", "sub"),
 ("sub-data-dev", "mg-sandbox", "subscription bm-data-dev", "sub"),
 ("rg-lake", "sub-data-prod", "rg-lake (prod)", "rg"),
 ("rg-sql", "sub-data-prod", "rg-sql (prod)", "rg"),
 ("rg-ai", "sub-data-prod", "rg-ai (prod)", "rg"),
 ("rg-lake-dev", "sub-data-dev", "rg-lake (dev)", "rg"),
 ("st", "rg-lake", "storage account bmlakeprod", "res"),
 ("ct-raw", "st", "container raw", "child"),
 ("ct-curated", "st", "container curated", "child"),
 ("ct-phi", "st", "container phi", "child"),
 ("st-dev", "rg-lake-dev", "storage account bmlakedev", "res"),
 ("sql", "rg-sql", "Azure SQL server bm-appts", "res"),
 ("kv", "rg-ai", "key vault bm-kv", "res"),
 ("aoai", "rg-ai", "Azure OpenAI bm-aoai", "res"),
 ("dep", "aoai", "deployment letters-gpt", "child"),
]
groups = {"platform-admins": ["amara"], "data-eng": ["jonah"], "bi-analysts": ["lena"],
          "ai-team": ["kofi"], "lake-readers": ["lena", "ai-team"], "contractors": ["ravi"]}
COND = ("((!(ActionMatches{'Microsoft.Storage/storageAccounts/blobServices/containers/blobs/read'})) OR "
        "(@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:name] StringEquals 'phi' AND "
        "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers/blobs:path] StringStartsWith 'letters/'))")
assign = [
 ("a01", "platform-admins", "Contributor", "mg-data", None),
 ("a02", "amara", "User Access Administrator", "sub-data-prod", None),
 ("a03", "data-eng", "Contributor", "rg-lake", None),
 ("a04", "data-eng", "Storage Blob Data Contributor", "ct-raw", None),
 ("a05", "data-eng", "Storage Blob Data Reader", "st", None),
 ("a06", "bi-analysts", "Reader", "sub-bi-prod", None),
 ("a07", "lake-readers", "Storage Blob Data Reader", "ct-curated", None),
 ("a08", "ai-team", "Reader", "rg-ai", None),
 ("a09", "ai-team", "Cognitive Services OpenAI User", "aoai", None),
 ("a10", "kofi", "Cognitive Services OpenAI Contributor", "rg-ai", None),
 ("a11", "mi-ingest", "Storage Blob Data Contributor", "ct-raw", None),
 ("a12", "mi-ingest", "Key Vault Secrets User", "kv", None),
 ("a13", "mi-letters", "Cognitive Services OpenAI User", "aoai", None),
 ("a14", "mi-letters", "Storage Blob Data Reader", "st", COND),
 ("a15", "contractors", "Contributor", "sub-data-dev", None),
 ("a16", "contractors", "Reader", "rg-lake", None),
]
deny = [
 {"id": "d1", "name": "stack lake-guard (denyDelete)", "scope": "st", "actions": ["*/delete"], "notActions": [],
  "dataActions": [], "notDataActions": [], "principals": ["*"], "exclude": ["platform-admins"], "doNotApplyToChildScopes": True},
 {"id": "d2", "name": "stack ai-guard (denyDelete, child scopes)", "scope": "aoai", "actions": ["*/delete"], "notActions": [],
  "dataActions": [], "notDataActions": [], "principals": ["*"], "exclude": [], "doNotApplyToChildScopes": False},
]
A, D, N = "allow", "deny", "not-granted"
cases = [
 ("jonah", "SA_READ", "st", None, A, "Contributor on rg-lake inherits down to the storage account (scope is parent-child)."),
 ("jonah", "BLOB_WRITE", "ct-raw", None, A, "Storage Blob Data Contributor on container raw grants blobs/write (a DataAction)."),
 ("jonah", "BLOB_WRITE", "ct-curated", None, N, "Only Storage Blob Data Reader reaches curated; it has no blobs/write."),
 ("jonah", "BLOB_READ", "ct-curated", None, A, "Storage Blob Data Reader at the account inherits to every container."),
 ("jonah", "SA_DELETE", "st", None, D, "The lake-guard deny assignment (*/delete) at the account blocks it even though Contributor allows it."),
 ("jonah", "CT_DELETE", "ct-raw", None, A, "lake-guard has DoNotApplyToChildScopes, so the container below it is not covered."),
 ("jonah", "RA_WRITE", "rg-lake", None, N, "Contributor's NotActions subtract Microsoft.Authorization/*/Write."),
 ("amara", "RA_WRITE", "rg-lake", None, A, "NotActions is not a deny: User Access Administrator grants it, the union allows it."),
 ("amara", "SA_DELETE", "st", None, A, "platform-admins is an excluded principal on lake-guard; Contributor on mg-data allows delete."),
 ("amara", "BLOB_READ", "ct-phi", None, N, "Contributor and User Access Administrator have no DataActions: control plane is not data plane."),
 ("amara", "AOAI_DEPLOY_DELETE", "dep", None, D, "ai-guard applies to child scopes, so the deployment under bm-aoai is protected."),
 ("lena", "RG_READ", "sub-bi-prod", None, A, "Reader (*/read) on bm-bi-prod."),
 ("lena", "SA_READ", "st", None, N, "Reader sits on bm-bi-prod; nothing reaches bm-data-prod."),
 ("lena", "BLOB_READ", "ct-curated", None, A, "lake-readers holds Storage Blob Data Reader on curated."),
 ("lena", "BLOB_READ", "ct-raw", None, N, "No data role reaches container raw."),
 ("kofi", "BLOB_READ", "ct-curated", None, A, "Transitive groups: kofi is in ai-team, ai-team is in lake-readers."),
 ("kofi", "AOAI_CHAT", "aoai", None, A, "Cognitive Services OpenAI User grants deployments/chat/completions/action."),
 ("kofi", "AOAI_STORED", "aoai", None, A, "OpenAI User's NotDataActions exclude stored-completions/read, but OpenAI Contributor (OpenAI/*) grants it."),
 ("kofi", "AOAI_DEPLOY_WRITE", "aoai", None, A, "OpenAI Contributor on rg-ai includes accounts/deployments/write."),
 ("kofi", "AOAI_DEPLOY_DELETE", "dep", None, D, "OpenAI Contributor allows deployments/delete, the ai-guard deny assignment blocks it."),
 ("mi-ingest", "BLOB_WRITE", "ct-raw", None, A, "The pipeline's user-assigned identity holds Storage Blob Data Contributor on raw."),
 ("mi-ingest", "KV_SECRET_GET", "kv", None, A, "Key Vault Secrets User grants secrets/getSecret/action (a DataAction)."),
 ("mi-ingest", "KV_READ", "kv", None, N, "Key Vault Secrets User has no control-plane Actions at all."),
 ("mi-letters", "BLOB_READ", "ct-phi", "letters/2026/11/clinic-04.txt", A, "ABAC condition true: container phi and path starts with letters/."),
 ("mi-letters", "BLOB_READ", "ct-phi", "labs/2026/11/panel-17.parquet", N, "ABAC condition false: the path is not under letters/, so this assignment grants nothing."),
 ("mi-letters", "BLOB_READ", "ct-curated", "letters/2026/11/summary.txt", N, "ABAC condition false: container name is curated, not phi."),
 ("mi-letters", "AOAI_CHAT", "aoai", None, A, "The app's system-assigned identity calls the model with OpenAI User."),
 ("mi-letters", "AOAI_STORED", "aoai", None, N, "OpenAI User alone: stored-completions/read sits in NotDataActions."),
 ("ravi", "SQL_DB_WRITE", "sql", None, N, "Contractors are Contributor on bm-data-dev only."),
 ("ravi", "SA_READ", "st", None, A, "Contractors hold Reader on rg-lake (prod)."),
 ("ravi", "SA_WRITE", "st-dev", None, A, "Contributor on bm-data-dev inherits to bmlakedev."),
 ("ravi", "SA_DELETE", "st-dev", None, A, "No deny assignment covers the dev subscription."),
 ("amara", "SA_LISTKEYS", "st", None, A, "Contributor includes listKeys/action: the account key path to data that disabling Shared Key closes."),
]
universe = [
 ("SA_READ", "st"), ("SA_WRITE", "st"), ("SA_DELETE", "st"), ("SA_LISTKEYS", "st"),
 ("CT_READ", "ct-raw"), ("CT_READ", "ct-phi"), ("CT_DELETE", "ct-raw"),
 ("BLOB_READ", "ct-raw"), ("BLOB_READ", "ct-curated"), ("BLOB_READ", "ct-phi"), ("BLOB_WRITE", "ct-raw"), ("BLOB_DELETE", "ct-raw"),
 ("RA_WRITE", "sub-data-prod"), ("RG_READ", "rg-sql"),
 ("SQL_READ", "sql"), ("SQL_DB_WRITE", "sql"),
 ("KV_READ", "kv"), ("KV_SECRET_GET", "kv"),
 ("AOAI_CHAT", "aoai"), ("AOAI_STORED", "aoai"), ("AOAI_DEPLOY_WRITE", "aoai"), ("AOAI_DEPLOY_DELETE", "dep"),
]
def op(k): return {"key": k, "op": OP[k], "plane": "data" if k in DATA else "control"}
fx = {
 "_note": "CONSTRUCTED Brackenmoor Clinics tenant. Role definitions are Microsoft's (roles-2026-12-07.json).",
 "nodes": [{"id": i, "parent": p, "label": l, "kind": k} for i, p, l, k in nodes],
 "groups": groups,
 "principals": ["amara", "jonah", "lena", "kofi", "ravi", "mi-ingest", "mi-letters"],
 "assignments": [{"id": i, "principal": p, "role": r, "scope": s, "condition": c} for i, p, r, s, c in assign],
 "deny": deny,
 "cases": [dict(id="c%02d" % (n + 1), principal=p, scope=s, path=path, expect=e, doc=d, **op(k)) for n, (p, k, s, path, e, d) in enumerate(cases)],
 "universe": [dict(scope=s, **op(k)) for k, s in universe],
 "antilever": {"principal": "lena", "role": "Owner", "scope": "sub-data-prod", "case": "c13", "holds": "c15", "deny_holds": None},
}
# the case that shows a deny assignment still beats Owner: lena SA_DELETE on st is not in the table, so add it as a probe
fx["antilever"]["deny_probe"] = dict(principal="lena", scope="st", path=None, **op("SA_DELETE"))
json.dump(fx, open(os.path.join(H, "rbac-fixture.json"), "w"), indent=1)
print(len(fx["cases"]), "cases,", len(fx["universe"]), "universe ops")
