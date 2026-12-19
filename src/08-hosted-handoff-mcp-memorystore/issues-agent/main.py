from dotenv import load_dotenv
load_dotenv()

import os

from agent_framework import Agent, MCPStreamableHTTPTool
from agent_framework.foundry import (
    A2AHostServer,
    FoundryChatClient,
)

from azure.identity import DefaultAzureCredential

from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentInterface,
    AgentSkill,
)


def create_agent():

    credential = DefaultAzureCredential()

    client = FoundryChatClient(
        project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=credential,
    )

    github_mcp = MCPStreamableHTTPTool(
        name="github-issues",
        url=os.environ["GITHUB_MCP_URL"],
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"
        },
        description="Serveur MCP GitHub pour consulter les issues."
    )

    agent = Agent(
        client=client,
        name="GitHubIssuesAgent",
        instructions="""
        Tu es un spécialiste des issues GitHub.

        Ta mission :
        1. Identifier le dépôt demandé.
        2. Rechercher les issues.
        3. Identifier les issues ouvertes.
        4. Lire leurs titres, descriptions, labels et dates.
        5. Identifier les issues prioritaires.
        6. Retourner un rapport structuré.

        Tu dois utiliser les outils MCP GitHub.
        Tu ne dois jamais inventer une issue.
        Tu travailles uniquement en lecture.
        Si une information est absente, indique-le.
        """,
        tools=[github_mcp],
    )

    return agent


def main():

    agent = create_agent()

    card = AgentCard(
        name="GitHubIssuesAgent",
        description="Agent qui récupère et analyse les issues GitHub.",
        version="1.0.0",
        default_input_modes=["text"],
        default_output_modes=["text"],
        capabilities=AgentCapabilities(streaming=True),
        supported_interfaces=[
            AgentInterface(
                url="http://localhost:8088/a2a",
                protocol_binding="JSONRPC",
                protocol_version="1.0",
            )
        ],
        skills=[
            AgentSkill(
                id="github-issues",
                name="GitHub Issues",
                description="Recherche et analyse des issues GitHub.",
                tags=["github", "issues", "bugs"],
            )
        ],
    )

    server = A2AHostServer(
        agent,
        agent_card=card,
    )

    server.run()


if __name__ == "__main__":
    main()