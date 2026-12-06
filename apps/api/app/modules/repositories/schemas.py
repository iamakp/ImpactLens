from pydantic import BaseModel, HttpUrl


class RepositoryRequest(BaseModel):
    url: HttpUrl


class RepositoryResponse(BaseModel):
    repository_id: str
    repository_name: str
    commit_sha: str
    python_files: list[str]
    total_files: int