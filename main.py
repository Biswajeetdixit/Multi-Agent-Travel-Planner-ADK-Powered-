import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from agents.root_agent import create_root_agent

load_dotenv()

async def main():

    print("🚀 Starting Traveler Planner")

    session_service = InMemorySessionService()

    await session_service.create_session(
        user_id="user1",
        app_name="traveler_planner"
    )

    root_agent = create_root_agent()

    runner = Runner(
        agent=root_agent,
        app_name="traveler_planner",
        session_service=session_service
    )

    result = await runner.run()

    print("\n========== FINAL RESULT ==========\n")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
