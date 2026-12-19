
from context_provider import ContextProvider

class Agent:

    def __init__(self):
        self.context_provider = ContextProvider()

    def answer(self, user_id, question):

        # 1. Récupérer le contexte
        context = self.context_provider.get_context(user_id)

        # 2. Exploiter le contexte
        if not context:
            return "Utilisateur inconnu."

        # 3. Produire une réponse
        if "solde" in question.lower():
            return (
                f"Bonjour {context['user_name']}, "
                f"ton solde est de "
                f"{context['balance']} "
                f"{context['currency']}."
            )

        return "Je ne connais pas encore la réponse."
