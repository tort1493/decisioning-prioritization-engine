# Decisioning Prioritization Engine

Decisioning Prioritization Engine is a local-first Streamlit application for business, operations, and fintech teams that need a transparent way to decide what work should be done first. The current version uses a deterministic weighted scoring engine rather than an opaque model, so reviewers can see exactly how business value, urgency, risk reduction, customer impact, implementation effort, and compliance importance shape the queue.

This project is positioned as an internal AI decision-support tool: credible for operations leaders and product managers, easy to run locally, and structured so a future ML ranking system could augment or replace the rules engine without changing the review workflow.

## Live Demo

- Public demo: `https://decisioning-prioritization-engine-3gtdqy536k93znykdgurnd.streamlit.app/`
- Local run: `python -m streamlit run app/app.py`

## What the app does

- Loads a realistic synthetic fintech and operations backlog from `data/backlog_items.csv`
- Ranks work items with a configurable weighted scoring engine
- Lets the user adjust weights from the Streamlit sidebar
- Shows per-factor contribution values for every item
- Generates simple explanation text for why each item ranked where it did
- Compares the active weighting scenario with the baseline default ranking

## Target users

- Operations leaders managing competing delivery priorities
- Product managers balancing value, urgency, and implementation cost
- Process improvement teams triaging service, compliance, and risk work
- Fintech operators who need explainable prioritization instead of black-box automation

## Why it matters

Backlog prioritization often collapses into spreadsheet intuition, inconsistent scoring, or weak high-medium-low labels. This project demonstrates a stronger decision-support pattern for AI-adjacent operations tooling: transparent ranking, explicit tradeoffs, and reviewable outputs.

## Current evaluation snapshot

With the default weights, the current top-ranked backlog items are:

1. `Payment failure issue` with score `5.10`
2. `Messaging compliance fix` with score `5.09`
3. `KYC refresh queue aging` with score `4.89`
4. `Identity verification enhancement` with score `4.71`

Observed scenario behavior:

- Increasing compliance weight from `1.5` to `2.5` moves `Messaging compliance fix` from rank `2` to rank `1`
- Increasing effort penalty from `0.8` to `1.8` also moves `Messaging compliance fix` ahead of `Payment failure issue`
- High-effort efficiency work such as `Call center workflow automation` remains lower in the queue unless weight assumptions change materially

See `docs/03_evaluation_report.md` for the full ranking table and scenario comparisons.

## Quickstart

```bash
pip install -r requirements.txt
python -m pytest
python -m streamlit run app/app.py
```

If `make` is available:

```bash
make setup
make test
make serve
```

## Project layout

- `app/app.py`: Streamlit decision-support interface
- `src/project/prioritization/`: scoring engine, data loader, and ranking service
- `data/backlog_items.csv`: synthetic backlog used by the UI and tests
- `tests/test_prioritization_engine.py`: score, ordering, missing-value, and tie-behavior tests
- `docs/`: portfolio-grade product, architecture, evaluation, risk, launch, and runbook artifacts

## Portfolio artifacts

- `docs/00_product_brief.md`
- `docs/01_prd_lite.md`
- `docs/02_architecture.md`
- `docs/03_evaluation_report.md`
- `docs/04_model_card.md`
- `docs/05_risk_register.md`
- `docs/06_launch_plan.md`
- `docs/07_runbook.md`

## Technical notes

- Python and Streamlit only for the MVP
- No external APIs required
- Deterministic weighted scoring instead of a trained model
- High effort is modeled as a negative contribution
- Missing factor values fall back to a neutral midpoint
- Tie-breaking is deterministic to keep ordering stable and reviewable
