from google.adk.agents import Agent
from google.adk.models import Gemini
from agents.coordinator_agent import create_coordinator_agent

def create_root_agent():
    """
    Root agent of Traveler Planner.
    """

    model = Gemini(model="gemini-1.5-flash")

    return Agent(
        name="RootAgent",
        model=model,
        instruction="""
You are an AI travel assistant.

User request:
Plan a 3 day trip to Goa with medium budget.

Generate:
- Destination info
- 3-day itinerary
- Hotels
- Restaurants
- Budget

Return final response in JSON.
""",
        sub_agents=[
            create_coordinator_agent()
        ]
    )
