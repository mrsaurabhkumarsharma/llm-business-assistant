# LLM Business Assistant

An assistant that answers team questions, drafts customer replies and summarises reports, with a swappable model provider (OpenAI or Gemini).

> **Demo project.** `data/reports.csv` is made-up sample data. The default provider is a mock so the demo runs offline with no API key. It is a small demo of the design, not production code.

## Run

```
python assistant.py                      # mock provider
LLM_PROVIDER=openai OPENAI_API_KEY=... python assistant.py
LLM_PROVIDER=gemini GEMINI_API_KEY=... python assistant.py
python -m unittest discover -s tests
```

## Design
- `get_provider()` picks the model from `LLM_PROVIDER`.
- `summarise`, `draft_reply`, `ask` build a prompt from the data and call the provider.
- Keys come from environment variables only, never from the code.
