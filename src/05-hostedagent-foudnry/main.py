
import os

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import ResponsesHostServer
from azure.identity import DefaultAzureCredential


def main():

    # Récupération du modèle
    model_name = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")

    if not model_name:
        raise RuntimeError(
            "AZURE_AI_MODEL_DEPLOYMENT_NAME est manquant"
        )

    # Connexion au projet Foundry
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]

    credential = DefaultAzureCredential()

    client = FoundryChatClient(
        project_endpoint=project_endpoint,
        model=model_name,
        credential=credential,
    )

    # Définition de l'agent
    agent = Agent(
        client=client,
        instructions="""
        Tu es DemoAgent, un assistant IA professionnel.

        Tes missions :
        - Répondre en français.
        - Expliquer les sujets complexes simplement.
        - Donner des exemples concrets.
        - Structurer tes réponses.
        - Être précis et professionnel.
        - Si tu ne connais pas une réponse,
          indique-le clairement.

        Tu es hébergé dans Microsoft Foundry.
        """,
        default_options={"store": False},
    )

    # Démarrage du serveur Responses
    server = ResponsesHostServer(agent)
    server.run()


if __name__ == "__main__":
    main()
