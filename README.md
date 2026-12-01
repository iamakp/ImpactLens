# ImpactLens

Agentic RAG framework for explainable code change-impact analysis and test prioritization.

## Start the API

```bash
cd apps/api
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Tests

From `apps/api`: `python -m pytest -v`

The `apps/web` directory is reserved for the Next.js frontend, to be created in a later step.
