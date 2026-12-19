1. Prompt caching 

Azure Foundry Side 

- creer un foundry project
- va dans model 
- deploy base model 


Modèle	Prompt Caching	Mon avis
GPT-4.1	Oui	Très bien pour le TP
GPT-5	Oui	Bon choix
GPT-5.4	Oui	Très bon choix


- La compatibilité du modèle avec Prompt Caching : elle se vérifie dans la documentation et les informations du modèle.

- Ouvre ton déploiement GPT-4.1.
- Va dans Playground ou Chat Playground.
- Envoie une première requête avec un long System Prompt.

Tu es un assistant bancaire professionnel.

Tu dois respecter les règles suivantes :
- Répondre uniquement en français.
- Ne jamais inventer des informations.
- Protéger les données personnelles.
- Être précis et professionnel.

[Ajoute ici des instructions détaillées
pour dépasser 1024 tokens.]


- Envoie la première requete

Quel est le fonctionnement d'un compte bancaire ?

- Envoie une deuxième requête en conservant exactement le même System Prompt, mais en changeant la question utilisateur.

Comment faire un virement bancaire ?

- Faire un save de l agent 


---


- Pour tester correctement :
    - Envoie une première question avec des instructions longues et identiques.

- Va dans monitor 
    - Va dans overview
        - View token usage
            - Cached 

            - Ton résultat Cached = 14,1K est particulièrement intéressant : Foundry rapporte des tokens mis en cache. Cela indique que le mécanisme de Prompt Caching a fonctionné sur au moins une partie de tes requêtes. 






2. Prompt validation dans foundry 

- Clique sur Build.
- Dans le menu de gauche, ouvre Guardrails.
- Clique sur Create Guardrail.
- Dans les contrôles, choisis User prompt attack.
- Sélectionne une action :
   - Annotate : détecte et signale une attaque sans la bloquer.
 
- Clique sur Add control.

- Associer a l agent 


3.  Routine => Trigger sur un agent 

Dans Microsoft Azure AI Foundry, les Routines sont des automatisations qui permettent de faire travailler ton Agent automatiquement, sans attendre qu'un utilisateur lui pose une question.

En résumé : tu définis quand l'Agent doit travailler et quelle tâche il doit effectuer. Foundry déclenche son exécution automatiquement


4. Identity des agents 
- quand je crée un agent 
- il a une identite qui se cree  dans l entra id  
- je la retrouve dans 
- je cliquer sur l agent 
- je vais dans l onglet detail 
- loving-agent-d6c000hjcl-AgentIdentity
ID: 351934f0-773d-47a1-a924-3cd0fb57e51a

- je clique sur l identité je vais sur azure portal 



