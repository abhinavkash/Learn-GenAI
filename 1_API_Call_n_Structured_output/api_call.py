from google import genai

client = genai.Client()  # Reads GEMINI_API_KEY from your environment.

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain generative AI in three concise bullet points for a software engineer.",
)

print(response.text)
