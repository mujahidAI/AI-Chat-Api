from fastapi import FastAPI

from db.database import init_db
from routers.chat import router as chat_router
from routers.memory import router as memory_router

app = FastAPI(title="AI chat api")
init_db()
app.include_router(chat_router)
app.include_router(memory_router)


@app.get("/")
async def root():
    return {"message": "Hello from AI Chat!"}
