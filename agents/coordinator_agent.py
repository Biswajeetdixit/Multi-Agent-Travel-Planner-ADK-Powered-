from google.adk.agents import SequentialAgent

from agents.info_fetch_agent import create_info_agent
from agents.itinerary_agent import create_itinerary_agent
from agents.hotel_agent import create_hotel_agent
from agents.restaurants_agent import create_restaurants_agent
from agents.budget_agent import create_budget_agent

def create_coordinator_agent():

    return SequentialAgent(
        name="CoordinatorAgent",
        sub_agents=[
            create_info_agent(),
            create_itinerary_agent(),
            create_hotel_agent(),
            create_restaurants_agent(),
            create_budget_agent()
        ]
    )
