"""
FastAPI サーバー: Chrome拡張からの問題を受け取り解答を返す

起動方法:
  uvicorn main:app --host 127.0.0.1 --port 8000
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from detector import detect_type
from solver import solve

app = FastAPI(title="SPI Solver API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Chrome拡張からのアクセスを許可
    allow_methods=["POST"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str
    choices: list[str] = []
    question_type: str = ""  # 空の場合は自動判定


class AnswerResponse(BaseModel):
    answer: str | None
    question_type: str
    confidence: str  # "high" | "low"


@app.post("/solve", response_model=AnswerResponse)
def solve_question(req: QuestionRequest):
    qtype = req.question_type or detect_type(req.question)
    answer = solve(qtype, req.question, req.choices)

    return AnswerResponse(
        answer=answer,
        question_type=qtype,
        confidence="high" if answer else "low",
    )


@app.get("/health")
def health():
    return {"status": "ok"}
