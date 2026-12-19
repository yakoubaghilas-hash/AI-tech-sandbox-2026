from dotenv import load_dotenv
load_dotenv()

import os
import asyncio

from agent_framework import Agent
from agent_framework.a2a import A2AAgent
from agent_framework.foundry import (
    FoundryChatClient,
    ResponsesHostServer,
)

from azure.identity import DefaultAzureCredential


async def get_github_issues(question: str) -> str:
    """Appelle l'agent GitHub Issues via A2A."""

    async with A2AAgent(
        url=os.environ["ISSUES_AGENT_URL"]
    ) as issues_agent:

        result = await issues_agent.run(question)

        return result.text


async def get_github_builds(question: str) -> str:
    """Appelle l'agent GitHub Builds via A2A."""

    async with A2AAgent(
        url=os.environ["BUILDS_AGENT_URL"]
    ) as builds_agent:

        result = await builds_agent.run(question)

        return result.text


async def analyze_github(question: str) -> str:
    """Interroge les deux agents en parallèle."""

    issues_task = get_github_issues(question)
    builds_task = get_github_builds(question)

    issues_result, builds_result = await asyncio.gather(
        issues_task,
        builds_task,
        return_exceptions=True,
    )

    if isinstance(issues_result, Exception):
        issues_result = f"Erreur Agent Issues : {issues_result}"

    if isinstance(builds_result, Exception):
        builds_result = f"Erreur Agent Builds : {builds_result}"

    return f"""
    RAPPORT GITHUB

    ==========================
    1. GITHUB ISSUES
    ==========================

    {issues_result}

    ==========================
    2. GITHUB BUILDS
    ==========================

    {builds_result}
    """


def create_agent():

    client = FoundryChatClient(
        project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=DefaultAzureCredential(),
    )

    agent = Agent(
        client=client,
        name="GitHubOrchestrator",
        instructions="""
        Tu es l'orchestrateur d'un système multi-agents GitHub.

        Tu disposes d'une fonction analyze_github.

        Pour chaque demande concernant les issues et les builds :
        1. Appelle analyze_github.
        2. Récupère les résultats des deux agents.
        3. Identifie les anomalies.
        4. Présente un rapport clair et structuré.

        Ne fabrique jamais de données.
        Si un agent ne répond pas, signale son indisponibilité.
        Ne prétends jamais qu'un build est réussi sans preuve.
        """,
        tools=[analyze_github],
    )

    return agent


def main():

    agent = create_agent()

    server = ResponsesHostServer(
        agent=agent,
    )

    server.run()


if __name__ == "__main__":
    main()