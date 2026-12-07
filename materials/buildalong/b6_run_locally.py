# Builder session 6: without Core Tools, load function_app.py and call the HTTP function directly.
# Needs: pip install azure-functions==1.26.0   (Core Tools "func start" is the full local host)
import sys, json
sys.path.insert(0, "b6_function")
import azure.functions as func
import function_app

fns = function_app.app.get_functions()   # call once: the SDK validates names on every call
for f in fns:
    trig = f.get_trigger()
    print(f"{f.get_function_name():14s} trigger={type(trig).__name__}")
handler = next(f for f in fns if f.get_function_name() == "ingest_status").get_user_function()
req = func.HttpRequest(method="GET", url="http://localhost:7071/api/ingest-status", params={"day": "2026-11-05"}, body=b"")
resp = handler(req)
print("status", resp.status_code, resp.mimetype)
print(json.loads(resp.get_body()))
