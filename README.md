# AI Chat API

A production-structured FastAPI backend with history-aware chat and streaming, powered by Groq-hosted LLMs via LangChain.

## Features

- History-aware chat (multi-turn conversations)
- Streaming responses via Server-Sent Events
- Configurable model, temperature, and token limit per request
- Clean service/router/schema separation

## Project Structure
```
ai-answer-api/
├── main.py
├── routers/
│   └── chat.py
├── services/
│   └── llm_service.py
├── schemas/
│   └── chat_schema.py
├── system_prompt.txt
├── .env               # never committed
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/your-username/ai-answer-api.git
cd ai-answer-api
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

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/health` | Health check |
| POST | `/chat/` | History-aware chat |
| POST | `/chat/stream` | Streaming chat |

## Example Request

**POST /chat/**
```json
{
  "message": "What is a RAG pipeline?",
  "history": [
    {"role": "user", "content": "What is LangChain?"},
    {"role": "assistant", "content": "LangChain is a framework for building LLM applications."}
  ],
  "model": "llama-3.3-70b-versatile",
  "temperature": 0.7,
  "max_tokens": 150
}
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | Your Groq API key from console.groq.com |

## Models Supported

| Model | Best For |
|-------|----------|
| `llama-3.3-70b-versatile` | General use, high quality |
| `llama3-8b-8192` | Fast, lightweight tasks |
| `mixtral-8x7b-32768` | Long context (32k tokens) |