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
        name="github-builds",
        url=os.environ["GITHUB_MCP_URL"],
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"
        },
        description="Serveur MCP GitHub pour consulter GitHub Actions."
    )

    agent = Agent(
        client=client,
        name="GitHubBuildsAgent",
        instructions="""
        Tu es un spécialiste CI/CD et GitHub Actions.

        Ta mission :
        1. Identifier le dépôt GitHub.
        2. Consulter les workflows.
        3. Récupérer les dernières exécutions.
        4. Identifier les builds réussis.
        5. Identifier les builds échoués.
        6. Identifier les builds en cours.
        7. Donner le nom du workflow et le lien de l'exécution.

        Tu dois utiliser les outils MCP GitHub.
        Tu ne dois jamais inventer un résultat de build.
        Tu travailles uniquement en lecture.
        """,
        tools=[github_mcp],
    )

    return agent


def main():

    agent = create_agent()

    card = AgentCard(
        name="GitHubBuildsAgent",
        description="Agent de surveillance des builds GitHub Actions.",
        version="1.0.0",
        default_input_modes=["text"],
        default_output_modes=["text"],
        capabilities=AgentCapabilities(streaming=True),
        supported_interfaces=[
            AgentInterface(
                url="http://localhost:8089/a2a",
                protocol_binding="JSONRPC",
                protocol_version="1.0",
            )
        ],
        skills=[
            AgentSkill(
                id="github-builds",
                name="GitHub Builds",
                description="Surveillance des workflows et builds GitHub Actions.",
                tags=["github", "actions", "builds", "ci-cd"],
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