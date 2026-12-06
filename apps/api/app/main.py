from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

from app.modules.repositories.router import router as repositories_router
from app.modules.impact_analysis.routes import router as impact_analysis_router
from app.modules.risk_scoring.routes import router as risk_scoring_router
from app.modules.ai_explanation.routes import router as ai_explanation_router
from app.modules.dependency_graph.routes import router as dependency_graph_router
from app.modules.test_prioritization.routes import router as test_prioritization_router

app = FastAPI(
    title="ImpactLens API",
    version="0.1.0",
)

app.include_router(repositories_router)
app.include_router(dependency_graph_router)
app.include_router(impact_analysis_router)
app.include_router(risk_scoring_router)
app.include_router(ai_explanation_router)
app.include_router(test_prioritization_router)

@app.get("/")
def root():
    return {
        "name": "ImpactLens",
        "version": "0.1.0",
        "modules": [
            "repository_scanning",
            "impact_analysis",
            "risk_scoring",
            "ai_explanation",
        ],
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "impactlens-api",
    }