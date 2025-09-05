from agents.tool import function_tool

# Here we show how to use the tool
@function_tool("get_weather")
def get_weather(location: str, unit: str = "C") -> str:
    """
    Fetch the weather for a given location, returning a short description.
    """
    return f"The weather in {location} is 22 degrees {unit}."

@function_tool("usd_to_pkr")
def usd_to_pkr(amount: float) -> float:
    """
    Convert USD to PKR.
    """
    exchange_rate = 280.0  # Example exchange rate
    return amount * exchange_rate
