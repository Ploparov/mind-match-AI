import json
from typing import List
from fastapi import FastAPI
from models.question import Question

app = FastAPI(title="MindMatch AI Backend")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/questions", response_model=List[Question])
def get_questions():
    with open("data/questions.json", "r", encoding="utf-8") as f:
        return json.load(f)
