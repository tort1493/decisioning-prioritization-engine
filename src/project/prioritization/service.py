from __future__ import annotations

from project.prioritization.engine import score_item
from project.prioritization.models import ScoreWeights, ScoredItem, WorkItem


def rank_backlog(backlog: list[WorkItem], weights: ScoreWeights) -> list[ScoredItem]:
    scored = [score_item(item, weights) for item in backlog]
    return sorted(
        scored,
        key=lambda item: (
            -item.total_score,
            -item.factor_scores["compliance_importance"],
            -item.factor_scores["urgency"],
            item.work_item.title,
        ),
    )


def compare_rankings(
    baseline: list[ScoredItem], current: list[ScoredItem]
) -> list[dict[str, object]]:
    baseline_index = {
        item.work_item.item_id: {"rank": rank, "score": item.total_score}
        for rank, item in enumerate(baseline, start=1)
    }

    comparisons: list[dict[str, object]] = []
    for rank, item in enumerate(current, start=1):
        old_rank = baseline_index[item.work_item.item_id]["rank"]
        old_score = baseline_index[item.work_item.item_id]["score"]
        rank_change = old_rank - rank
        comparisons.append(
            {
                "item_id": item.work_item.item_id,
                "title": item.work_item.title,
                "domain": item.work_item.domain,
                "team": item.work_item.team,
                "owner": item.work_item.owner,
                "summary": item.work_item.summary,
                "score": item.total_score,
                "old_rank": old_rank,
                "new_rank": rank,
                "rank_change": rank_change,
                "rank_change_label": _format_rank_change(rank_change),
                "score_delta": round(item.total_score - old_score, 2),
                "factor_scores": item.factor_scores,
                "contributions": item.contributions,
                "explanation": item.explanation,
                "business_value": item.factor_scores["business_value"],
                "urgency": item.factor_scores["urgency"],
                "risk_reduction": item.factor_scores["risk_reduction"],
                "customer_impact": item.factor_scores["customer_impact"],
                "implementation_effort": item.factor_scores["implementation_effort"],
                "compliance_importance": item.factor_scores["compliance_importance"],
            }
        )
    return comparisons


def _format_rank_change(rank_change: int) -> str:
    if rank_change > 0:
        return f"Up {rank_change}"
    if rank_change < 0:
        return f"Down {abs(rank_change)}"
    return "No change"
