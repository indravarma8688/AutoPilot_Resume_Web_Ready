from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from app.storage import append_application

router = APIRouter()

class Job(BaseModel):
    title: str
    company: str
    location: str

@router.get("/", response_model=List[Job])
def search_jobs(query: str, location: str = ""):
    # Dummy implementation — replace with real job scraping or API later
    jobs = [
        {"title": f"{query} Engineer", "company": "TechCorp", "location": location},
        {"title": f"Senior {query} Specialist", "company": "Innovate Ltd", "location": location}
    ]
    append_application({"query": query, "location": location, "results": jobs})
    return jobs
