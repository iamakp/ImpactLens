from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.modules.impact_analysis.analyzer import analyze_impact
from app.modules.impact_analysis.schemas import ImpactAnalysisRequest
from app.modules.repositories.service import REPOSITORY_DIR

router = APIRouter(
    prefix="/impact-analysis",
    tags=["Impact Analysis"],
)


@router.post("/analyze")
def analyze_repository_impact(request: ImpactAnalysisRequest):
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
        return analyze_impact(
            repository_path=str(repository_path),
            repository_id=repository_id,
            changed_files=request.changed_files,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Impact analysis failed: {exc}",
        ) from exc