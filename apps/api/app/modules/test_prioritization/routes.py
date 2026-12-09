from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.modules.test_prioritization.schemas import (
    TestPrioritizationRequest,
    TestPrioritizationResponse,
)

from app.modules.test_prioritization.service import prioritize_tests

from app.modules.repositories.service import REPOSITORY_DIR


router = APIRouter(
    prefix="/test-prioritization",
    tags=["Test Prioritization"],
)


@router.post(
    "/prioritize",
    response_model=TestPrioritizationResponse,
)
def prioritize_repository_tests(request: TestPrioritizationRequest):

    try:
        repository_id = str(UUID(request.repository_id))

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid repository ID",
        )

    repository_path = (
        REPOSITORY_DIR / repository_id
    ).resolve()

    if repository_path.parent != REPOSITORY_DIR.resolve():
        raise HTTPException(
            status_code=400,
            detail="Invalid repository path",
        )

    if not repository_path.is_dir():
        raise HTTPException(
            status_code=404,
            detail="Repository not found. Scan it again first.",
        )

    try:
        result = prioritize_tests(
            repository_path=str(repository_path),
            changed_files=request.changed_files,
        )

        return TestPrioritizationResponse(
            repository_id=repository_id,
            changed_files=request.changed_files,
            **result,
        )

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Repository not found",
        )