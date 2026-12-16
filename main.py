import os
from contextlib import asynccontextmanager

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel

from config import settings


def connect():
    return psycopg.connect(settings.database_url)


@asynccontextmanager
async def lifespan(app: FastAPI):
    with connect() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS messages ("
            "id SERIAL PRIMARY KEY, author TEXT, text TEXT)"
        )
        # expand: только добавляем nullable-колонку, ничего не удаляем
        conn.execute("ALTER TABLE messages ADD COLUMN IF NOT EXISTS email TEXT")
    yield


app = FastAPI(lifespan=lifespan)


class Message(BaseModel):
    author: str
    text: str
    email: str | None = None


@app.get("/")
def index():
    return {"message": settings.greeting}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": os.getenv("APP_VERSION", "dev")}


@app.get("/messages")
def list_messages():
    with connect() as conn:
        rows = conn.execute(
            "SELECT author, text, email FROM messages ORDER BY id DESC"
        ).fetchall()
    return [{"author": a, "text": t, "email": e} for a, t, e in rows]


@app.post("/messages")
def add_message(message: Message):
    with connect() as conn:
        conn.execute(
            "INSERT INTO messages (author, text, email) VALUES (%s, %s, %s)",
            (message.author, message.text, message.email),
        )
    return {"ok": True}
