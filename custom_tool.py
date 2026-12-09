from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """multiply two integers together and return the product"""
    return a*b

if __name__ == "__main__":
    print("Name:", multiply.name)
    print("Description:", multiply.description)
    print("Args Schema:", multiply.args)

    result= multiply.invoke({"a": 5, "b": 6})
    print("Direct Result:", result)