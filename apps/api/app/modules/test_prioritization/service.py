import ast
import re
from pathlib import Path

IGNORED = {".git", ".venv", "venv", "__pycache__", "node_modules", ".tox"}

def _module_name(path: str) -> str:
    value = Path(path).with_suffix("").as_posix().replace("/", ".")
    return value.removesuffix(".__init__")

def _read_imports(path: Path) -> set[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, SyntaxError):
        return set()
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module)
    return found

def prioritize_tests(repository_path: str, changed_files: list[str]) -> dict:
    root = Path(repository_path).resolve()
    if not root.exists():
        raise FileNotFoundError(repository_path)

    safe_changed = []
    for item in changed_files:
        candidate = (root / item).resolve()
        if root not in candidate.parents or not candidate.is_file():
            continue
        safe_changed.append(Path(item).as_posix())

    changed_modules = {_module_name(p) for p in safe_changed}
    changed_stems = {Path(p).stem.lower() for p in safe_changed}
    tests = []
    for path in root.rglob("*.py"):
        rel = path.relative_to(root)
        if any(part in IGNORED for part in rel.parts):
            continue
        name = path.name.lower()
        if name.startswith("test_") or name.endswith("_test.py") or "tests" in rel.parts:
            tests.append(path)

    recommendations = []
    for test in sorted(tests):
        rel = test.relative_to(root).as_posix()
        imports = _read_imports(test)
        score, reasons = 0, []

        test_stem = test.stem.lower()
        for stem in changed_stems:
            if stem and (stem in test_stem or test_stem.removeprefix("test_") == stem):
                score += 60
                reasons.append(f"Test filename matches changed module '{stem}'.")

        for module in changed_modules:
            if any(imp == module or imp.startswith(module + ".") or module.startswith(imp + ".") for imp in imports):
                score += 45
                reasons.append(f"Test imports or references changed module '{module}'.")

        # Common test naming convention: test_<module>.py
        if any(test_stem in {"test_" + s, s + "_test"} for s in changed_stems):
            score += 30
            reasons.append("Test filename follows the changed module's test naming convention.")

        if score == 0:
            # Keep unrelated tests visible, but rank them lower.
            score = 10
            reasons.append("No direct relationship detected; consider running in the full suite.")

        score = min(score, 100)
        priority = "High" if score >= 60 else "Medium" if score >= 30 else "Low"
        recommendations.append({
            "test_file": rel,
            "priority": priority,
            "score": score,
            "reasons": reasons,
        })

    recommendations.sort(key=lambda x: (-x["score"], x["test_file"]))
    return {
        "total_tests_found": len(recommendations),
        "recommendations": recommendations,
        "note": "Static recommendation based on test filenames and Python imports. Tests are not executed by this endpoint.",
    }
