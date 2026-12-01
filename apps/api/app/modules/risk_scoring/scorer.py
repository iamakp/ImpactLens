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

    affected_count = impact.total_affected_files

    # Basic score based on affected files
    score = min(100, affected_count * 5)

    if score >= 70:
        risk_level = "High"
    elif score >= 35:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    explanation = [
        f"{len(changed_files)} file(s) changed.",
        f"{affected_count} file(s) may be affected.",
        f"Risk score calculated as {score}/100 based on affected file count.",
    ]

    return {
        "repository_id": repository_id,
        "changed_files": changed_files,
        "affected_files": impact.affected_files,
        "total_affected_files": affected_count,
        "risk_score": score,
        "risk_level": risk_level,
        "explanation": explanation,
    }