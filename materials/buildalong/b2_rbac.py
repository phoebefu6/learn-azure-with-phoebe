# Builder session 2: read a built-in role the way Azure does, then ask the bench's evaluator.
# Needs: rbac_eval.py, rbac-fixture.json and roles-2026-12-07.json from the course repo's materials/ folder.
# Usage: python b2_rbac.py <folder holding those three files>
import sys, json, copy
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else ".")
import rbac_eval as R

E = R.load()
role = E.ROLES["Storage Blob Data Reader"]
print("Storage Blob Data Reader", role["id"])
for k in ("actions", "notActions", "dataActions", "notDataActions"):
    print(f"  {k:15s}", role[k])

def ask(who, key, scope, path=None, extra=None):
    op = next(u for u in E.F["universe"] + E.F["cases"] if u["key"] == key)
    r = E.evaluate({"principal": who, "op": op["op"], "plane": op["plane"], "scope": scope, "path": path}, extra)
    print(f"{who:10s} {key:12s} on {E.NODES[scope]['label']:28s} -> {r['verdict']:11s}", r.get("role", r.get("rule", "")))

ask("amara", "BLOB_READ", "ct-phi")       # Contributor + User Access Administrator, no DataActions
ask("jonah", "BLOB_WRITE", "ct-raw")      # Storage Blob Data Contributor on the container
ask("jonah", "SA_DELETE", "st")           # deny assignment from a deployment stack

# a custom role: read the lake, never write it
custom = {"actions": ["Microsoft.Storage/storageAccounts/read", "Microsoft.Storage/storageAccounts/blobServices/containers/read"],
          "notActions": [], "dataActions": ["Microsoft.Storage/storageAccounts/blobServices/containers/blobs/read"],
          "notDataActions": []}
E.ROLES["Brackenmoor Lake Auditor"] = custom
grant = [{"id": "x1", "principal": "lena", "role": "Brackenmoor Lake Auditor", "scope": "st", "condition": None}]
print("-- with the custom role at bmlakeprod --")
ask("lena", "BLOB_READ", "ct-raw", extra=grant)
ask("lena", "BLOB_WRITE", "ct-raw", extra=grant)
ask("lena", "SA_LISTKEYS", "st", extra=grant)
