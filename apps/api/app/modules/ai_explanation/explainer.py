import os

from app.modules.risk_scoring.scorer import calculate_risk


def generate_explanation(
    repository_path: str,
    repository_id: str,
    changed_files: list[str],
):
    risk = calculate_risk(
        repository_path=repository_path,
        repository_id=repository_id,
        changed_files=changed_files,
    )

    affected_files = risk["affected_files"]
    risk_score = risk["risk_score"]
    risk_level = risk["risk_level"]

    # Existing fallback explanation (works without an API key)
    summary = (
        f"The change affects {len(changed_files)} file(s) "
        f"and may impact {len(affected_files)} additional file(s). "
        f"The calculated risk level is {risk_level} "
        f"with a score of {risk_score}/100."
    )

    reasoning = [
        f"{len(changed_files)} file(s) were identified as changed.",
        f"{len(affected_files)} dependent file(s) may be affected.",
        f"The risk score is {risk_score}/100.",
        f"The change is classified as {risk_level} risk.",
    ]

    recommendations = [
        "Review the changed files carefully.",
        "Review the affected files for possible compatibility issues.",
        "Run relevant tests before merging the changes.",
        "Pay extra attention to files that depend on the changed code.",
    ]

    suggested_tests = [
        "Run unit tests related to the changed module.",
        "Run tests for the affected modules.",
        "Run the complete test suite if possible.",
    ]

    # Try Groq AI if an API key is configured
    api_key = os.getenv("GROQ_API_KEY")

    if api_key:
        try:
            from groq import Groq

            client = Groq(api_key=api_key)

            prompt = f"""
You are ImpactLens, an intelligent code-impact analysis assistant.

Analyze the following software change:

Repository ID: {repository_id}
Changed files: {changed_files}
Affected files: {affected_files}
Risk score: {risk_score}/100
Risk level: {risk_level}

Provide:
1. A concise summary of the impact.
2. Reasoning explaining why these files may be affected.
3. Practical recommendations.
4. Suggested tests.

Return your answer in this exact format:

SUMMARY:
Your summary here

REASONING:
- Reason 1
- Reason 2

RECOMMENDATIONS:
- Recommendation 1
- Recommendation 2

TESTS:
- Test 1
- Test 2
"""

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                temperature=0.3,
            )

            ai_text = response.choices[0].message.content

            if ai_text:
                sections = ai_text.split("\n")

                current_section = None
                ai_summary = []
                ai_reasoning = []
                ai_recommendations = []
                ai_tests = []

                for line in sections:
                    line = line.strip()

                    if line.startswith("SUMMARY:"):
                        current_section = "summary"
                        line = line.replace("SUMMARY:", "").strip()

                    elif line.startswith("REASONING:"):
                        current_section = "reasoning"
                        line = line.replace("REASONING:", "").strip()

                    elif line.startswith("RECOMMENDATIONS:"):
                        current_section = "recommendations"
                        line = line.replace("RECOMMENDATIONS:", "").strip()

                    elif line.startswith("TESTS:"):
                        current_section = "tests"
                        line = line.replace("TESTS:", "").strip()

                    if not line:
                        continue

                    if current_section == "summary":
                        ai_summary.append(line)

                    elif current_section == "reasoning":
                        ai_reasoning.append(line)

                    elif current_section == "recommendations":
                        ai_recommendations.append(line)

                    elif current_section == "tests":
                        ai_tests.append(line)

                # Replace fallback content with AI-generated content
                if ai_summary:
                    summary = " ".join(ai_summary)

                if ai_reasoning:
                    reasoning = ai_reasoning

                if ai_recommendations:
                    recommendations = ai_recommendations

                if ai_tests:
                    suggested_tests = ai_tests

        except Exception as error:
            print(
                "Groq AI unavailable. Using fallback explanation. "
                f"Error: {error}"
            )

    return {
        "repository_id": repository_id,
        "changed_files": changed_files,
        "affected_files": affected_files,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "summary": summary,
        "reasoning": reasoning,
        "recommendations": recommendations,
        "suggested_tests": suggested_tests,
    }