import os

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

from app.agent.instructions import SYSTEM_INSTRUCTIONS
from app.agent.context import BUSINESS_CONTEXT
from app.tools.tickets import create_ticket


def build_agent():

    client = FoundryChatClient(
        project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        model=os.environ["FOUNDRY_MODEL"],
        credential=AzureCliCredential()
    )

    agent = Agent(
        client=client,
        name="ITSupportAgent",
        instructions=SYSTEM_INSTRUCTIONS + "\n" + BUSINESS_CONTEXT,
        tools=[create_ticket]
    )

    return agent