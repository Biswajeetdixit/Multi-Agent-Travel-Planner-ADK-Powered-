from google.adk.agents import Agent

def create_itinerary_agent():

    return Agent(
        name="ItineraryAgent",
        instruction="""
You are a travel planner.

Using destination info:
{destination_info}

Create a 3-day itinerary.

Return JSON with:
day1, day2, day3
""",
        output_key="itinerary"
    )
