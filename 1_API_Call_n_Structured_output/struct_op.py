from google import genai
from google.genai import types
from google.genai.errors import ServerError
from pydantic import BaseModel, Field


class GenAIExplanation(BaseModel):
    definition: str = Field(description="A concise definition of generative AI")
    example: str = Field(description="One practical example")
    limitation: str = Field(description="One important limitation")


client = genai.Client()  # Reads GEMINI_API_KEY from your environment.
prompt = "Explain generative AI to a software engineer who is new to the topic."
config = types.GenerateContentConfig(
    response_mime_type="application/json",
    response_schema=GenAIExplanation,
)

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=config,
    )
except ServerError as error:
    print(f"Primary model unavailable ({error}); trying the fallback model.\n")
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=config,
    )

# The SDK parses the JSON into the Pydantic model we defined above.
result = response.parsed
print(f"Response: {response}")
print(f"Result: {result}")
print(f"Definition: {result.definition}")
print(f"Example: {result.example}")
print(f"Limitation: {result.limitation}")
