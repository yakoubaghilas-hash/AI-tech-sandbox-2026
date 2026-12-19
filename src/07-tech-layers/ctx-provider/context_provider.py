
class ContextProvider:

    def __init__(self):
        # Simulation d'une base de données
        self.clients = {
            "user_1": {
                "name": "Aghilas",
                "balance": 0,
                "currency": "EUR"
            }
        }

    def get_context(self, user_id):

        # Récupération des données
        client = self.clients.get(user_id)

        if client is None:
            return {}

        # Construction du contexte
        context = {
            "user_name": client["name"],
            "balance": client["balance"],
            "currency": client["currency"]
        }

        return context
