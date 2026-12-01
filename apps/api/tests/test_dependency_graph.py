
from pathlib import Path

from app.modules.dependency_graph.parser import (
    build_dependency_graph,
)


def test_build_dependency_graph(tmp_path):
    (tmp_path / "main.py").write_text(
        "from utils import greet\n",
        encoding="utf-8",
    )

    (tmp_path / "utils.py").write_text(
        "def greet():\n    return 'Hello'\n",
        encoding="utf-8",
    )

    result = build_dependency_graph(
        repository_path=str(tmp_path),
        repository_id="test-repo",
    )

    assert result.repository_id == "test-repo"
    assert result.total_files == 2
    assert result.total_dependencies == 1

    assert result.edges[0].source == "main.py"
    assert result.edges[0].target == "utils.py"
