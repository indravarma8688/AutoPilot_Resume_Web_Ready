from fastapi import APIRouter, Body
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from app.llm import generate_interview_questions, evaluate_answers
from app.storage import append_interview

router = APIRouter()

class InterviewIn(BaseModel):
    role: str
    answers: Optional[List[Dict[str, str]]] = None  # List of {question, answer}

class InterviewOut(BaseModel):
    role: str
    questions: List[str]
    evaluation: Optional[Any] = None

@router.post("/", response_model=InterviewOut)
def simulate_interview(payload: InterviewIn = Body(...)):
    questions = generate_interview_questions(payload.role)
    evaluation = None
    if payload.answers:
        evaluation = evaluate_answers(questions, payload.answers)
    record = {"role": payload.role, "qa": payload.answers or [], "questions": questions}
    append_interview(record)
    return {"role": payload.role, "questions": questions, "evaluation": evaluation}
