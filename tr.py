from qwen_agent.agents import Assistant

# Define the tool function
def get_current_temp(location: str):
    return f"The current temperature in {location} is 25°C."

# Tool schema + function
tools = [
    (
        {
            "name": "get_current_temp",
            "description": "Get the current temperature for a specific location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The location to get the temperature for"
                    }
                },
                "required": ["location"]
            }
        },
        get_current_temp
    )
]

# LLM config
llm_cfg = {
    "model": "Qwen/Qwen3-7B-Instruct",
    "model_server": "http://localhost:8000/v1",
    "api_key": "EMPTY",
}

# Assistant with tool registration
bot = Assistant(
    llm=llm_cfg,
    tools=tools
)

# Run with a message
messages = [{"role": "user", "content": "What's the temperature in Tel Aviv?"}]

for response in bot.run(messages=messages, stream=False):
    print(response["content"])
