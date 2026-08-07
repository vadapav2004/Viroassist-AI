from pydantic import BaseModel


class ClinicalReport(BaseModel):
    summary: str
    evidence: list[str]
    possible_interpretation: str
    recommended_next_steps: list[str]
    limitations: list[str]
