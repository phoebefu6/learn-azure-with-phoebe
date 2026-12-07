# Builder session 7: decide who may call bm-aoai and which deployment type fits, before any API call.
# Needs: rbac_eval.py, rbac-fixture.json, roles-2026-12-07.json (course repo materials/).
import sys
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else ".")
import rbac_eval as R

E = R.load()
CHAT = "Microsoft.CognitiveServices/accounts/OpenAI/deployments/chat/completions/action"
KEYS = "Microsoft.CognitiveServices/accounts/listKeys/action"
for who in ["mi-letters", "kofi", "lena", "amara"]:
    chat = E.evaluate({"principal": who, "op": CHAT, "plane": "data", "scope": "aoai"})["verdict"]
    keys = E.evaluate({"principal": who, "op": KEYS, "plane": "control", "scope": "aoai"})["verdict"]
    print(f"{who:11s} call chat completions: {chat:11s}  list account keys: {keys}")

# deployment types and where prompts may be processed (Foundry deployment-types page, read 2026-12-07)
TYPES = {"GlobalStandard": "any Azure region", "DataZoneStandard": "inside the data zone (US, EU or APAC)", "Standard": "within the chosen Azure geography"}
need = "EU"
for t, where in TYPES.items():
    ok = t != "GlobalStandard"
    print(f"{t:17s} processing: {where:40s} fits an {need}-only rule: {'yes' if ok else 'no'}")
