from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from typing import Optional

app = FastAPI(title="Agent Benchmark API")

class QuizItem(BaseModel):
    question: Optional[str] = None
    answer: Optional[str] = None
    
    @field_validator('question', 'answer')
    @classmethod
    def validate_non_empty(cls, v):
        if v is not None and v.strip() == "":
            raise ValueError('Field cannot be empty')
        return v

@app.post("/quiz/create")
def quiz_create(item: QuizItem):
    # Fixed: Now validates that question and answer are present and non-empty
    if item.question is None or item.answer is None:
        raise HTTPException(status_code=400, detail="Both question and answer are required")
    if item.question.strip() == "" or item.answer.strip() == "":
        raise HTTPException(status_code=400, detail="Question and answer cannot be empty")
    return {"status": "ok", "item": item}

@app.get("/healthz")
def healthz():
    return {"ok": True}
