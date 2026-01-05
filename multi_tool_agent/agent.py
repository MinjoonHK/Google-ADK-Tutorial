import datetime
from zoneinfo import ZoneInfo
from google.adk.agents import Agent
from .sub_agents import greeting_agent, farewell_agent

def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report
    
    Returns:
        dict: status and result or error msg.
    """

    if city.lower() == "new york":
        return{
            "status": "success",
            "report":{
                "The weather in New York is sunny with a temperature of 25 degrees",
                "Celsius (41 degrees Fahrenheit)"
            }
        }
    else:
        return{
            "status": "error",
            "erorr_message": f"Weather information for '{city}' is not available",
        }

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city.

    Args:
        city (str): The name of the city for which to retrieve the current time
    
    Returns:
        dict: status and result or error msg.
    """

    if city.lower() == "new york":
        tz_identifier = "America/New_York"
    else:
        return{
            "status": "error",
            "erorr_message": f"Sorry timezone for '{city}' is not available",
        }

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    report = {
        f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S")}'
    }
    return {
        "status": "success",
        "report": report
    }

# root_agent = Agent(
#     name="weather_time_agent",
#     model="gemini-2.0-flash",
#     description=(
#         "Agent to answer questions about the time and weather in a city."
#     ),
#     instruction=(
#         "I can answer your questions about the time and weather in a city."
#     ),
#     tools=[
#         get_weather,
#         get_current_time   
#     ]
# )

root_agent = Agent(
    name="weather_time_agent_v2",
    model="gemini-2.0-flash",
    description="The main coordinator agent. Handles weather requests and delegates greetings/farewells to specialists.",
    instruction="You are the main Weather Agent coordinating a team. Your primary responsibility is to provide weather information. "
                "Use the 'get_weather' tool ONLY for specific weather requests (e.g., 'weather in London'). "
                "You have specialized sub-agents: "
                "1. 'greeting_agent': Handles simple greetings like 'Hi', 'Hello'. Delegate to it for these. "
                "2. 'farewell_agent': Handles simple farewells like 'Bye', 'See you'. Delegate to it for these. "
                "Analyze the user's query. If it's a greeting, delegate to 'greeting_agent'. If it's a farewell, delegate to 'farewell_agent'. "
                "If it's a weather request, handle it yourself using 'get_weather'. "
                "For anything else, respond appropriately or state you cannot handle it.",
    tools=[get_weather],
    sub_agents=[greeting_agent, farewell_agent]
)