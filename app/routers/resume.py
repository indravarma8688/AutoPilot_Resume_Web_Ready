from fastapi import APIRouter, Body
from pydantic import BaseModel
from typing import List, Optional
from app.storage import append_resume
from app.llm import generate_resume_improvement

router = APIRouter()

class ResumeIn(BaseModel):
    name: str
    email: str
    skills: List[str]
    experience: str
    enhance: Optional[bool] = True

class ResumeOut(ResumeIn):
    improved_text: Optional[str] = None

@router.post("/", response_model=ResumeOut)
def build_resume(data: ResumeIn = Body(...)):
    # Optionally call LLM to improve/create resume text
    improved = generate_resume_improvement(data.dict()) if data.enhance else None
    resume_record = {**data.dict(), "improved_text": improved}
    append_resume(resume_record)
    return resume_record
