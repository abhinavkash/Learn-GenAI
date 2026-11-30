# Lesson 2: Automatic Function Calling (AFC)

This lesson gives a Gemini model two calculator functions. The model can request a function with arguments, and the Google GenAI Python SDK runs the function and returns its result to the model. The SDK manages this tool loop, so the application code stays short.

## Run it

Use the same Python environment and `GEMINI_API_KEY` setup as Lesson 1. Then run:

```powershell
py automatic_tools.py
```

The output should include `Tool called:` lines followed by the assistant’s answer.

## How AFC works

1. `add` and `multiply` are ordinary Python functions. They run in your Python process.
2. `client.chats.create(..., tools=tools)` gives the SDK those functions so it can describe them to the model.
3. `chat.send_message(...)` sends the request. The model may respond with a tool request instead of a final answer.
4. The SDK runs the requested function, sends its result back to the model, and continues until the model produces a final answer.

The model does not execute Python by itself. It requests a function; the SDK dispatches that request to your function.

## AFC versus the manual flow

The AFC version is convenient for small experiments. In the manual version, `hello_genai.py`, the application code inspects tool requests, dispatches known function names, runs functions, returns results, and controls the loop. Manual handling gives you more control and visibility; AFC removes loop boilerplate.

Token use depends on the model requests and responses in the loop, not on whether the SDK or your code runs the function. Some Google GenAI Python SDK versions report only the final request’s `usage_metadata` for AFC chains, so don’t assume that figure includes the entire run. See the [SDK issue about AFC usage reporting](https://github.com/googleapis/python-genai/issues/2838).

## Practice

1. Change the request to multiply two other numbers and add a third.
2. Add a `subtract(a, b)` function and include it in `tools`.
3. Ask a non-math question. Does the model answer without using a tool?

Calculator tools are low-risk. For tools that send messages, spend money, or change records, add authorization checks and human approval before execution.

## Reference

Google’s [Gemini function-calling guide](https://ai.google.dev/gemini-api/docs/function-calling) covers Python automatic function calling and the manual alternative.