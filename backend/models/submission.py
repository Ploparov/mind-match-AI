from pydantic import BaseModel
from typing import List

class UserAnswer(BaseModel):
    question_no: int
    text: str

class Submission(BaseModel):
    user_id: str
    answers: List[UserAnswer]
