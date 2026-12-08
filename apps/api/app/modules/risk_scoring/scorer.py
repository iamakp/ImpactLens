```python
from app.modules.impact_analysis.analyzer import analyze_impact


def calculate_risk(
    repository_path: str,
    repository_id: str,
    changed_files: list[str],
):
    impact = analyze_impact(
        repository_path=repository_path,
        repository_id=repository_id,
        changed_files=changed_files,
    )

    changed_count = len(set(changed_files))
    affected_count = impact.total_affected_files

    # Calculate a weighted risk score.
    score = (
        min(changed_count * 2, 20)
        + min(affected_count * 8, 60)
    )

    # Increase risk for changes to important application files.
    important_keywords = (
        "main",
        "app",
        "config",
        "database",
        "auth",
        "security",
        "router",
    )

    important_files = [
        file for file in changed_files
        if any(
            keyword in file.lower().replace("\\", "/").split("/")[-1]
            for keyword in important_keywords
        )
    ]

    if important_files:
        score += 20

    score = min(100, score)

    if score >= 70:
        risk_level = "High"
    elif score >= 35:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    explanation = [
        f"{changed_count} unique file(s) changed.",
        f"{affected_count} file(s) may be affected.",
        f"{len(important_files)} important application file(s) changed.",
        f"Final risk score: {score}/100.",
    ]

    return {
        "repository_id": repository_id,
        "changed_files": changed_files,
        "affected_files": impact.affected_files,
        "total_affected_files": affected_count,
        "risk_score": score,
        "risk_level": risk_level,
        "important_files": important_files,
        "explanation": explanation,
    }
```