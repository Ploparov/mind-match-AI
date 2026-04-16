import json
from pathlib import Path
from typing import List
from fastapi import FastAPI
from models.question import Question
from models.submission import Submission
from services.matcher import MatcherService
from services.reasoner import ReasonerService
from collections import defaultdict
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MindMatch AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent
QUESTIONS_PATH = BASE_DIR / "data" / "questions.json"

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/questions", response_model=List[Question])
def get_questions():
    with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

@app.post("/api/submit")
async def submit_answers(submission: Submission):
    # 1. Get Questions list to know categories
    questions = get_questions()
    q_map = {q["id"]: q for q in questions}

    # 2. Score Aggregation
    company_scores = defaultdict(float)
    company_metadata = {}

    for answer in submission.answers:
        q_info = q_map.get(answer.question_no)
        if not q_info: continue
        
        # Search Pinecone for this specific answer
        matches = MatcherService.get_matches(
            question_no=answer.question_no,
            answer_text=answer.text,
            category=q_info["category"]
        )
        
        for match in matches.matches:
            c_id = match.metadata["company_id"]
            company_scores[c_id] += match.score
            # Store metadata for the company if not already stored
            if c_id not in company_metadata:
                company_metadata[c_id] = {
                    "company_name": match.metadata.get("company_name", "Unknown Company"),
                    "company_id": c_id
                }

    # 3. Get Top 3 Companies
    sorted_companies = sorted(company_scores.items(), key=lambda x: x[1], reverse=True)[:3]
    top_matches = []
    for c_id, score in sorted_companies:
        top_matches.append({
            **company_metadata[c_id],
            "total_score": score
        })

    # 4. AI Reasoning
    reasoning = ReasonerService.generate_reasoning(
        user_answers=[a.dict() for a in submission.answers],
        matched_companies=top_matches
    )

    return {
        "top_matches": top_matches,
        "reasoning": reasoning
    }
