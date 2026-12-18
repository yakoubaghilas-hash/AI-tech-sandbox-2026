it-support-agent/
│
├── app/
│   ├── main.py              # Point d'entrée
│   │
│   ├── agent/
│   │   ├── definition.py    # Définition de l'agent
│   │   ├── instructions.py  # System instructions
│   │   └── context.py       # Contexte métier
│   │
│   ├── tools/
│   │   └── tickets.py       # Outils disponibles
│   │
│   └── data/
│       └── faq.md           # Source documentaire
│
├── .env                    # Configuration locale
├── requirements.txt        # Dépendances
└── README.md



Comprendre les composants :
Fichier	Responsabilité
main.py	Lance l'application
definition.py	Instancie l'agent et son modèle
instructions.py	Définit les règles de comportement
context.py	Injecte des informations métier
tickets.py	Expose les fonctions utilisables
faq.md	Contient les connaissances métier
.env	Stocke les paramètres de connexion


4. Configuration de l'environnement
Prérequis :
- Python 3.11+.
- Un abonnement Azure.
- Un projet Microsoft Foundry.
- Un modèle déployé dans Foundry.
- Azure CLI.

---

Installation :
mkdir it-support-agent
cd it-support-agent

winget install Python.Python.3.12Y

$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

py -3.12 --version

python -m venv .venv

# Windows
.venv\Scripts\activate

# Installation
pip install agent-framework-foundry azure-identity python-dotenv



---log 





---

5. Création de l'agent
On commence par les instructions.

app/agent/instructions.py


Les system instructions sont le texte que tu donnes à l'agent avant toute conversation pour définir qui il est et comment il se comporte. L'utilisateur ne les voit pas, mais le modèle les lit à chaque appel.

--- 

6. Le contexte métier
app/agent/context.py

---



7. Création d'un Tool
Un tool permet à l'agent de réaliser une action.

-
Le décorateur @tool permet au framework d'exposer cette fonction au modèle comme un outil appelable.
-
Un tool est une fonction que le modèle peut appeler. Dans ton exercice, c'est search_faq ou create_ticket
                        vs 
MCP (Model Context Protocol) est un protocole standard pour exposer des tools depuis un programme externe.


---

8. Définition de l'agent
app/agent/definition.py

---

9. Point d'entrée
app/main.py


--- 
10. test and config 


Pour configurer Foundry, tu dois effectuer 3 opérations dans Microsoft Foundry :
1. Créer un projet Foundry.

2. Déployer un modèle IA
- quand la resx est deployée 
- go to foundry portal 
- Va dans Models + endpoints ou le catalogue des modèles.
- Choisis un modèle disponible, par exemple un modèle GPT.
- Clique sur Deploy.
- Choisis le type de déploiement proposé.
- filtre sur ta region 

gpt-5.4-mini


3. Récupérer l'endpoint du projet et le nom du déploiement pour les mettre dans ton fichier .env.

- Ouvre la page d'accueil du projet.
    va dans home 
- Cherche la section Overview ou les informations du projet.
- Repère le champ Project endpoint.
https://foundry-2026-at.services.ai.azure.com/api/projects/ai-tech-2026-proj


4. ajuster le fchier env 

- Copie sa valeur.

FOUNDRY_PROJECT_ENDPOINT=
FOUNDRY_MODEL=gpt-5.4-mini
- creer le fichier .env et paster les valeurs 


5. az login 
faire le az login 
ensuite python -m app.main 

expected result : 

(.venv) PS C:\code\AI-tech-sandbox-2026\src\it-support-agent> python -m app.main
Le support informatique de Contoso est उपलब्ध de **08h00 à 18h00**.

Vous pouvez les contacter à l’adresse **support@contoso.com**.



6. autre test 

Change la question dans main.py :

response = await agent.run(
    "Tu es qui ? Quel est ton rôle ?"
)


expected result

Vous pouvez les contacter à l’adresse **support@contoso.com**.
(.venv) PS C:\code\AI-tech-sandbox-2026\src\it-support-agent> python -m app.main
Je suis **ITSupportAgent**, l’assistant de support informatique de **Contoso**.

Je peux vous aider pour :
- **Windows**
- **Microsoft 365**
- **VPN**
- **problèmes de connexion**

Si besoin, je peux aussi vous indiquer comment contacter le support : **support@contoso.com**.
(.venv) PS C:\code\AI-tech-sandbox-2026\src\it-support-agent> 





--- 

Aller voir ce qui se passe dans azure et ms foudnry 

- Aller dans la section Monitor de foundry 


--- 

faire a dans une fenetre cmd 

add gitignore 

git config --global user.name "yakoubaghilas-hash"
git config --global user.email "yakoubaghilas@gmail.com"

git status 

git add .

git commit -m "Initial commit - IT Support Agent"

git push -u origin main

----

***left work 

Configuration .env :
FOUNDRY_PROJECT_ENDPOINT=https://<ton-endpoint>
FOUNDRY_MODEL=<ton-deploiement>


***shits 
sortir des 3 >>> 
>>> exit()
(Amayestech.Python.Client-TTsX8ZUo) PS C:\code> 


