import json
from pathlib import Path
from typing import List
from fastapi import FastAPI
from models.question import Question

app = FastAPI(title="MindMatch AI Backend")

BASE_DIR = Path(__file__).resolve().parent
QUESTIONS_PATH = BASE_DIR / "data" / "questions.json"

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/questions", response_model=List[Question])
def get_questions():
    with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)
