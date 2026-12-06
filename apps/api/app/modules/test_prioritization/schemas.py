from pydantic import BaseModel, Field

class TestPrioritizationRequest(BaseModel):
    repository_id: str
    changed_files: list[str] = Field(min_length=1)

class TestRecommendation(BaseModel):
    test_file: str
    priority: str
    score: int
    reasons: list[str]

class TestPrioritizationResponse(BaseModel):
    repository_id: str
    changed_files: list[str]
    total_tests_found: int
    recommendations: list[TestRecommendation]
    note: str
