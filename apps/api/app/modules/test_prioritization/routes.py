from fastapi import APIRouter, HTTPException
from app.modules.test_prioritization.schemas import (
    TestPrioritizationRequest, TestPrioritizationResponse
)
from app.modules.test_prioritization.service import prioritize_tests

router = APIRouter(prefix="/test-prioritization", tags=["Test Prioritization"])

@router.post("/prioritize", response_model=TestPrioritizationResponse)
def prioritize_repository_tests(request: TestPrioritizationRequest):
    repository_path = f"data/repositories/{request.repository_id}"
    try:
        result = prioritize_tests(repository_path, request.changed_files)
        return TestPrioritizationResponse(
            repository_id=request.repository_id,
            changed_files=request.changed_files,
            **result,
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Repository not found")
