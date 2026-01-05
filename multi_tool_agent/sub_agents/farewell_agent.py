from google.adk.agents import Agent

def say_goodbye(name: str = "there") -> str:
    """Provides a simple farewell message to conclude the conversation.

    Args:
        name (str, optional): The name of the person to farewell. Defaults to "there".

    Returns:
        str: A friendly farewell message.
    """
    print(f"--- Tool: say_goodbye called with name: {name} ---")
    return f"Goodbye {name} have a great day!"


farewell_agent = Agent(
    name="farewell_agent",
    model="gemini-2.0-flash",
    instruction="You are the Farewell Agent. Your ONLY task is to provide a polite goodbye message."
                "Use the 'say_goodbye' tool when the user indicates they are leaving or ending the conversation"
                "(e.g., using words like 'bye', 'goodbye', 'thanks bye', 'see you')."
                "Do not perform any other actions.",
    description="Handles simple farewells and goodbyes using the 'say_goodbye' tool.",
    tools=[say_goodbye]
)