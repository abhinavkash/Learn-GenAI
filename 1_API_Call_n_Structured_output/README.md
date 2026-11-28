# Lesson 1: Your first structured model call

This project asks a hosted language model for a structured explanation of generative AI. The response has three fields, represented by a Pydantic model.

## Setup

1. Create a free Gemini API key in Google AI Studio: https://aistudio.google.com/app/apikey
2. Install Python 3.10 or later if needed.
3. In PowerShell, from this folder:

   ```powershell
   py -m venv .venv
   .venv\\Scripts\\Activate.ps1
   py -m pip install -r requirements.txt
   $env:GEMINI_API_KEY = "paste-your-key-here"
   py api_call.py
   py struct_op.py
   ```

Keep the API key private. Do not commit it or paste it into source files.

## What you are learning

- `prompt` is the task and context sent to the model.
- `GenAIExplanation` is a Pydantic schema: it describes the data shape your program expects.
- `response_mime_type="application/json"` asks for JSON; `response_schema` constrains its fields.
- `response.parsed` gives you a typed object, so you can access `result.definition` rather than manually splitting model prose.
- The fallback model is attempted if the primary model still returns a server error after the SDK's transient-error retries.

Structured output makes the *shape* predictable. It does not guarantee that the facts are true or useful; you still need to check the content.

## Practice

Change the prompt to explain RAG, then add a field to the Pydantic model called `when_to_use` and print it. This shows how application code can define a contract for model output.
