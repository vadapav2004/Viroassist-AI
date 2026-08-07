from fastapi import APIRouter
from pydantic import BaseModel

from app.reasoning.engine import ClinicalReasoningEngine


router = APIRouter(
    prefix="/reasoning",
    tags=["Reasoning"],
)


class ReasoningRequest(BaseModel):
    question: str


engine = ClinicalReasoningEngine()


@router.post("/analyze")
def analyze(request: ReasoningRequest):
    return engine.answer(request.question)
