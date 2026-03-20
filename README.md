# AI Assistant — LangChain Tool Calling Agent

A beginner-friendly agent built with LangChain that accepts user queries, calls external APIs (weather + jokes), and returns processed answers.

---

## Architecture

```
User Query
    │
    ▼
AgentExecutor (LangChain)
    │
    ├── ChatOpenAI (gpt-4o-mini)
    │       │
    │       ▼
    │   Decides which tool to call
    │
    ├── get_weather(city)        → Open-Meteo API (free, no key)
    └── get_joke()               → JokeAPI (free, no key)
            │
            ▼
    Tool result sent back to LLM
            │
            ▼
    Final answer returned to user
```

---

## Project Structure

```
agent/
├── agent.py          # LangChain agent setup + CLI
├── tools.py          # Tool functions using @tool decorator
├── config.py         # Loads environment variables
├── .env              # Your API keys (never commit this)
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add your OpenAI API key to `.env`

```
OPENAI_API_KEY=your_openai_api_key_here
```

Get your key at: https://platform.openai.com/api-keys

### 3. Run the agent

```bash
python agent.py
```

---

## Example Queries

```
You: What's the weather in Tokyo?
You: Tell me a joke
You: What about the weather in Paris?
You: Give me another joke
```

---

## Tools

| Tool | Description | API Used |
|------|-------------|----------|
| `get_weather` | Current temperature & wind for any city | Open-Meteo (free, no key) |
| `get_joke` | Random programming/general joke | JokeAPI (free, no key) |

---

## Adding a New Tool

1. Write a function in `tools.py` with the `@tool` decorator
2. Add it to the `TOOLS` list in `tools.py`

LangChain handles the rest automatically.
