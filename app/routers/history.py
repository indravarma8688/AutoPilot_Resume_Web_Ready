from fastapi import APIRouter, HTTPException
from app.storage import load_history, save_history

router = APIRouter()

@router.get("/")
def get_history():
    return load_history()
