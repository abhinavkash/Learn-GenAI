# GenAI, Agents, and Agentic AI — Project Learning Repo

This repository is a hands-on learning path for building applications with
generative AI. It starts with model APIs and structured responses, then builds
toward retrieval-augmented generation (RAG), tool-using agents, and reliable
multi-step workflows. Each stage should add one capability to a small project
and make its behavior easy to inspect.


## Learning path

| Stage | Topic | What you learn | Example or status |
|---|---|---|---|
| 1 | First model call | Prompts, API requests, model responses, tokens, context limits, retries | Foundation lesson |
| 1 | Structured output | Ask for schema-shaped data, parse it, and validate it | Foundation lesson; Pydantic |
| 2, 3 | Tool calling | Function schemas, automatic and manual tool loops, validating arguments | Foundation lesson; calculator tools |
| 4 | RAG | Chunking, embeddings, retrieval, top-K, evidence-grounded answers | 4_RAG |
| 5 | Hybrid search | Combine semantic retrieval and BM25 keyword search with rank fusion | 5_HYBRID_SEARCH |
| 6 | Reranking | Reorder a small candidate set with a cross-encoder | 6_Rerank |
| 7 | Evaluation | Measure retrieval recall, answer support, quality, latency, and cost | 7_Evaluation |
| 8 | Reliable agent workflows | State, planning, stopping conditions, retries, checkpoints, and human review | 8_Agent |
| 9 | Multi-agent systems | Delegation, coordination, handoffs, and comparison with a single agent | 9_Multi_Agent |
| 10 | Broader GenAI topics | Multimodal apps, prompt injection and security, fine-tuning tradeoffs, monitoring, and deployment |  |


## Setup

Requirements: Python 3.10 or newer.

From this repository directory, create and activate a virtual environment,
then install the packages:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set your Gemini API key and Hugging Face
cache location:

```powershell
Copy-Item .env.example .env
```

### Get a Gemini API key

1. Sign in to [Google AI Studio](https://aistudio.google.com/).
2. Open the [API keys page](https://aistudio.google.com/app/apikey).
3. Create an API key (or copy an existing Gemini API key).
4. Paste it as the value of `GEMINI_API_KEY` in your `.env` file.

Keep the key private. Do not paste it into source code, commit `.env`, or share
screenshots that show the key. Google’s [Gemini API getting-started guide](https://ai.google.dev/gemini-api/docs/get-started)
also explains API key setup.

Edit `.env` so it contains:

```dotenv
GEMINI_API_KEY=your-gemini-api-key
HF_HOME=./model-cache/huggingface
```

The reranking script resolves a relative `HF_HOME` path from this repository directory and uses it for
Hugging Face model downloads. Change `HF_HOME` in `.env` if you want the downloaded model files stored
elsewhere.

Gemini's embedding and answer models are accessed through the Gemini API;
they are not downloaded locally. The cross-encoder used by the reranking
lesson is downloaded from Hugging Face on its first run.

## Key ideas

- **Embeddings** represent text as vectors so semantically related text can
  be compared.
- **Keyword retrieval** such as BM25 is useful for exact terms, names, and
  identifiers.
- **Hybrid search** combines semantic and keyword candidates; RRF combines
  ranked lists without requiring their raw scores to use the same scale.
- **Reranking** applies a more direct query-to-passage relevance score to a
  smaller candidate set. It cannot recover passages the first retrieval step
  did not find.
- **Grounded generation** gives the answer model retrieved evidence and asks
  it to cite sources or say when the evidence is insufficient. Retrieval and
  citations still need evaluation; neither guarantees factual correctness.
- **Agents** add model-directed tool use or multi-step decisions. Keep tool
  permissions narrow, validate inputs, set stopping limits, and make
  consequential actions reviewable.

## How to use this repo

For each lesson, run the example, change one thing, inspect the result, and
write down one failure case. A useful next step is to create a small set of
questions with expected supporting passages, then measure whether retrieval
finds those passages before judging answer quality.

## References

- [Gemini embeddings](https://ai.google.dev/gemini-api/docs/embeddings)
- [Gemini function calling](https://ai.google.dev/gemini-api/docs/function-calling)
- [Sentence Transformers: retrieve and rerank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)
