# MindMatch AI Backend Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a functional FastAPI backend that handles perspective-based job matching using Pinecone vector search and Gemini 1.5 Pro reasoning.

**Architecture:** A stateless FastAPI application with three primary services: Questions (data provider), Matcher (Pinecone vector search with metadata filtering), and Reasoner (Gemini 1.5 Pro). It uses an iterative search approach (10 queries) to aggregate similarity scores.

**Tech Stack:** FastAPI, Pydantic, Pinecone-client, Google-generativeai, Uvicorn, Pytest.

---

### Task 1: Project Initialization

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/main.py`
- Create: `backend/.env.example`

- [ ] **Step 1: Create requirements.txt**
```text
fastapi==0.110.0
uvicorn==0.27.1
pydantic==2.6.3
pydantic-settings==2.2.1
pinecone-client==3.1.0
google-generativeai==0.4.1
python-dotenv==1.0.1
pytest==8.0.2
httpx==0.27.0
```

- [ ] **Step 2: Create .env.example**
```text
PINECONE_API_KEY=your_pinecone_key
PINECONE_INDEX_NAME=mindmatch-index
GOOGLE_API_KEY=your_gemini_key
```

- [ ] **Step 3: Create initial main.py**
```python
from fastapi import FastAPI

app = FastAPI(title="MindMatch AI Backend")

@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

- [ ] **Step 4: Verify setup with a test**
Run: `cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && pytest tests/test_health.py` (Wait, create test file first)

- [ ] **Step 5: Create health check test**
File: `backend/tests/test_health.py`
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
```

- [ ] **Step 6: Commit**
`git add backend/ && git commit -m "chore: initial backend setup"`

---

### Task 2: Questions API

**Files:**
- Create: `backend/models/question.py`
- Create: `backend/data/questions.json`
- Modify: `backend/main.py`

- [ ] **Step 1: Create questions data**
File: `backend/data/questions.json`
```json
[
  { "id": 1, "text": "คุณคิดอย่างไรกับการทำงานเป็นทีม?", "category": "Teamwork", "bubbles": ["ชอบมาก", "ชอบอิสระ", "ชอบนำทีม"] },
  { "id": 2, "text": "คุณจัดการกับความขัดแย้งอย่างไร?", "category": "Conflict Resolution", "bubbles": ["ประนีประนอม", "คุยตรงๆ", "ใช้เหตุผล"] }
]
```
*(Repeat for 10 questions based on spec)*

- [ ] **Step 2: Create Questions Model**
File: `backend/models/question.py`
```python
from pydantic import BaseModel
from typing import List

class Question(BaseModel):
    id: int
    text: str
    category: str
    bubbles: List[str]
```

- [ ] **Step 3: Implement GET /api/questions**
Modify `backend/main.py`:
```python
import json
from models.question import Question

@app.get("/api/questions", response_model=List[Question])
def get_questions():
    with open("data/questions.json", "r", encoding="utf-8") as f:
        return json.load(f)
```

- [ ] **Step 4: Verify with test**
`pytest backend/tests/test_questions.py`

---

### Task 3: Pinecone Integration (Matcher Service)

**Files:**
- Create: `backend/services/matcher.py`
- Create: `backend/config.py`

- [ ] **Step 1: Create Config**
File: `backend/config.py`
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    pinecone_api_key: str
    pinecone_index_name: str
    google_api_key: str
    
    class Config:
        env_file = ".env"

settings = Settings()
```

- [ ] **Step 2: Implement Matcher Service**
File: `backend/services/matcher.py`
```python
from pinecone import Pinecone
from config import settings

pc = Pinecone(api_key=settings.pinecone_api_key)
index = pc.Index(settings.pinecone_index_name)

class MatcherService:
    @staticmethod
    def get_matches(question_no: int, answer_text: str, category: str):
        # Prefix Padding Strategy
        query_text = f"Perspective on {category}: {answer_text}"
        
        # Pinecone Inference API call
        # Note: Using pinecone inference for embedding
        results = index.query(
            vector=pc.inference.embed(
                model="multilingual-e5-large",
                inputs=[query_text],
                parameters={"input_type": "query"}
            )[0].values,
            top_k=5,
            filter={"question_no": question_no},
            include_metadata=True
        )
        return results
```

---

### Task 4: Gemini Integration (Reasoner Service)

**Files:**
- Create: `backend/services/reasoner.py`

- [ ] **Step 1: Implement Reasoner Service**
File: `backend/services/reasoner.py`
```python
import google.generativeai as genai
from config import settings

genai.configure(api_key=settings.google_api_key)
model = genai.GenerativeModel('gemini-3-flash-preview')

class ReasonerService:
    @staticmethod
    def generate_reasoning(user_answers, matched_companies):
        prompt = f"Analyze these answers: {user_answers} and these companies: {matched_companies}. Why are they a match? Answer in Thai."
        response = model.generate_content(prompt)
        return response.text
```

---

### Task 5: Submit API and Score Aggregation

**Files:**
- Modify: `backend/main.py`
- Create: `backend/models/submission.py`

- [ ] **Step 1: Define Submission Models**
File: `backend/models/submission.py`
```python
from pydantic import BaseModel
from typing import List

class Answer(BaseModel):
    question_no: int
    text: str

class Submission(BaseModel):
    user_id: str
    answers: List[Answer]
```

- [ ] **Step 2: Implement POST /api/submit**
Logic:
1. Loop 10 answers.
2. Call `MatcherService.get_matches` for each.
3. Aggregate scores per `company_id`.
4. Get Top 3 companies.
5. Call `ReasonerService.generate_reasoning`.
6. Return combined result.

---
