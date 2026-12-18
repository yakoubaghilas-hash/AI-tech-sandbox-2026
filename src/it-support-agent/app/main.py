import asyncio
from dotenv import load_dotenv

from app.agent.definition import build_agent


async def main():

    load_dotenv()

    agent = build_agent()

    response = await agent.run(
        "tu es qui ?"
    )

    print(response)


if __name__ == "__main__":
    asyncio.run(main())