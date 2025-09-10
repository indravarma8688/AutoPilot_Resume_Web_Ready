import json
from pathlib import Path
import os
from dotenv import load_dotenv
load_dotenv()

HISTORY_FILE = Path(os.getenv("HISTORY_FILE", "./user_data/user_history.json"))
HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
if not HISTORY_FILE.exists():
    HISTORY_FILE.write_text(json.dumps({'resumes': [], 'applications': [], 'interviews': []}, indent=4))

def load_history():
    return json.loads(HISTORY_FILE.read_text())

def save_history(history):
    HISTORY_FILE.write_text(json.dumps(history, indent=4))

def append_resume(resume):
    h = load_history()
    h['resumes'].append(resume)
    save_history(h)

def append_application(app):
    h = load_history()
    h['applications'].append(app)
    save_history(h)

def append_interview(interview):
    h = load_history()
    h['interviews'].append(interview)
    save_history(h)
