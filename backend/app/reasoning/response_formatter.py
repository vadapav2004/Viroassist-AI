from app.schemas.clinical_report import ClinicalReport


def format_response(
    summary: str,
    evidence: list[str],
    possible_interpretation: str,
    recommended_next_steps: list[str],
    limitations: list[str],
) -> ClinicalReport:

    return ClinicalReport(
        summary=summary,
        evidence=evidence,
        possible_interpretation=possible_interpretation,
        recommended_next_steps=recommended_next_steps,
        limitations=limitations,
    )
