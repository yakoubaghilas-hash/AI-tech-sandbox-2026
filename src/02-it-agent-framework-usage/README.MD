Très bonne idée ! On va faire un exercice pratique pour explorer Microsoft Agent Framework avec un agent hébergé dans Azure AI Foundry.

L'objectif est de comprendre comment une application Python peut appeler un agent créé et déployé dans Foundry, sans recréer toute sa logique côté Python.


1. Objectif
Construire une petite application Python qui :
1. Se connecte à ton projet Azure AI Foundry.
2. Récupère un agent existant dans Foundry.
3. Lui envoie une question.
4. Récupère et affiche sa réponse dans le terminal.
Scénario : un agent IT Support déjà créé dans Foundry répond aux questions des utilisateurs sur le support informatique de Contoso.


3. Comprendre la différence avec ton premier exercice
Dans ton premier projet, tu avais créé l'agent dans le code Python avec Agent et FoundryChatClient.

Cette fois, on utilise FoundryAgent :

Premier exercice	            Nouvel exercice
Agent défini en Python	        Agent déjà créé dans Foundry
Instructions dans le code	    Instructions enregistrées dans Foundry
Python pilote la configuration	Foundry fournit la configuration
FoundryChatClient	            FoundryAgent

. Préparer l'agent dans Foundry
Dans ton portail Microsoft Foundry :
1. Ouvre ton projet ai-tech-2026.
2. Va dans la section Agents.
3. Sélectionne ton agent IT Support existant, ou crée un Prompt Agent.
4. Vérifie son nom et sa version.


- FOUNDRY_AGENT_NAME : tender-agent-xvtnzphbvz.
- FOUNDRY_AGENT_VERSION : sa version publiée, par exemple 1

---

Crée cette structure :
foundry-agent-client/
│
├── main.py
├── .env
└── requirements.txt

---
Fichier requirements.txt

agent-framework-foundry
azure-identity
python-dotenv

pip install -r requirements.txt
    Could not import runpy module
    ModuleNotFoundError: No module named 'runpy'
    C:\Users\aghil\.virtualenvs\Amayestech.Python.Client-TTsX8ZUo

deactivate
py -3.12 -m venv .venv
python -m pip install --upgrade pip
pip install -r requirements.txt

.\.venv\Scripts\Activate.ps1
python -m pip install python-dotenv
python -m pip install azure-identity
python -m pip install --upgrade agent-framework-foundry
python -m pip install -r requirements.txt


---

Fichier .env
Conserve ton endpoint Foundry déjà utilisé dans ton premier projet et ajoute les deux variables suivante

FOUNDRY_PROJECT_ENDPOINT=https://foundry-2026-at.services.ai.azure.com/api/projects/ai-tech-2026-proj
FOUNDRY_AGENT_NAME=tender-agent-xvtnzphbvz
FOUNDRY_AGENT_VERSION=1

---

6. Écrire le code Python
Dans main.py :

---

az login

python main.py

expexted results 

[notice] To update, run: python.exe -m pip install --upgrade pip
(.venv) PS C:\code\AI-tech-sandbox-2026\src\02-it-agent-framework-usage> python main.py

Utilisateur : Quels sont les horaires du support informatique Contoso ?

Agent IT Support : Voici les horaires (fictifs) du support informatique de « Contoso », tels que décrits dans leur document de FAQ interne. Veuillez noter que ce contenu est **exemplaire et non représentatif d’une politique réelle** :

Support Help Desk :
- Lundi à vendredi, de 7 h à 19 h (heure locale) ([ulrikke.akerbak.com](https://ulrikke.akerbak.com/wp-content/uploads/2026/06/Contoso_IT_FAQ.docx))
- En dehors de ces horaires, **les tickets prioritaires** (haut niveau de gravité) sont **surveillés 24 h/24 et 7 j/7** ([ulrikke.akerbak.com](https://ulrikke.akerbak.com/wp-content/uploads/2026/06/Contoso_IT_FAQ.docx))       

Contacts supplémentaires pour assistance :
- Courriel : helpdesk@contoso.com
- Téléphone : poste 4357 (HELP) ([ulrikke.akerbak.com](https://ulrikke.akerbak.com/wp-content/uploads/2026/06/Contoso_IT_FAQ.docx))

**Résumé clair :**
  - Horaires standards : **7 h – 19 h**, du lundi au vendredi
  - Surveillance continue pour **tickets haute priorité**
  - Contacts : **e-mail** et **numéro interne 4357**

---

Si vous avez besoin d’une assistance en dehors des horaires standards et que le problème est critique pour votre travail, vous pouvez soumettre un **ticket prioritaire**, qui sera traité immédiatement, même hors des plages d’ouverture normales.

Souhaitez-vous que je vous indique comment classer un ticket ou clarifier la différence entre les niveaux de priorité ?
(.venv) PS C:\code\AI-tech-sandbox-2026\src\02-it-agent-framework-usage> 


---

voir les appels sur l agent sur le portail foundry 
- va dans monitor 
- cliquer sur le diagramme des runs , le premier 
- tu vois ton run et les details 

