# Builder session 6: a Python v2 Function App for Brackenmoor ingest (decorators in function_app.py).
import json, logging
import azure.functions as func

app = func.FunctionApp()

@app.route(route="ingest-status", auth_level=func.AuthLevel.FUNCTION)
def ingest_status(req: func.HttpRequest) -> func.HttpResponse:
    day = req.params.get("day", "2026-11-03")
    body = {"day": day, "container": "raw", "path": f"appointments/year={day[:4]}/month={day[5:7]}/day={day[8:]}/"}
    return func.HttpResponse(json.dumps(body), mimetype="application/json", status_code=200)

@app.schedule(schedule="0 30 1 * * *", arg_name="timer", run_on_startup=False)
def nightly_copy(timer: func.TimerRequest) -> None:
    logging.info("nightly copy of the appointments extract starts at 01:30")

@app.blob_trigger(arg_name="blob", path="raw/appointments/{name}", connection="AzureWebJobsStorage")
def on_new_file(blob: func.InputStream) -> None:
    logging.info("new file %s, %d bytes", blob.name, blob.length)
