from google.adk.agents import Agent

def create_hotel_agent():

    return Agent(
        name="HotelAgent",
        instruction="""
You are a hotel recommendation expert.

Destination: {destination}

Suggest:
- 2 budget hotels
- 2 mid-range hotels
- 1 luxury hotel

Include price per night in INR.

Return JSON only.
""",
        output_key="hotels"
    )
