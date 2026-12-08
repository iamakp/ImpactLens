from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.modules.ai_explanation.schemas import AIExplanationRequest
from app.modules.ai_explanation.explainer import generate_explanation
from app.modules.repositories.service import REPOSITORY_DIR

router = APIRouter(
    prefix="/ai-explanation",
    tags=["AI Impact Explanation"],
)


@router.post("/generate")
def explain_impact(request: AIExplanationRequest):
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
        return generate_explanation(
            repository_path=str(repository_path),
            repository_id=repository_id,
            changed_files=request.changed_files,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"AI explanation failed: {exc}",
        ) from exc