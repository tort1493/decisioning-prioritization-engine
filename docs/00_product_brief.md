# Product Brief

## Product

Decisioning Prioritization Engine is an internal decision-support tool for operations and fintech teams. It helps reviewers rank backlog work with explicit tradeoffs instead of spreadsheet sorting, opinion-based prioritization, or opaque scoring.

## Current product state

- Delivery format: Streamlit application
- Live demo: `https://decisioning-prioritization-engine-3gtdqy536k93znykdgurnd.streamlit.app/`
- Input data: synthetic backlog in `data/backlog_items.csv`
- Ranking method: deterministic weighted scoring engine
- Explainability: per-factor contributions, explanation text, and baseline-versus-scenario rank movement

## Problem

Operations and product teams often need to choose between urgent defects, compliance fixes, customer-impact work, and efficiency projects. In practice, these decisions are often made with inconsistent scoring, weak auditability, and limited explanation for why one item outranked another.

The result is poor prioritization hygiene:

- stakeholders cannot reconcile why a work item moved up or down
- compliance-sensitive work is easy to underweight
- teams can game urgency or business-value labels
- high-effort work is not penalized consistently

## Target users

- Operations leaders
- Product managers
- Process improvement managers
- Fintech compliance and service operations teams

## Value proposition

- Makes prioritization criteria explicit
- Creates a reviewable score for each item
- Surfaces factor-level contributions and explanation text
- Supports scenario analysis by changing weights
- Establishes a clean baseline for future ML-based ranking

## Current MVP outcome

Under the default weights, the current top backlog items are:

1. `Payment failure issue`
2. `Messaging compliance fix`
3. `KYC refresh queue aging`
4. `Identity verification enhancement`

This is the intended behavior for the first version: severe payments and compliance work rise to the top, while lower-urgency efficiency work remains lower unless operating priorities change.

## MVP scope

- Deterministic weighted scoring engine
- Local synthetic backlog dataset
- Streamlit UI with controls, ranking table, contribution views, and detail panels
- Automated tests for score correctness and ranking behavior
- Documentation covering product, architecture, evaluation, risk, launch, and operations
