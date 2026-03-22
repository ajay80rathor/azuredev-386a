from fastapi import FastAPI, Request
from models import InstanaEvent
from agent_client import send_event_to_agent
import json

app = FastAPI(
    title="SelfHeal Instana Receiver"
)


@app.get("/health")
def health():
    return {"status": "ok"}


# YOUR EXISTING WEBHOOK
@app.post("/selfheal/process")
async def instana_webhook(request: Request):

    payload = await request.json()

    event = InstanaEvent(**payload)

    formatted = format_instana_event(event)

    thread_id = send_event_to_agent(formatted)

    print("Forwarded to Foundry Agent")

    return {
        "status": "received",
        "thread_id": thread_id
    }


def format_instana_event(event: InstanaEvent):

    issue = event.issue

    return f"""
🚨 Instana Alert Received

Issue ID: {issue.id}
Type: {issue.type}
State: {issue.state}
Severity: {issue.severity}

Text:
{issue.text}

Entity: {issue.entity}
Entity Label: {issue.entityLabel}

Host: {issue.fqdn}
Zone: {issue.availabilityZone}

Metrics:
{issue.metricNames}

Suggestion:
{issue.suggestion}
"""