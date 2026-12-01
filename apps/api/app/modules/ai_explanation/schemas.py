from pydantic import BaseModel


class AIExplanationRequest(BaseModel):
    repository_id: str
    changed_files: list[str]


class AIExplanationResponse(BaseModel):
    repository_id: str
    changed_files: list[str]
    affected_files: list[str]
    risk_score: float
    risk_level: str
    summary: str
    reasoning: list[str]
    recommendations: list[str]
    suggested_tests: list[str]