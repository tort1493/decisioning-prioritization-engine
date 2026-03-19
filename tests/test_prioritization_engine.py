from project.prioritization.engine import score_item
from project.prioritization.models import ScoreWeights, WorkItem
from project.prioritization.service import rank_backlog


def make_item(
    item_id: str,
    title: str,
    *,
    business_value: float | None,
    urgency: float | None,
    risk_reduction: float | None,
    customer_impact: float | None,
    implementation_effort: float | None,
    compliance_importance: float | None,
) -> WorkItem:
    return WorkItem(
        item_id=item_id,
        title=title,
        domain="Ops",
        team="Operations",
        owner="Owner",
        summary="Summary",
        business_value=business_value,
        urgency=urgency,
        risk_reduction=risk_reduction,
        customer_impact=customer_impact,
        implementation_effort=implementation_effort,
        compliance_importance=compliance_importance,
    )


def test_score_item_returns_weighted_total_and_contributions() -> None:
    item = make_item(
        "WI-1",
        "Messaging compliance fix",
        business_value=8,
        urgency=9,
        risk_reduction=7,
        customer_impact=6,
        implementation_effort=4,
        compliance_importance=10,
    )
    weights = ScoreWeights(
        business_value=1.0,
        urgency=1.0,
        risk_reduction=1.0,
        customer_impact=1.0,
        implementation_effort=1.0,
        compliance_importance=1.0,
    )

    scored = score_item(item, weights)

    assert scored.total_score == 3.6
    assert scored.contributions["business_value"] == 0.8
    assert scored.contributions["urgency"] == 0.9
    assert scored.contributions["implementation_effort"] == -0.4
    assert "compliance importance" in scored.explanation


def test_rank_backlog_orders_expected_items_first() -> None:
    backlog = [
        make_item(
            "WI-1",
            "Low urgency automation",
            business_value=8,
            urgency=3,
            risk_reduction=4,
            customer_impact=5,
            implementation_effort=4,
            compliance_importance=2,
        ),
        make_item(
            "WI-2",
            "Payment failure issue",
            business_value=10,
            urgency=10,
            risk_reduction=7,
            customer_impact=9,
            implementation_effort=6,
            compliance_importance=7,
        ),
        make_item(
            "WI-3",
            "KYC refresh queue aging",
            business_value=8,
            urgency=9,
            risk_reduction=8,
            customer_impact=7,
            implementation_effort=6,
            compliance_importance=9,
        ),
    ]

    ranked = rank_backlog(backlog, ScoreWeights())

    assert [item.work_item.item_id for item in ranked] == ["WI-2", "WI-3", "WI-1"]


def test_missing_values_default_to_neutral_scores() -> None:
    item = make_item(
        "WI-1",
        "Incomplete intake issue",
        business_value=None,
        urgency=8,
        risk_reduction=None,
        customer_impact=7,
        implementation_effort=None,
        compliance_importance=6,
    )

    scored = score_item(item, ScoreWeights())

    assert scored.factor_scores["business_value"] == 5.0
    assert scored.factor_scores["risk_reduction"] == 5.0
    assert scored.factor_scores["implementation_effort"] == 5.0


def test_equal_scores_use_stable_tiebreaking() -> None:
    backlog = [
        make_item(
            "WI-1",
            "Alpha",
            business_value=7,
            urgency=7,
            risk_reduction=7,
            customer_impact=7,
            implementation_effort=4,
            compliance_importance=7,
        ),
        make_item(
            "WI-2",
            "Beta",
            business_value=7,
            urgency=7,
            risk_reduction=7,
            customer_impact=7,
            implementation_effort=4,
            compliance_importance=7,
        ),
    ]

    ranked = rank_backlog(backlog, ScoreWeights())

    assert [item.work_item.title for item in ranked] == ["Alpha", "Beta"]
