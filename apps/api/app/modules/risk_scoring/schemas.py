from pydantic import BaseModel


class RiskScoringRequest(BaseModel):
    repository_id: str
    changed_files: list[str]


class RiskScoringResponse(BaseModel):
    repository_id: str
    changed_files: list[str]
    affected_files: list[str]
    total_affected_files: int
    risk_score: float
    risk_level: str
    explanation: list[str]