github-monitoring-project/
│
├── orchestrator/
│   ├── agent.py
│   └── instructions.md
│
├── issues-agent/
│   ├── agent.py
│   └── instructions.md
│
├── builds-agent/
│   ├── agent.py
│   └── instructions.md
│
└── configuration/
    └── agents.yaml 


---

MCP : connexion GitHub
Nous allons utiliser le serveur GitHub MCP :
https://api.githubcopilot.com/mcp

---

A2A : communication entre les agents
L'Orchestrator utilisera les endpoints A2A des deux agents spécialisés.

Attention : pour les Hosted Agents, il faut respecter le protocole A2A v1.0. Le mode A2A natif des Hosted Agents est actuellement en Preview et nécessite une configuration spécifique du serveur A2A dans le conteneur. Nous vérifierons cette configuration avant de déployer l'Orchestrator

---

shared/config.py
Ce fichier centralise la configuration Azure.

---

.env
Pour tes tests locaux uniquement

---

remplir tous les fichiers  

---

creer l infra sous le cloud avec le projet foundry 
remplmi le fichier de conf 

creation di token github 
    https://github.com/settings/apps
- Clique sur Fine-grained tokens.
- Clique sur Generate new token.


---

Installation
Dans PowerShell, à la racine du projet :

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install --pre -r issues-agent/requirements.txt
pip install --pre -r builds-agent/requirements.txt
pip install --pre -r orchestrator/requirements.txt

pip install python-dotenv


---

Puis ajoute au début de chaque main.py :

from dotenv import load_dotenv
load_dotenv()

---

Ordre de lancement
- Lance l'Agent Issues.

2026-12-19 23:06:27,255 INFO azure.ai.agentserver: AgentServerHost starting on 0.0.0.0:8088
{
    "body": "AgentServerHost starting on 0.0.0.0:8088",
    "severity_number": 9,
    "severity_text": "INFO",


- Lance l'Agent Builds.

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install --pre -r builds-agent/requirements.txt
    pip install python-dotenv
    python main.py

- Vérifie que leurs cartes A2A sont accessibles.

    issues
    curl http://localhost:8088/a2a/.well-known/agent-card.json

    build 
    curl http://localhost:8089/a2a/.well-known/agent-card.json

- Configure leurs URL A2A dans .env.
- Lance l'Orchestrator.

prompt : 

Analyse le dépôt GitHub.
Récupère toutes les issues ouvertes.
Vérifie les 5 dernières exécutions GitHub Actions.
Identifie les anomalies et produis un rapport.

---

