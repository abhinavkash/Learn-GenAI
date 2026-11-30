from google import genai
from google.genai import types


def add(a: float, b: float) -> float:
    """Add two numbers and return the sum."""
    print(f"Tool called: add({a}, {b})")
    return a + b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return the product."""
    print(f"Tool called: multiply({a}, {b})")
    return a * b


client = genai.Client()  # Reads GEMINI_API_KEY from your environment.
tools = [add, multiply]

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(tools=tools),
)
response = chat.send_message(
    "Use the calculator tools: calculate 17 percent of 248, then add 12. "
    "Show the arithmetic and final answer."
)

print("\nAssistant:")
print(response.text)
