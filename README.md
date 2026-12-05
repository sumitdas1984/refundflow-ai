# RefundFlow AI

AI-powered course refund automation using **OpenAI GPT-4o mini**, Google ADK, and SQLite.

The agent coordinates the conversation while Python tools enforce refund rules deterministically.

## Refund policy

A full refund is eligible when both conditions are met:

- Purchase is within 7 days.
- Course completion is at most 20%.

A nonblank refund reason is required to submit a request, but the reason does not affect eligibility.

**Important:** This demo records a refund request in SQLite. It does not initiate a payment or transfer money.

## Requirements

- Python 3.11+
- `uv`
- OpenAI API key

## Setup

```bash
uv sync
cp .env.example .env
```

Add your OpenAI API key to `.env`.

## Initialize sample database

```bash
uv run python -m refundflow_ai.setup_database
```

The database is created at `data/refundflow.db`. The setup command refuses to overwrite an existing database.

## Run the agent

```bash
uv run adk web
```

Open the local URL printed by ADK and select `refundflow_ai`.

Alternatively:

```bash
uv run adk run refundflow_ai
```

## Run tests

```bash
uv run pytest
```

## Repository structure

```text
refundflow-ai/
├── src/
│   └── refundflow_ai/
│       ├── __init__.py
│       ├── agent.py
│       ├── tools.py
│       └── setup_database.py
├── data/
│   └── .gitkeep
├── tests/
│   └── test_smoke.py
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Model

The core agent uses:

```python
LiteLlm(model="openai/gpt-4o-mini")
```

LiteLLM reads `OPENAI_API_KEY` from the environment.

## Notes

- The supplied `langchain-tavily`, `streamlit`, and `aiosqlite` dependencies are retained. They are not yet used by the current agent workflow.
- The database implementation uses Python's built-in `sqlite3`.
- This is a sample/demo application, not a production refund or payment integration.
