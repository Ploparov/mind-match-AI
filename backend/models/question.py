from pydantic import BaseModel
from typing import List

class Question(BaseModel):
    id: int
    text: str
    category: str
    bubbles: List[str]
