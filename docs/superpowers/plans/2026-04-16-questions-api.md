# Questions API Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement the Questions API endpoint `GET /api/questions` to return a standard set of 10 questions.

**Architecture:** Use Pydantic for data validation and read questions from a JSON file stored in `backend/data/`.

**Tech Stack:** FastAPI, Pydantic, Pytest.

---

### Task 1: Setup Question Data and Model

**Files:**
- Create: `backend/data/questions.json`
- Create: `backend/models/question.py`

- [ ] **Step 1: Create questions data directory**
Run: `mkdir -p backend/data`

- [ ] **Step 2: Create questions data file**
File: `backend/data/questions.json`
```json
[
  { "id": 1, "text": "คุณคิดอย่างไรกับการทำงานเป็นทีม?", "category": "Teamwork", "bubbles": ["ชอบมาก", "ชอบอิสระ", "ชอบนำทีม"] },
  { "id": 2, "text": "คุณจัดการกับความขัดแย้งอย่างไร?", "category": "Conflict Resolution", "bubbles": ["ประนีประนอม", "คุยตรงๆ", "ใช้เหตุผล"] },
  { "id": 3, "text": "คุณให้ความสำคัญกับอะไรมากที่สุดในการทำงาน?", "category": "Work Value", "bubbles": ["เงินเดือน", "ความก้าวหน้า", "ความสมดุล"] },
  { "id": 4, "text": "คุณชอบสภาพแวดล้อมการทำงานแบบไหน?", "category": "Environment", "bubbles": ["เงียบสงบ", "คึกคัก", "ทำงานจากที่ไหนก็ได้"] },
  { "id": 5, "text": "คุณมองหาอะไรจากหัวหน้างาน?", "category": "Leadership", "bubbles": ["สอนงาน", "ให้อิสระ", "ตัดสินใจเด็ดขาด"] },
  { "id": 6, "text": "คุณจัดการกับความกดดันอย่างไร?", "category": "Stress Management", "bubbles": ["ออกกำลังกาย", "วางแผนล่วงหน้า", "ปรึกษาเพื่อนร่วมงาน"] },
  { "id": 7, "text": "คุณคิดอย่างไรกับการเรียนรู้สิ่งใหม่ๆ?", "category": "Learning", "bubbles": ["ชอบมาก", "ถ้าจำเป็น", "ชอบทำสิ่งที่ถนัด"] },
  { "id": 8, "text": "คุณให้ความสำคัญกับการตรงต่อเวลาแค่ไหน?", "category": "Punctuality", "bubbles": ["มากที่สุด", "ยืดหยุ่นได้", "เน้นผลงานมากกว่า"] },
  { "id": 9, "text": "คุณชอบการสื่อสารแบบไหนในองค์กร?", "category": "Communication", "bubbles": ["ประชุม", "แชท", "อีเมล"] },
  { "id": 10, "text": "เป้าหมายในอีก 5 ปีข้างหน้าของคุณคืออะไร?", "category": "Ambition", "bubbles": ["ผู้เชี่ยวชาญ", "หัวหน้างาน", "เจ้าของธุรกิจ"] }
]
```

- [ ] **Step 3: Create Questions Model directory**
Run: `mkdir -p backend/models`

- [ ] **Step 4: Create Questions Model file**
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

- [ ] **Step 5: Create `backend/models/__init__.py`**
Run: `touch backend/models/__init__.py`

---

### Task 2: Implement Questions API with TDD

**Files:**
- Create: `backend/tests/test_questions.py`
- Modify: `backend/main.py`

- [ ] **Step 1: Write the failing test**
File: `backend/tests/test_questions.py`
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_questions():
    response = client.get("/api/questions")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 10
    assert data[0]["text"] == "คุณคิดอย่างไรกับการทำงานเป็นทีม?"
```

- [ ] **Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_questions.py`
Expected: 404 Not Found (endpoint not implemented yet)

- [ ] **Step 3: Implement GET /api/questions**
Modify: `backend/main.py`
```python
import json
import os
from fastapi import FastAPI
from models.question import Question
from typing import List

app = FastAPI(title="MindMatch AI Backend")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/questions", response_model=List[Question])
def get_questions():
    base_path = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_path, "data", "questions.json")
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)
```

- [ ] **Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_questions.py`
Expected: 1 passed

- [ ] **Step 5: Verify all tests pass**
Run: `pytest backend/tests`

- [ ] **Step 6: Commit**
Run: `git add backend/ && git commit -m "feat: add questions API"`
