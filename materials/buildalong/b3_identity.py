# Builder session 3: watch DefaultAzureCredential walk its chain on a laptop with nothing signed in.
# Needs: pip install azure-identity==1.27.1
import os, logging
from azure.identity import DefaultAzureCredential, CredentialUnavailableError
from azure.core.exceptions import ClientAuthenticationError

logging.getLogger("azure.identity").setLevel(logging.CRITICAL)  # keep the warning log quiet; we print the chain ourselves
for k in ["AZURE_CLIENT_ID", "AZURE_TENANT_ID", "AZURE_CLIENT_SECRET", "AZURE_TOKEN_CREDENTIALS"]:
    os.environ.pop(k, None)

def try_chain(label, **kw):
    cred = DefaultAzureCredential(**kw)
    try:
        cred.get_token("https://storage.azure.com/.default")
        print(label, "-> got a token")
    except (CredentialUnavailableError, ClientAuthenticationError) as e:
        lines = [l.strip() for l in str(e).splitlines() if l.strip()]
        print(label, "->", type(e).__name__)
        for l in lines:
            if ":" in l and "Credential" in l.split(":")[0]:
                print("   ", l.split(":")[0])

# 1. the whole chain, skipping the slow managed identity probe on a laptop
try_chain("default chain, managed identity excluded", exclude_managed_identity_credential=True)
# 2. what a deployed app should use instead of the whole chain
os.environ["AZURE_TOKEN_CREDENTIALS"] = "dev"
try_chain("AZURE_TOKEN_CREDENTIALS=dev (developer tools only)")
