from fastapi import FastAPI, HTTPException
from app.routers import resume, jobs, interview, history

app = FastAPI(title="AutoPilot Resume & Career Strategist")

app.include_router(resume.router, prefix="/resume", tags=["resume"])
app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(interview.router, prefix="/interview", tags=["interview"])
app.include_router(history.router, prefix="/history", tags=["history"])

@app.get("/")
def read_root():
    return {"message": "Welcome to AutoPilot Resume & Career Strategist API"}
