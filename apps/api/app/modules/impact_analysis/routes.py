from fastapi import APIRouter, HTTPException

from app.modules.impact_analysis.analyzer import analyze_impact
from app.modules.impact_analysis.schemas import ImpactAnalysisRequest

router = APIRouter(
    prefix="/impact-analysis",
    tags=["Impact Analysis"]
)


@router.post("/analyze")
def analyze_repository_impact(request: ImpactAnalysisRequest):
    repository_path = f"data/repositories/{request.repository_id}"

    try:
        result = analyze_impact(
            repository_path=repository_path,
            repository_id=request.repository_id,
            changed_files=request.changed_files
        )

        return result

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )