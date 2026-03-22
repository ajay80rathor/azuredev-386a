import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

PROJECT_ENDPOINT = os.getenv("PROJECT_ENDPOINT")
AGENT_ID = os.getenv("AGENT_ID")

client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential()
)


def send_event_to_agent(event_text: str):

    # Create thread
    thread = client.agents.threads.create()

    # Send message
    client.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content=event_text
    )

    # Run agent
    run = client.agents.runs.create(
        thread_id=thread.id,
        agent_id=AGENT_ID
    )

    return thread.id