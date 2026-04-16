from pydantic import BaseModel, Field
from typing import List, Optional

# --- 1. Question & Input ---
class Question(BaseModel):
    id: int = Field(..., description="ลำดับของคำถาม 1-10")
    text: str = Field(..., description="ตัวคำถามภาษาไทย")
    bubbles: List[str] = Field(..., description="ตัวเลือกคำตอบแบบ Bubble")

class AnswerEntry(BaseModel):
    question_no: int
    text: str

class UserSubmission(BaseModel):
    user_id: str
    answers: List[AnswerEntry]

# --- 2. Company & Matching ---
class IdealAnswer(BaseModel):
    question_no: int
    text: str

class Company(BaseModel):
    company_id: str
    company_name: str
    company_description: Optional[str] = None
    ideal_answers: List[IdealAnswer]

# --- 3. Results & AI Reasoning ---
class ScoreDetail(BaseModel):
    question_no: int
    score: float 

class MatchResult(BaseModel):
    company_id: str
    company_name: str
    total_score: float
    score_details: List[ScoreDetail]
    ai_reasoning: str # เหตุผลที่ AI วิเคราะห์เฉพาะบริษัทนี้

class FinalMatchResponse(BaseModel):
    user_id: str
    suggestions: List[MatchResult] # รายการบริษัท Top N ที่ AI แนะนำ
    overall_summary: Optional[str] = Field(None, description="บทสรุปทัศนคติภาพรวม")