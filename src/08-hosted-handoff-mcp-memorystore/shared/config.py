import os

FOUNDRY_PROJECT_ENDPOINT = os.environ["FOUNDRY_PROJECT_ENDPOINT"]

MODEL_DEPLOYMENT = (
    os.environ.get("FOUNDRY_MODEL")
    or os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"]
)

GITHUB_MCP_URL = os.environ.get(
    "GITHUB_MCP_URL",
    "https://api.githubcopilot.com/mcp/"
)

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")

ISSUES_AGENT_URL = os.environ.get("ISSUES_AGENT_URL")
BUILDS_AGENT_URL = os.environ.get("BUILDS_AGENT_URL")