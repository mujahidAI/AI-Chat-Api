# AI Chat API

A production-structured FastAPI backend with history-aware chat, streaming, persistent memory chat, and structured output, powered by Groq-hosted LLMs via LangChain.

## Features

- History-aware chat (multi-turn conversations)
- Streaming responses via Server-Sent Events
- **Persistent memory chat** — session-based conversations stored in SQLite
- Session management — retrieve, list, and delete chat sessions
- Structured output with Pydantic validation (e.g. movie recommendations)
- Configurable model, temperature, and token limit per request
- Clean service/router/schema separation

## Storage

Memory chat sessions are persisted in a local **SQLite** database (`chat_history.db`), which is created automatically on first run. No external database setup is required.

## Project Structure

```
AI-chat/
├── main.py
├── routers/
│   ├── chat.py
│   └── memory.py          # memory chat endpoints
├── services/
│   ├── llm_service.py
│   ├── prompt_loader.py
│   └── prompts/
│       ├── system_prompt.txt
│       └── format_instruction_prompt.txt
├── schemas/
│   └── chat_schema.py
├── db/
│   └── database.py        # SQLite setup & init
├── memory/
│   └── chat_memory.py     # session history CRUD
├── .env               # never committed
├── .gitignore
├── pyproject.toml
└── README.md
```

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/your-username/AI-chat.git
cd AI-chat
```

**2. Install dependencies**

```bash
uv sync
```

**3. Create your `.env` file**

```
GROQ_API_KEY=your_groq_api_key_here
```

**4. Run the server**

```bash
uvicorn main:app --reload
```

API will be live at `http://127.0.0.1:8000`
Swagger docs at `http://127.0.0.1:8000/docs`

## Docker

Make sure your `.env` file is created, then:

**Using Docker Compose (recommended)**

```bash
docker compose up --build
```

To run in the background:

```bash
docker compose up --build -d
```

To stop:

```bash
docker compose down
```

**Using Docker directly**

```bash
docker build -t ai-chat .
docker run -p 8000:8000 --env-file .env ai-chat
```

## Endpoints

| Method | URL                         | Description                      |
| ------ | --------------------------- | -------------------------------- |
| GET    | `/`                         | Health check                     |
| POST   | `/chat/`                    | History-aware chat               |
| POST   | `/chat/stream`              | Streaming chat                   |
| POST   | `/chat/structured`          | Structured movie recommendations |
| POST   | `/chat/memory/`             | Chat with persistent memory      |
| GET    | `/chat/memory/{session_id}` | Get session history              |
| DELETE | `/chat/memory/{session_id}` | Delete a session                 |
| GET    | `/chat/memory/`             | List all sessions                |

## Example Requests

**POST /chat/**

```json
{
  "message": "What is a RAG pipeline?",
  "history": [
    { "role": "user", "content": "What is LangChain?" },
    {
      "role": "assistant",
      "content": "LangChain is a framework for building LLM applications."
    }
  ],
  "model": "llama-3.3-70b-versatile",
  "temperature": 0.7,
  "max_tokens": 250
}
```

**POST /chat/structured**

```json
{
  "message": "Recommend scary horror movies from the 90s",
  "num_recommendations": 3,
  "model": "llama-3.3-70b-versatile",
  "temperature": 0.4,
  "max_tokens": 250
}
```

**Example structured response:**

```json
{
  "recommendations": [
    {
      "title": "Scream",
      "year": 1996,
      "genre": "Horror",
      "reason": "Classic scary horror movie from the 90s",
      "rating": 7.3
    }
  ],
  "total": 1
}
```

**POST /chat/memory/**

```json
{
  "session_id": "user-123",
  "message": "What is quantum computing?",
  "model": "llama-3.3-70b-versatile",
  "temperature": 0.7,
  "max_tokens": 500
}
```

**Example memory chat response:**

```json
{
  "session_id": "user-123",
  "response": "Quantum computing is a type of computation that...",
  "model": "llama-3.3-70b-versatile"
}
```

**GET /chat/memory/user-123**

```json
{
  "session_id": "user-123",
  "message_count": 2,
  "history": [
    { "role": "user", "content": "What is quantum computing?" },
    {
      "role": "assistant",
      "content": "Quantum computing is a type of computation that..."
    }
  ]
}
```

## Environment Variables

| Variable       | Description                             |
| -------------- | --------------------------------------- |
| `GROQ_API_KEY` | Your Groq API key from console.groq.com |

## Models Supported

| Model                     | Best For                  |
| ------------------------- | ------------------------- |
| `llama-3.3-70b-versatile` | General use, high quality |
| `llama3-8b-8192`          | Fast, lightweight tasks   |
| `mixtral-8x7b-32768`      | Long context (32k tokens) |
