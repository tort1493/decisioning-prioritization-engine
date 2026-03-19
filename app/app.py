from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from project.prioritization.loader import load_backlog_csv
from project.prioritization.models import ScoreWeights
from project.prioritization.service import compare_rankings, rank_backlog


DATA_PATH = ROOT / "data" / "backlog_items.csv"
FACTOR_LABELS = {
    "business_value": "Business value",
    "urgency": "Urgency",
    "risk_reduction": "Risk reduction",
    "customer_impact": "Customer impact",
    "implementation_effort": "Implementation effort",
    "compliance_importance": "Compliance importance",
}


def format_factor_name(name: str) -> str:
    return FACTOR_LABELS.get(name, name.replace("_", " ").title())


def load_rankings(weights: ScoreWeights):
    backlog = load_backlog_csv(DATA_PATH)
    baseline = rank_backlog(backlog, ScoreWeights())
    current = rank_backlog(backlog, weights)
    comparisons = compare_rankings(baseline, current)
    return current, comparisons


def render_header() -> None:
    st.title("Decisioning Prioritization Engine")
    st.caption(
        "Transparent decision-support workspace for operations, product, and fintech teams "
        "to review why work items should move up or down the queue."
    )


def render_problem_frame() -> None:
    st.markdown(
        """
        <div style="padding: 1rem 1.2rem; border: 1px solid #d6d3d1; border-radius: 18px;
        background: linear-gradient(135deg, rgba(255,251,235,0.98), rgba(255,255,255,0.98));
        margin-bottom: 1rem;">
            <div style="font-size: 0.85rem; color: #57534e;">Internal Decision Support</div>
            <div style="font-size: 1.8rem; font-weight: 700; color: #111827;">
                Rank backlog work with explicit business tradeoffs
            </div>
            <div style="font-size: 0.95rem; color: #44403c;">
                This MVP uses a deterministic scoring engine instead of an opaque model. Teams can
                tune weights, inspect factor contributions, and compare how the queue changes under
                different operating priorities.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> ScoreWeights:
    st.sidebar.header("Scoring Controls")
    st.sidebar.write("Adjust how strongly each factor influences the ranking.")
    return ScoreWeights(
        business_value=st.sidebar.slider("Business value weight", 0.0, 5.0, 1.4, 0.1),
        urgency=st.sidebar.slider("Urgency weight", 0.0, 5.0, 1.3, 0.1),
        risk_reduction=st.sidebar.slider("Risk reduction weight", 0.0, 5.0, 1.2, 0.1),
        customer_impact=st.sidebar.slider("Customer impact weight", 0.0, 5.0, 1.1, 0.1),
        implementation_effort=st.sidebar.slider(
            "Effort penalty weight", 0.0, 5.0, 0.8, 0.1
        ),
        compliance_importance=st.sidebar.slider(
            "Compliance weight", 0.0, 5.0, 1.5, 0.1
        ),
    )


def build_ranked_rows(comparisons: list[dict]) -> list[dict]:
    rows = []
    for item in comparisons:
        rows.append(
            {
                "Rank": item["new_rank"],
                "Work item": item["title"],
                "Team": item["team"],
                "Domain": item["domain"],
                "Priority score": round(item["score"], 2),
                "Rank shift": item["rank_change_label"],
                "Why this ranked here": item["explanation"],
            }
        )
    return rows


def render_metrics(comparisons: list[dict]) -> None:
    top_item = comparisons[0]
    avg_score = sum(item["score"] for item in comparisons) / len(comparisons)
    escalated = sum(1 for item in comparisons if item["rank_change"] > 0)
    high_reg = sum(1 for item in comparisons if item["compliance_importance"] >= 8)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Backlog items", len(comparisons))
    col2.metric("Top priority", top_item["title"])
    col3.metric("Average score", f"{avg_score:.2f}")
    col4.metric("High-regulation items", high_reg, f"{escalated} moved up")


def render_rank_chart(comparisons: list[dict]) -> None:
    st.subheader("Top Ranked Work")
    top_items = comparisons[:8]
    max_score = max(item["score"] for item in top_items)
    for item in top_items:
        width = max(10, int((item["score"] / max_score) * 100))
        st.markdown(
            f"""
            <div style="margin-bottom:0.7rem;">
                <div style="display:flex; justify-content:space-between; font-size:0.9rem;">
                    <span>{item["title"]}</span><span>{item["score"]:.2f}</span>
                </div>
                <div style="background:#e7e5e4; border-radius:999px; height:12px;">
                    <div style="width:{width}%; background:#0f766e; height:12px; border-radius:999px;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_table(comparisons: list[dict]) -> None:
    st.subheader("Ranked Backlog")
    st.dataframe(
        build_ranked_rows(comparisons),
        use_container_width=True,
        hide_index=True,
    )


def render_selected_item_panel(comparisons: list[dict]) -> None:
    st.subheader("Decision Detail")
    titles = [f"#{item['new_rank']} {item['title']}" for item in comparisons]
    selected_label = st.selectbox("Review item", titles, index=0)
    selected_index = titles.index(selected_label)
    item = comparisons[selected_index]

    st.markdown(f"**{item['title']}**")
    st.caption(f"{item['team']} | {item['domain']} | Owner: {item['owner']}")
    st.write(item["summary"])
    st.info(item["explanation"])

    factor_rows = [
        {
            "Factor": format_factor_name(name),
            "Input score": item["factor_scores"][name],
            "Contribution": round(item["contributions"][name], 2),
        }
        for name in item["contributions"]
    ]
    st.dataframe(factor_rows, hide_index=True, use_container_width=True)

    max_abs = max(abs(row["Contribution"]) for row in factor_rows) or 1
    for row in factor_rows:
        width = max(8, int((abs(row["Contribution"]) / max_abs) * 100))
        color = "#0f766e" if row["Contribution"] >= 0 else "#b91c1c"
        st.markdown(
            f"""
            <div style="margin-bottom:0.7rem;">
                <div style="display:flex; justify-content:space-between; font-size:0.9rem;">
                    <span>{row["Factor"]}</span><span>{row["Contribution"]:.2f}</span>
                </div>
                <div style="background:#e7e5e4; border-radius:999px; height:12px;">
                    <div style="width:{width}%; background:{color}; height:12px; border-radius:999px;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    delta = item["score_delta"]
    rank_line = f"Baseline rank #{item['old_rank']} -> current rank #{item['new_rank']}"
    delta_line = f"Scenario delta: {delta:+.2f} points"
    st.caption(f"{rank_line} | {delta_line}")


def render_review_panels(comparisons: list[dict]) -> None:
    st.subheader("Item Review Panels")
    for item in comparisons:
        with st.expander(f"#{item['new_rank']} {item['title']} | {item['score']:.2f}", expanded=False):
            st.write(item["summary"])
            st.write(item["explanation"])
            st.write(
                f"Owner: {item['owner']} | Team: {item['team']} | Domain: {item['domain']} | "
                f"Baseline rank: #{item['old_rank']}"
            )
            detail_rows = [
                {
                    "Factor": format_factor_name(name),
                    "Input": item["factor_scores"][name],
                    "Contribution": round(item["contributions"][name], 2),
                }
                for name in item["contributions"]
            ]
            st.dataframe(detail_rows, hide_index=True, use_container_width=True)


def main() -> None:
    st.set_page_config(
        page_title="Decisioning Prioritization Engine",
        layout="wide",
    )
    weights = render_sidebar()
    _, comparisons = load_rankings(weights)

    render_header()
    render_problem_frame()
    render_metrics(comparisons)

    left, right = st.columns([1.3, 1])
    with left:
        render_table(comparisons)
        render_review_panels(comparisons)
    with right:
        render_rank_chart(comparisons)
        render_selected_item_panel(comparisons)


if __name__ == "__main__":
    main()
