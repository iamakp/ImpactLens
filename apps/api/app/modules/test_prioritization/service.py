import ast
from importlib.util import resolve_name
from pathlib import Path, PurePosixPath


IGNORED = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
}

IGNORED_TEST_FILES = {
    "init.py",
    "__init__.py",
    "conftest.py",
}

SOURCE_ROOTS = {"src", "lib"}


def _normalise_path(value: str) -> PurePosixPath:
    return PurePosixPath(str(value).replace("\\", "/"))


def _module_name(path: str) -> str:
    parts = list(_normalise_path(path).with_suffix("").parts)

    if parts and parts[0] in SOURCE_ROOTS:
        parts.pop(0)

    if parts and parts[-1] == "__init__":
        parts.pop()

    return ".".join(parts)


def _read_tree(path: Path):
    try:
        return ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, SyntaxError):
        return None


def _read_imports(
    path: Path,
    relative_path: PurePosixPath,
) -> set[str]:

    tree = _read_tree(path)

    if tree is None:
        return set()

    imports = set()

    current_module = _module_name(relative_path.as_posix())
    package = current_module.rpartition(".")[0]

    for node in ast.walk(tree):

        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)

        elif isinstance(node, ast.ImportFrom):

            base_module = node.module or ""

            if node.level:
                try:
                    base_module = resolve_name(
                        "." * node.level + base_module,
                        package,
                    )
                except (ImportError, ValueError):
                    continue

            if base_module:
                imports.add(base_module)

            for alias in node.names:

                if alias.name != "*":
                    full_name = (
                        f"{base_module}.{alias.name}"
                        if base_module
                        else alias.name
                    )

                    imports.add(full_name)

    return imports


def _build_package_exports(root: Path) -> dict[str, str]:
    """
    Maps public package imports to their internal modules.

    Example:
    flask.Flask -> flask.app.Flask
    """

    exports = {}

    for init_file in root.rglob("__init__.py"):

        relative = PurePosixPath(
            init_file.relative_to(root).as_posix()
        )

        if any(part in IGNORED for part in relative.parts):
            continue

        package = _module_name(relative.as_posix())

        if not package:
            continue

        tree = _read_tree(init_file)

        if tree is None:
            continue

        for node in ast.walk(tree):

            if not isinstance(node, ast.ImportFrom):
                continue

            base_module = node.module or ""

            if node.level:
                try:
                    base_module = resolve_name(
                        "." * node.level + base_module,
                        package,
                    )
                except (ImportError, ValueError):
                    continue

            if not base_module:
                continue

            for alias in node.names:

                if alias.name == "*":
                    continue

                public_name = alias.asname or alias.name

                public_path = f"{package}.{public_name}"
                internal_path = f"{base_module}.{alias.name}"

                exports[public_path] = internal_path

    return exports


def _resolve_export(
    imported: str,
    exports: dict[str, str],
) -> str:

    visited = set()
    current = imported

    while current in exports and current not in visited:
        visited.add(current)
        current = exports[current]

    return current


def _is_test_file(path: Path) -> bool:

    name = path.name.lower()

    if name in IGNORED_TEST_FILES:
        return False

    # Only accept standard test filenames.
    # Do not classify application methods such as test_client as tests.
    return (
        name.startswith("test_")
        or name.endswith("_test.py")
    )


def _test_module_parts(
    relative_path: PurePosixPath,
) -> tuple[str, ...]:

    parts = list(relative_path.parts)

    if "tests" in parts:
        index = parts.index("tests")
        parts = parts[index + 1:]

    if not parts:
        return ()

    stem = PurePosixPath(parts[-1]).stem

    if stem.startswith("test_"):
        stem = stem[5:]

    elif stem.endswith("_test"):
        stem = stem[:-5]

    if stem in {"init", "__init__", "conftest"}:
        return ()

    parts[-1] = stem

    return tuple(part.lower() for part in parts if part)


def _path_matches_changed_module(
    test_path: PurePosixPath,
    changed_module: str,
) -> bool:

    test_parts = _test_module_parts(test_path)

    changed_parts = tuple(
        part.lower()
        for part in changed_module.split(".")
        if part
    )

    if not test_parts or not changed_parts:
        return False

    if len(test_parts) > len(changed_parts):
        return False

    return changed_parts[-len(test_parts):] == test_parts


def _import_matches_changed_module(
    imports: set[str],
    changed_module: str,
    exports: dict[str, str],
) -> bool:

    for imported in imports:

        resolved = _resolve_export(imported, exports)

        if resolved == changed_module:
            return True

        if resolved.startswith(changed_module + "."):
            return True

    return False


def prioritize_tests(
    repository_path: str,
    changed_files: list[str],
) -> dict:

    root = Path(repository_path).resolve()

    if not root.is_dir():
        raise FileNotFoundError(repository_path)

    safe_changed = []

    for item in changed_files:

        relative_input = _normalise_path(item)
        candidate = (
            root / Path(*relative_input.parts)
        ).resolve()

        try:
            candidate.relative_to(root)
        except ValueError:
            continue

        if candidate.is_file() and candidate.suffix == ".py":
            safe_changed.append(
                candidate.relative_to(root).as_posix()
            )

    if not safe_changed:
        return {
            "total_tests_found": 0,
            "recommendations": [],
            "note": "No valid changed Python files were provided.",
        }

    changed_modules = {
        _module_name(path)
        for path in safe_changed
    }

    changed_modules.discard("")

    package_exports = _build_package_exports(root)

    test_files = []

    for path in root.rglob("*.py"):

        relative = PurePosixPath(
            path.relative_to(root).as_posix()
        )

        if any(part in IGNORED for part in relative.parts):
            continue

        if _is_test_file(path):
            test_files.append((path, relative))

    recommendations = []

    for test, relative in sorted(
        test_files,
        key=lambda item: item[1].as_posix(),
    ):

        imports = _read_imports(test, relative)

        score = 0
        reasons = []

        for changed_module in sorted(changed_modules):

            if _import_matches_changed_module(
                imports,
                changed_module,
                package_exports,
            ):

                score += 85

                reasons.append(
                    f"Test imports the changed module '{changed_module}' "
                    "directly or through its public package."
                )

            elif _path_matches_changed_module(
                relative,
                changed_module,
            ):

                score += 65

                reasons.append(
                    f"Test path matches changed module '{changed_module}'."
                )

        score = min(score, 100)

        if score == 0:
            score = 10

            reasons.append(
                "No direct relationship detected; "
                "consider running in the full test suite."
            )

        if score >= 60:
            priority = "High"

        elif score >= 30:
            priority = "Medium"

        else:
            priority = "Low"

        recommendations.append({
            "test_file": relative.as_posix(),
            "priority": priority,
            "score": score,
            "reasons": reasons,
        })

    recommendations.sort(
        key=lambda item: (
            -item["score"],
            item["test_file"],
        )
    )

    return {
        "total_tests_found": len(recommendations),
        "recommendations": recommendations,
        "note": (
            "Static recommendation based on test filenames, "
            "Python imports, and package relationships. "
            "Tests are not executed by this endpoint."
        ),
    }