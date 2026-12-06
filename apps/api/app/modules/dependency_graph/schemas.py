from pydantic import BaseModel


class DependencyGraphRequest(BaseModel):
    repository_id: str


class DependencyEdge(BaseModel):
    source: str
    target: str


class DependencyGraphResponse(BaseModel):
    repository_id: str
    nodes: list[str]
    edges: list[DependencyEdge]
    total_files: int
    total_dependencies: int