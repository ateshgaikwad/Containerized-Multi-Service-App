
from fastapi import FastAPI
from pydantic import BaseModel
import os
import psycopg2

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/message")
def message():
    return {"message": "Hello from backend via FastAPI!"}

