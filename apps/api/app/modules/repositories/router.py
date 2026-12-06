import logging

from fastapi import APIRouter, HTTPException

from .schemas import RepositoryRequest, RepositoryResponse
from .service import scan_repository

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/repositories",
    tags=["Repositories"],
)


@router.post("/scan", response_model=RepositoryResponse)
def scan_github_repository(request: RepositoryRequest):
    try:
        result = scan_repository(str(request.url))
        return RepositoryResponse(**result)

    except ValueError as exc:
        logger.exception("Invalid repository request")
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    except TimeoutError as exc:
        logger.exception("Repository scanning timed out")
        raise HTTPException(
            status_code=504,
            detail="Repository scanning timed out",
        ) from exc

    except Exception as exc:
        logger.exception("Repository scan failed")
        raise HTTPException(
            status_code=502,
            detail=f"Repository scan failed: {type(exc).__name__}: {exc}",
        ) from exc