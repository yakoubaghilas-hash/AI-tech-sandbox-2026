
Le workflow deploy-agent.yml est prêt. Place-le dans .github/workflows/deploy-agent.yml à la racine du dépôt.

Il fait azd deploy (sans provision) à chaque push sur main qui touche src/05-hostedagent-foudnry/, puis teste l'agent avec azd ai agent invoke.


----

1. Crée une identité pour GitHub (OIDC, sans secret)

az ad app create --display-name "github-deploy-agent"

        >>880ce476-b186-4ff8-bdaa-366634b80000

Note l'appId retourné, puis crée le service principal et la connexion fédérée (remplace <ORG>/<REPO>) :

        >> yakoubaghilas-hash/AI-tech-sandbox-2026

---
powershell
az ad sp create --id 880ce476-b186-4ff8-bdaa-366634b80000




---

winget install --exact --id Microsoft.AzureCLI
az upgrade

az login --tenant 6d901273-66ed-4027-8ff9-ff50e6d8705c

@'
{
  "name": "github-dev",
  "issuer": "https://token.actions.githubusercontent.com",
  "subject": "repo:yakoubaghilas-hash/AI-tech-sandbox-2026:environment:dev",
  "audiences": ["api://AzureADTokenExchange"]
}
'@ | Set-Content -Encoding utf8 fed.json

az ad app federated-credential create --id 880ce476-b186-4ff8-bdaa-366634b80000 --parameters fed.json







---

2. Donne-lui les droits sur le groupe de ressources

powershell
az role assignment create --assignee 880ce476-b186-4ff8-bdaa-366634b80000 --role "Foundry User" --scope "/subscriptions/ece395aa-3b70-4584-9c13-d495149d99e0/resourceGroups/foundry-sample-amayestech-2026"
az role assignment create --assignee 880ce476-b186-4ff8-bdaa-366634b80000 --role "Contributor" --scope "/subscriptions/ece395aa-3b70-4584-9c13-d495149d99e0/resourceGroups/foundry-sample-amayestech-2026"


3. Crée l'environnement dev et les variables dans GitHub

Dans Settings → Environments → New environment : dev. Puis dans Variables de cet environnement :

Variable	Valeur
AZURE_CLIENT_ID	                    880ce476-b186-4ff8-bdaa-366634b80000
AZURE_TENANT_ID	                    az account show --query tenantId -o tsv
AZURE_SUBSCRIPTION_ID	            ece395aa-3b70-4584-9c13-d495149d99e0
AZURE_LOCATION	                    francecentral
AZURE_AI_PROJECT_ID	/subscriptions/ece395aa-3b70-4584-9c13-d495149d99e0/resourceGroups/foundry-sample-amayestech-2026/providers/Microsoft.CognitiveServices/accounts/qsdqsdqsd/projects/foundry-sample-amayestech-2026-proj
FOUNDRY_PROJECT_ENDPOINT	https://qsdqsdqsd.services.ai.azure.com/api/projects/foundry-sample-amayestech-2026-proj
AZURE_AI_MODEL_DEPLOYMENT_NAME	gpt-5.4-mini




Tu peux aussi lancer le workflow à la main depuis l'onglet Actions → Run workflow pour le tester sans push.

