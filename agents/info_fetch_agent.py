from google.adk.agents import Agent

def create_info_agent():

    return Agent(
        name="InfoAgent",
        instruction="""
You are a travel information expert.

Destination: {destination}

Provide:
- Best time to visit
- Weather
- Top attractions
- Local transport
- Famous food

Return JSON.
""",
        output_key="destination_info"
    )
