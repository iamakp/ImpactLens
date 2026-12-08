from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.modules.risk_scoring.scorer import calculate_risk
from app.modules.risk_scoring.schemas import RiskScoringRequest
from app.modules.repositories.service import REPOSITORY_DIR

router = APIRouter(
    prefix="/risk-scoring",
    tags=["Risk Scoring"],
)


@router.post("/calculate")
def calculate_repository_risk(request: RiskScoringRequest):
    try:
        repository_id = str(UUID(request.repository_id))
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid repository ID",
        )

    repository_path = (REPOSITORY_DIR / repository_id).resolve()

    if repository_path.parent != REPOSITORY_DIR.resolve():
        raise HTTPException(status_code=400, detail="Invalid repository path")

    if not repository_path.is_dir():
        raise HTTPException(
            status_code=404,
            detail="Repository not found. Scan it again first.",
        )

    try:
        return calculate_risk(
            repository_path=str(repository_path),
            repository_id=repository_id,
            changed_files=request.changed_files,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Risk calculation failed: {exc}",
        ) from exc