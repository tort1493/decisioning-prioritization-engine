from __future__ import annotations

import csv
from pathlib import Path

from project.prioritization.models import WorkItem


NUMERIC_FIELDS = [
    "business_value",
    "urgency",
    "risk_reduction",
    "customer_impact",
    "implementation_effort",
    "compliance_importance",
]


def _parse_float(value: str | None) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    return float(text)


def load_backlog_csv(path: str | Path) -> list[WorkItem]:
    backlog: list[WorkItem] = []
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            numeric_values = {field: _parse_float(row.get(field)) for field in NUMERIC_FIELDS}
            backlog.append(
                WorkItem(
                    item_id=row["item_id"],
                    title=row["title"],
                    domain=row["domain"],
                    team=row["team"],
                    owner=row["owner"],
                    summary=row["summary"],
                    business_value=numeric_values["business_value"],
                    urgency=numeric_values["urgency"],
                    risk_reduction=numeric_values["risk_reduction"],
                    customer_impact=numeric_values["customer_impact"],
                    implementation_effort=numeric_values["implementation_effort"],
                    compliance_importance=numeric_values["compliance_importance"],
                )
            )
    return backlog
