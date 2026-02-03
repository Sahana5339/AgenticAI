from google.adk.agents import LlmAgent
from agent.tools import get_properties
from constants import AGENT_MODEL

# Create a completely fresh agent with minimal configuration
simple_agent = LlmAgent(
    name="simple_property_agent",
    model=AGENT_MODEL,
    description="A simple property management agent",
    instruction="You are a property assistant. When users ask about properties, use the get_properties tool to show all properties.",
    tools=[get_properties]
)

print("Simple agent created successfully")