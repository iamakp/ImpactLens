from fastapi import APIRouter, HTTPException

from app.modules.ai_explanation.schemas import AIExplanationRequest
from app.modules.ai_explanation.explainer import generate_explanation

router = APIRouter(
    prefix="/ai-explanation",
    tags=["AI Impact Explanation"],
)


@router.post("/generate")
def explain_impact(request: AIExplanationRequest):
    repository_path = f"data/repositories/{request.repository_id}"

    try:
        result = generate_explanation(
            repository_path=repository_path,
            repository_id=request.repository_id,
            changed_files=request.changed_files,
        )

        return result

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Repository not found",
        )