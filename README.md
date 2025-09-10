# AutoPilot Resume & Career Strategist — Web (FastAPI + LangChain)

Converted from the provided CLI project into a web service using FastAPI and LangChain.
Run:
1. Copy `.env.example` to `.env` and add your OPENAI_API_KEY (or configure another LLM).
2. pip install -r requirements.txt
3. uvicorn app.main:app --reload

Endpoints:
- POST /resume -> build or enhance a resume (uses LangChain/LLM to improve resume text)
- GET /jobs -> search dummy jobs (same as CLI but via HTTP)
- POST /interview -> simulate interview questions and optionally evaluate answers via LLM
- GET /history -> view saved history (JSON file)


## Quickstart

```bash
# 1. Setup environment
cp .env.example .env
# edit .env and add your OPENAI_API_KEY

# 2. Install deps
pip install -r requirements.txt

# 3. Run server (development)
uvicorn app.main:app --reload

# OR run in production with gunicorn:
gunicorn -k uvicorn.workers.UvicornWorker app.main:app
```

Then open: http://127.0.0.1:8000/docs
