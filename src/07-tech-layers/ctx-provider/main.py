
from agent import Agent

agent = Agent()

response = agent.answer(
    user_id="user_1",
    question="Quel est mon solde bancaire ?"
)

print(response)
