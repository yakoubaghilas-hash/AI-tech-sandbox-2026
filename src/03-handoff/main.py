
import asyncio
import os
import traceback

from dotenv import load_dotenv
from azure.identity import AzureCliCredential

from agent_framework import Agent, AgentResponse, Message
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import (
    HandoffAgentUserRequest,
    HandoffBuilder,
)

# Charger les variables du fichier .env
load_dotenv()


async def main():

    print("=== CONTOSO IT HANDOFF ===", flush=True)

    try:
        # 1. Connexion à Azure AI Foundry
        print("[1] Connexion à Foundry...", flush=True)

        client = FoundryChatClient(
            project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
            model=os.environ["FOUNDRY_MODEL"],
            credential=AzureCliCredential(),
        )

        # 2. Création du Triage Agent
        triage_agent = Agent(
            client=client,
            name="triage_agent",
            instructions="""
            Tu es le coordinateur du support IT Contoso.

            Analyse chaque demande.

            Si le problème concerne le Wi-Fi, Internet,
            le réseau, le DNS ou le VPN :
            utilise le transfert vers network_agent.

            Si le problème concerne un ordinateur,
            un écran, un clavier ou une souris :
            utilise le transfert vers hardware_agent.

            Tu dois transférer les demandes spécialisées
            au bon agent. Ne réponds pas à leur place.
            """,
            require_per_service_call_history_persistence=True,
        )

        # 3. Création du Network Agent
        network_agent = Agent(
            client=client,
            name="network_agent",
            instructions="""
            Tu es un expert réseau chez Contoso.

            Tu traites les problèmes de Wi-Fi,
            connexion Internet, DNS, réseau et VPN.

            Propose un diagnostic étape par étape.
            Réponds en français.
            """,
            require_per_service_call_history_persistence=True,
        )

        # 4. Création du Hardware Agent
        hardware_agent = Agent(
            client=client,
            name="hardware_agent",
            instructions="""
            Tu es un expert matériel informatique chez Contoso.

            Tu traites les problèmes de PC,
            écran, clavier, souris et périphériques.

            Propose des solutions concrètes.
            Réponds en français.
            """,
            require_per_service_call_history_persistence=True,
        )

        print("[2] Les trois agents sont créés.", flush=True)

        # 5. Construction du workflow Handoff
        workflow = (
            HandoffBuilder(
                name="contoso_it_handoff",
                participants=[
                    triage_agent,
                    network_agent,
                    hardware_agent,
                ],
            )
            .with_start_agent(triage_agent)
            .build()
        )

        print("[3] Workflow Handoff construit.", flush=True)

        # 6. Question utilisateur
        question = "Je n'arrive plus à me connecter au Wi-Fi."

        print(f"\nUtilisateur : {question}\n", flush=True)

        # 7. Exécution et affichage des événements
        async for event in workflow.run(question, stream=True):

            if event.type == "handoff_sent":
                print(
                    f"\n[HANDOFF] {event.data.source}"
                    f" -> {event.data.target}\n",
                    flush=True,
                )

            elif event.type == "output":

                data = event.data

                if isinstance(data, AgentResponse):
                    for message in data.messages:
                        if message.text:
                            speaker = (
                                message.author_name or message.role
                            )
                            print(
                                f"{speaker}: {message.text}",
                                flush=True,
                            )

                elif isinstance(data, list):
                    for message in data:
                        if isinstance(message, Message) and message.text:
                            speaker = (
                                message.author_name or message.role
                            )
                            print(
                                f"{speaker}: {message.text}",
                                flush=True,
                            )

            elif event.type == "request_info":
                if isinstance(data := event.data, HandoffAgentUserRequest):
                    print(
                        "\n[Le workflow attend une nouvelle réponse utilisateur.]",
                        flush=True,
                    )

                    for message in data.agent_response.messages:
                        if message.text:
                            speaker = (
                                message.author_name or message.role
                            )
                            print(
                                f"{speaker}: {message.text}",
                                flush=True,
                            )

        print("\n=== FIN DU WORKFLOW ===", flush=True)

    except Exception as error:
        print("\n[ERREUR]", repr(error), flush=True)
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
