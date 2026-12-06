from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.modules.dependency_graph.parser import build_dependency_graph
from app.modules.dependency_graph.schemas import (
    DependencyGraphRequest,
    DependencyGraphResponse,
)
from app.modules.repositories.service import REPOSITORY_DIR


router = APIRouter(
    prefix="/dependency-graph",
    tags=["Dependency Graph"],
)


@router.post("/generate", response_model=DependencyGraphResponse)
def generate_dependency_graph(request: DependencyGraphRequest):

    try:
        repository_id = str(UUID(request.repository_id))
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid repository ID",
        )

    repository_path = (REPOSITORY_DIR / repository_id).resolve()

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
        return build_dependency_graph(
            repository_path=str(repository_path),
            repository_id=repository_id,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Dependency graph generation failed: {exc}",
        ) from exc