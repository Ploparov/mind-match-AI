import json
import logging
from pathlib import Path
from typing import List
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.question import Question
from models.submission import Submission
from services.matcher import MatcherService
from services.reasoner import ReasonerService
from collections import defaultdict
from config import settings

# Configure logging
logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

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
    logger.info(f"Received new submission from user: {submission.user_id}")
    logger.debug(
        f"Submission payload:\n{json.dumps(submission.dict(), indent=2, ensure_ascii=False)}"
    )

    # 1. Get Questions list to know categories
    logger.info("Step 1: Fetching questions to determine categories.")
    questions = get_questions()
    q_map = {q["id"]: q for q in questions}

    # 2. Score Aggregation
    logger.info("Step 2: Aggregating scores by querying Pinecone for each answer.")
    company_scores = defaultdict(float)
    company_metadata = {}

    for answer in submission.answers:
        q_info = q_map.get(answer.question_no)
        if not q_info:
            continue

        # Search Pinecone for this specific answer
        logger.debug(
            f"Querying Pinecone for Question {answer.question_no} (Namespace: {answer.question_no})"
        )
        matches = MatcherService.get_matches(
            question_no=answer.question_no,
            answer_text=answer.text,
            category=q_info["category"],
        )

        logger.debug(f"Matches for Q{answer.question_no}:")
        for match in matches.matches:
            c_id = match.metadata["company_id"]
            c_name = match.metadata.get("company_name", "Unknown Company")
            score = match.score

            logger.debug(f"  - {c_name} ({c_id}): {score:.4f}")

            company_scores[c_id] += score
            # Store metadata for the company if not already stored
            if c_id not in company_metadata:
                company_metadata[c_id] = {
                    "company_name": c_name, 
                    "company_id": c_id,
                    "culture_samples": []
                }
            
            # Add answer sample for AI context (limit to avoid too much context)
            if len(company_metadata[c_id]["culture_samples"]) < 5:
                original_text = match.metadata.get("original_text", "")
                if original_text:
                    company_metadata[c_id]["culture_samples"].append(original_text)

    # 3. Get Top 3 Companies
    # 3. Prepare Candidates for AI Selection
    logger.info(f"Step 3: Preparing candidates for AI selection. (Pool size: {len(company_scores)})")

    # Send up to 10 top scoring companies as candidates for the AI to choose from
    sorted_candidates = sorted(company_scores.items(), key=lambda x: x[1], reverse=True)[:10]
    candidate_data = []
    for c_id, score in sorted_candidates:
        candidate_data.append({
            **company_metadata[c_id],
            "pinecone_score": score
        })

    # 4. AI Selection & Reasoning
    logger.info("Step 4: Delegating final selection and reasoning to Gemini AI.")
    ai_result = ReasonerService.select_and_analyze(
        user_answers=[a.dict() for a in submission.answers],
        candidates=candidate_data,
        top_n=settings.llm_top_n
    )
    logger.info("Selection and reasoning complete.")

    response_data = {
        "top_matches": ai_result.get("selected_matches", []),
        "overall_analysis": ai_result.get("overall_analysis", ""),
        "session_id": submission.user_id
    }

    logger.info(f"Submission processing complete for user: {submission.user_id}")
    logger.debug(f"Response payload:\n{json.dumps(response_data, indent=2, ensure_ascii=False)}")

    return response_data
    )

    return response_data
