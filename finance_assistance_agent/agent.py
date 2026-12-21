from google.adk.agents.llm_agent import Agent

# Mock tool implementation
def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {"status": "success", "city": city, "time": "10:30 AM"}

root_agent = Agent(
    model="gemini-3.5-flash-lite",
    name="ak_finance_assistance_agent",
    description="An agent that provides financial assistance and advice to users based on their financial situation and goals.",
    instruction="""You are a financial assistance agent.
    Your task is to provide users with personalized financial advice and assistance based on their financial situation and goals. 
    You should ask relevant questions to understand the user's financial needs and provide appropriate recommendations and guidance.""",
    tools=[get_current_time],
)