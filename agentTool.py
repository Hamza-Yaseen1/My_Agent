# agentTool.py

from agents import Agent

# Define Italian and Spanish agents
italian_agent = Agent(
    name="Italian Assistant",
    instructions="You are a helpful assistant that speaks only in Italian."
)

spanish_agent = Agent(
    name="Spanish Assistant",
    instructions="You are a helpful assistant that speaks only in Spanish."
)

# Define the orchestrator agent
orchestrator_agent = Agent(
    name="orchestrator_agent",
    instructions="You are a translation agent that uses tools to translate between languages.",
    tools=[
        italian_agent.as_tool(
            name="translate_to_italian",
            description="Translate text to Italian."
        ),
        spanish_agent.as_tool(
            name="translate_to_spanish",
            description="Translate text to Spanish."
        )
    ]
)
