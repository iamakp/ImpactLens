
import ast
from pathlib import Path

from app.modules.dependency_graph.schemas import (
    DependencyEdge,
    DependencyGraphResponse,
)


def build_dependency_graph(
    repository_path: str,
    repository_id: str,
) -> DependencyGraphResponse:

    root = Path(repository_path)

    if not root.exists():
        raise FileNotFoundError(
            f"Repository path not found: {repository_path}"
        )

    python_files = list(root.rglob("*.py"))

    module_map = {}

    # Step 1: Create a map of Python module names to file paths
    for file_path in python_files:
        relative_path = file_path.relative_to(root)

        if relative_path.name == "__init__.py":
            module_name = ".".join(relative_path.parent.parts)
        else:
            module_name = ".".join(relative_path.with_suffix("").parts)

        if module_name:
            module_map[module_name] = relative_path.as_posix()

    edges = []

    # Step 2: Read imports from every Python file
    for file_path in python_files:
        relative_path = file_path.relative_to(root)
        source = relative_path.as_posix()

        if relative_path.name == "__init__.py":
            current_module = ".".join(relative_path.parent.parts)
        else:
            current_module = ".".join(relative_path.with_suffix("").parts)

        try:
            source_code = file_path.read_text(encoding="utf-8")
            tree = ast.parse(source_code)
        except (SyntaxError, UnicodeDecodeError, OSError):
            continue

        # Step 3: Find import statements
        for node in ast.walk(tree):

            imported_modules = []

            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported_modules.append(alias.name)

            elif isinstance(node, ast.ImportFrom):
                base_module = node.module or ""

                if node.level > 0:
                    package = current_module

                    if relative_path.name != "__init__.py":
                        package = package.rpartition(".")[0]

                    try:
                        from importlib.util import resolve_name

                        base_module = resolve_name(
                            "." * node.level + base_module,
                            package,
                        )
                    except (ImportError, ValueError):
                        continue

                imported_modules.append(base_module)

                for alias in node.names:
                    if alias.name != "*":
                        imported_modules.append(
                            f"{base_module}.{alias.name}"
                            if base_module
                            else alias.name
                        )

            # Step 4: Match imports with local Python files
            for module in imported_modules:
                target_path = module_map.get(module)

                if target_path and target_path != source:
                    edges.append(
                        DependencyEdge(
                            source=source,
                            target=target_path,
                        )
                    )

    # Step 5: Remove duplicate dependencies
    unique_edges = {
        (edge.source, edge.target): edge
        for edge in edges
    }

    final_edges = list(unique_edges.values())

    return DependencyGraphResponse(
        repository_id=repository_id,
        nodes=[
            path.relative_to(root).as_posix()
            for path in python_files
        ],
        edges=final_edges,
        total_files=len(python_files),
        total_dependencies=len(final_edges),
    )
