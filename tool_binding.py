from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers and return the product"""
    return a*b

@tool
def get_strike_rate(runs: int, balls: int) -> float:
    """Calculate a cricket batter's strike rate given runs scored and balls faced"""
    if balls == 0:
        return 0.0
    return round((runs/balls)*100, 2)

llm = ChatGoogleGenerativeAI(model= "gemini-3.5-flash-lite")

#tool binding
llm_with_tools= llm.bind_tools([multiply, get_strike_rate])


if __name__ == "__main__":
    # Case 1: Normal question (no tool needed)
    normal_res = llm_with_tools.invoke("Who won the 2011 Cricket World Cup?")
    print("Normal Answer:", normal_res.content)
    print("Tool Calls:", normal_res.tool_calls)

    print("-" * 50)

    # Case 2: Question requiring a tool
    tool_res = llm_with_tools.invoke("What is the strike rate if a batter scores 82 runs off 53 balls?")
    print("Content (usually empty when calling a tool):", tool_res.content)
    print("Tool Calls:", tool_res.tool_calls)