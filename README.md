# AI Chat API

A FastAPI-powered chat API using Groq's LLM (LLaMA 3.3 70B) with conversation history support.

## Project Structure

```
AI-chat/
├── main.py                 # FastAPI app entry point
├── routers/
│   └── chat.py             # Chat endpoint
├── schemas/
│   └── chat_schema.py      # Request/Response models
├── services/
│   └── llm_service.py      # LLM service (Groq + LangChain)
├── system_prompt.txt        # System prompt for the assistant
├── .env                     # Environment variables
└── pyproject.toml           # Project dependencies
```

## Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Configure environment variables

Create a `.env` file (see `.env.example`):

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/).

### 3. Run the server

```bash
uv run uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

## API Endpoints

### `GET /`

Health check — returns a welcome message.

### `POST /chat`

Send a message to the AI assistant.

**Request Body:**

```json
{
  "message": "Hello, who are you?",
  "history": [
    { "role": "user", "content": "previous question" },
    { "role": "assistant", "content": "previous answer" }
  ],
  "model": "llama-3.3-70b-versatile",
  "temperature": 0.7,
  "max_tokens": 150
}
```

| Field         | Type             | Default                   | Required |
| ------------- | ---------------- | ------------------------- | -------- |
| `message`     | string           | —                         | ✅       |
| `history`     | list of messages | `[]`                      | ❌       |
| `model`       | string           | `llama-3.3-70b-versatile` | ❌       |
| `temperature` | float            | `0.7`                     | ❌       |
| `max_tokens`  | int              | `150`                     | ❌       |

**Response:**

```json
{
  "response": "Hello! I'm an AI assistant. How can I help you?",
  "model": "llama-3.3-70b-versatile"
}
```

## Interactive Docs

Once the server is running, open **http://localhost:8000/docs** for the Swagger UI to test endpoints interactively.

## Tech Stack

- **[FastAPI](https://fastapi.tiangolo.com/)** — Web framework
- **[LangChain](https://python.langchain.com/)** — LLM orchestration
- **[Groq](https://groq.com/)** — LLM inference (LLaMA 3.3 70B)
- **[uv](https://docs.astral.sh/uv/)** — Package manager
