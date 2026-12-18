from agent_framework import tool

@tool(approval_mode="never_require")
def create_ticket(
    user: str,
    description: str
) -> str:
    """
    Create an IT support ticket.
    """

    # Simulation d'une création de ticket
    return f"""
    Ticket créé avec succès.
    Utilisateur : {user}
    Description : {description}
    Référence : INC-1001
    """