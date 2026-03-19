from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class WorkItem:
    item_id: str
    title: str
    domain: str
    team: str
    owner: str
    summary: str
    business_value: float | None
    urgency: float | None
    risk_reduction: float | None
    customer_impact: float | None
    implementation_effort: float | None
    compliance_importance: float | None


@dataclass(slots=True)
class ScoreWeights:
    business_value: float = 1.4
    urgency: float = 1.3
    risk_reduction: float = 1.2
    customer_impact: float = 1.1
    implementation_effort: float = 0.8
    compliance_importance: float = 1.5


@dataclass(slots=True)
class ScoredItem:
    work_item: WorkItem
    total_score: float
    contributions: dict[str, float] = field(default_factory=dict)
    factor_scores: dict[str, float] = field(default_factory=dict)
    explanation: str = ""
