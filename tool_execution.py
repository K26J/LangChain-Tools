from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

@tool
def get_strike_rate(runs: int, balls: int) -> float:
    """Calculate a cricket batter's strike rate based on the runs scored and balls faced"""
    if balls == 0:
        return 0.0
    return round((runs / balls) * 100, 2)

@tool
def multiply(a: int, b: int) -> int:
    """Calculates the multiplication of two integers"""
    return a * b

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Store tools in a list and a lookup dictionary
tools = [multiply, get_strike_rate]
tool_map = {t.name: t for t in tools}

# Tool binding
llm_with_tools = llm.bind_tools(tools)

if __name__ == "__main__":
    query = "Calculate the strike rate for 82 runs in 52 balls, and also multiply 14 by 12"
    messages = [HumanMessage(content=query)]

    # Step 1: Ask the LLM (returns tool_calls)
    ai_msg = llm_with_tools.invoke(messages)
    messages.append(ai_msg)

    # Step 2: Execute each tool call and append the ToolMessage
    for tool_call in ai_msg.tool_calls:
        selected_tool = tool_map[tool_call["name"]]
        tool_msg = selected_tool.invoke(tool_call)
        messages.append(tool_msg)
        print(f"Executed {tool_call['name']}({tool_call['args']}) -> {tool_msg.content}")

    # Step 3: Send the full message history back to the LLM for the final answer
    final_response = llm_with_tools.invoke(messages)
    print("\nFinal Answer:\n", final_response.content)