from app.modules.impact_analysis.analyzer import analyze_impact


def test_analyze_impact(tmp_path):
    (tmp_path / "main.py").write_text(
        "from service import run\n",
        encoding="utf-8",
    )

    (tmp_path / "service.py").write_text(
        "from utils import helper\n",
        encoding="utf-8",
    )

    (tmp_path / "utils.py").write_text(
        "def helper():\n    return True\n",
        encoding="utf-8",
    )

    result = analyze_impact(
        repository_path=str(tmp_path),
        repository_id="test-repo",
        changed_files=["utils.py"],
    )

    assert result.repository_id == "test-repo"
    assert result.changed_files == ["utils.py"]
    assert "service.py" in result.affected_files
    assert "main.py" in result.affected_files
    assert result.total_affected_files == 2