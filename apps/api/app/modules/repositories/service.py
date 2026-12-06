import subprocess
import uuid
import shutil
from pathlib import Path
from urllib.parse import urlparse


BASE_DIR = Path(__file__).resolve().parents[3]
REPOSITORY_DIR = BASE_DIR / "data" / "repositories"

REPOSITORY_DIR.mkdir(parents=True, exist_ok=True)


def scan_repository(url: str) -> dict:

    parsed = urlparse(url)

    if (
        parsed.scheme != "https"
        or parsed.hostname != "github.com"
        or parsed.username
        or parsed.password
        or parsed.port is not None
    ):
        raise ValueError("Only HTTPS GitHub URLs are supported")

    parts = parsed.path.strip("/").split("/")

    if len(parts) != 2 or not all(parts):
        raise ValueError("Invalid GitHub repository URL")

    owner, repo = parts
    repo_name = repo.removesuffix(".git")

    if not all(
        char.isalnum() or char in "-_."
        for value in (owner, repo_name)
        for char in value
    ):
        raise ValueError("Invalid repository name")

    clone_url = f"https://github.com/{owner}/{repo_name}.git"

    repository_id = str(uuid.uuid4())
    destination = REPOSITORY_DIR / repository_id

    try:
        subprocess.run(
            [
                "git",
                "clone",
                "--depth",
                "1",
                "--no-recurse-submodules",
                clone_url,
                str(destination),
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=600,
        )

        commit_result = subprocess.run(
            [
                "git",
                "-C",
                str(destination),
                "rev-parse",
                "HEAD",
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=30,
        )

        commit_sha = commit_result.stdout.strip()

        ignored = {
            ".git",
            ".venv",
            "venv",
            "__pycache__",
            "node_modules",
            ".tox",
        }

        python_files = sorted(
            path.relative_to(destination).as_posix()
            for path in destination.rglob("*.py")
            if not any(
                part in ignored
                for part in path.relative_to(destination).parts
            )
            and not path.is_symlink()
        )

        return {
            "repository_id": repository_id,
            "repository_name": repo_name,
            "commit_sha": commit_sha,
            "python_files": python_files,
            "total_files": len(python_files),
        }

    except Exception:
        if destination.exists():
            shutil.rmtree(destination, ignore_errors=True)

        raise       