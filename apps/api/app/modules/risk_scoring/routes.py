from fastapi import APIRouter, HTTPException

from app.modules.risk_scoring.scorer import calculate_risk
from app.modules.risk_scoring.schemas import RiskScoringRequest

router = APIRouter(
    prefix="/risk-scoring",
    tags=["Risk Scoring"],
)


@router.post("/calculate")
def calculate_repository_risk(request: RiskScoringRequest):
    repository_path = f"data/repositories/{request.repository_id}"

    try:
        return calculate_risk(
            repository_path=repository_path,
            repository_id=request.repository_id,
            changed_files=request.changed_files,
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Repository not found")