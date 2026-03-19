from __future__ import annotations

from project.prioritization.models import ScoreWeights, ScoredItem, WorkItem


ALL_FACTORS = [
    "business_value",
    "urgency",
    "risk_reduction",
    "customer_impact",
    "implementation_effort",
    "compliance_importance",
]
NEUTRAL_SCORE = 5.0


def _clean_score(value: float | None) -> float:
    if value is None:
        return NEUTRAL_SCORE
    return max(0.0, min(10.0, float(value)))


def build_explanation(contributions: dict[str, float]) -> str:
    ordered = sorted(contributions.items(), key=lambda item: item[1], reverse=True)
    strongest = [item for item in ordered if item[1] > 0][:2]
    weakest = min(contributions.items(), key=lambda item: item[1])

    reasons = []
    if strongest:
        parts = ", ".join(
            f"{name.replace('_', ' ')} (+{value:.2f})" for name, value in strongest
        )
        reasons.append(f"Strongest lift came from {parts}")
    if weakest[1] < 0:
        reasons.append(f"offset by {weakest[0].replace('_', ' ')} ({weakest[1]:.2f})")
    return ". ".join(reasons) + "."


def score_item(work_item: WorkItem, weights: ScoreWeights) -> ScoredItem:
    factor_scores = {factor: _clean_score(getattr(work_item, factor)) for factor in ALL_FACTORS}
    contributions = {
        "business_value": factor_scores["business_value"] / 10 * weights.business_value,
        "urgency": factor_scores["urgency"] / 10 * weights.urgency,
        "risk_reduction": factor_scores["risk_reduction"] / 10 * weights.risk_reduction,
        "customer_impact": factor_scores["customer_impact"] / 10 * weights.customer_impact,
        "compliance_importance": factor_scores["compliance_importance"] / 10
        * weights.compliance_importance,
        "implementation_effort": -factor_scores["implementation_effort"] / 10
        * weights.implementation_effort,
    }
    total_score = round(sum(contributions.values()), 6)
    return ScoredItem(
        work_item=work_item,
        total_score=total_score,
        contributions=contributions,
        factor_scores=factor_scores,
        explanation=build_explanation(contributions),
    )
