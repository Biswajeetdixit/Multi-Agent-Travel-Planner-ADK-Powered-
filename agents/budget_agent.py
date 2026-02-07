from google.adk.agents import Agent

def create_budget_agent():

    return Agent(
        name="BudgetAgent",
        instruction="""
Estimate total trip budget for 3 days / 2 nights in INR.

Include:
- Stay
- Food
- Transport
- Activities
- Total

Return JSON only.
""",
        output_key="budget"
    )
