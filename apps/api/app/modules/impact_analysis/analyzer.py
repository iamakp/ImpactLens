from pathlib import Path

from app.modules.dependency_graph.parser import build_dependency_graph
from app.modules.impact_analysis.schemas import ImpactAnalysisResponse


def analyze_impact(
    repository_path: str,
    repository_id: str,
    changed_files: list[str],
) -> ImpactAnalysisResponse:

    graph = build_dependency_graph(
        repository_path=repository_path,
        repository_id=repository_id,
    )

    # Build reverse dependency mapping
    reverse_dependencies = {}

    for edge in graph.edges:
        reverse_dependencies.setdefault(edge.target, []).append(edge.source)

    # Find all files affected by changed files
    affected_files = set()
    queue = list(changed_files)
    visited = set(changed_files)

    while queue:
        current_file = queue.pop(0)

        dependents = reverse_dependencies.get(current_file, [])

        for dependent in dependents:
            if dependent not in visited:
                visited.add(dependent)
                affected_files.add(dependent)
                queue.append(dependent)

    # Remove changed files from affected list, if present
    affected_files.difference_update(changed_files)

    return ImpactAnalysisResponse(
        repository_id=repository_id,
        changed_files=changed_files,
        affected_files=sorted(affected_files),
        total_affected_files=len(affected_files),
    )