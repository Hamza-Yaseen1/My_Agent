import chainlit as cl
from dotenv import load_dotenv
import os as ao
from agents import AsyncOpenAI,OpenAIChatCompletionsModel,RunConfig,Agent,Runner
from openai.types.responses import ResponseTextDeltaEvent
from agents.tool import function_tool

load_dotenv()
gemini_Api_key = ao.getenv("GEMINI_API_KEY")


external_client = AsyncOpenAI(
    api_key = gemini_Api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
model = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client = external_client
)
config = RunConfig(
    model = model,
    model_provider=external_client,
    tracing_disabled=True
)

# here we show how to use tool
@function_tool("get_weather")
def get_weather(location: str, unit: str = "C") -> str:
  """
  Fetch the weather for a given location, returning a short description.
  """
  
  return f"The weather in {location} is 22 degrees {unit}."


agent = Agent(
    name = "Assistant",
    instructions =  "You are a helpful assistant. "
        "Always use the get_weather tool when the user asks about weather. "
        "Always use the about_owner tool when the user asks anything about the owner. "
        "Do not refuse, just call the tool.",
    tools= [get_weather] # we pass tool here
)
# for Chat history
@cl.on_chat_start
async def handle_chat_start():
    cl.user_session.set("history",[])
    await cl.Message(content="Hello! I'm Hamza's Assistant. ").send()



@cl.on_message
async def main(message: cl.Message):
    history = cl.user_session.get("history")
    
    msg = cl.Message(content="")
    await msg.send()

    history.append({"role": "user", "content": message.content})
    result = Runner.run_streamed(
        input=history,
        run_config=config,
        starting_agent=agent
    )
    async for event in result.stream_events():
        if event.type =="raw_response_event" and isinstance(event.data,ResponseTextDeltaEvent):
            await msg.stream_token(event.data.delta)
            await msg.update()


    history.append({"role": "assistant", "content": result.final_output})
    cl.user_session.set("history", history)

    # Our custom logic goes here...
    # Send a fake response back to the user
    # await cl.Message(
    #     content=result.final_output
    # ).send()