from pydantic import BaseModel


class ImpactAnalysisRequest(BaseModel):
    repository_id: str
    changed_files: list[str]


class ImpactAnalysisResponse(BaseModel):
    repository_id: str
    changed_files: list[str]
    affected_files: list[str]
    total_affected_files: int