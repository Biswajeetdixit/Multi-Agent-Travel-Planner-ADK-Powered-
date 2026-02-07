from google.adk.agents import Agent

def create_restaurants_agent():

    return Agent(
        name="RestaurantsAgent",
        instruction="""
You are a food expert.

Destination: {destination}

Recommend:
- 3 popular restaurants
- Cuisine type

Return JSON only.
""",
        output_key="restaurants"
    )
