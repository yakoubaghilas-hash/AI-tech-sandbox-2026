import asyncio
import os

from dotenv import load_dotenv
from azure.identity import AzureCliCredential
from agent_framework.foundry import FoundryAgent


load_dotenv()


async def main():

    # 1. Récupérer la configuration
    project_endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
    agent_name = os.getenv("FOUNDRY_AGENT_NAME")
    agent_version = os.getenv("FOUNDRY_AGENT_VERSION")

    # 2. Se connecter à l'agent existant dans Foundry
    agent = FoundryAgent(
        project_endpoint=project_endpoint,
        agent_name=agent_name,
        agent_version=agent_version,
        credential=AzureCliCredential(),
    )

    # 3. Envoyer une question à l'agent
    question = "Quels sont les horaires du support informatique Contoso ?"

    print(f"\nUtilisateur : {question}")

    result = await agent.run(question)

    # 4. Afficher la réponse
    print(f"\nAgent IT Support : {result}")


if __name__ == "__main__":
    asyncio.run(main())
