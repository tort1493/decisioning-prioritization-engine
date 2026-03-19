# Decisioning Prioritization Engine

Decisioning Prioritization Engine is a local-first Streamlit application for business, operations, and fintech teams that need a transparent way to decide what work should be done first. Instead of using an opaque model, the MVP applies a deterministic weighted scoring engine so reviewers can see exactly how business value, urgency, risk reduction, customer impact, implementation effort, and compliance importance drive the ranking.

The portfolio story is an internal AI decision-support tool: credible enough for product and operations leaders to review, simple enough to run locally, and structured so a future learned ranking model can replace or augment the rules engine.

## Demo

- Primary live demo: local Streamlit app launched with `python -m streamlit run app/app.py`
- Containerized demo: build and run the included `Dockerfile`

## What the app does

- Loads a realistic synthetic backlog from `data/backlog_items.csv`
- Ranks work items with a configurable weighted scoring engine
- Lets the user tune weights from the Streamlit sidebar
- Shows per-factor score contributions for each item
- Explains why each item ranked where it did
- Compares the current weighting scenario to the baseline default ranking

## Who it is for

- Operations leaders managing execution tradeoffs
- Product managers balancing value, urgency, and delivery cost
- Process improvement teams triaging reliability, compliance, and service issues
- Fintech operators who need explainable prioritization rather than black-box automation

## Why it matters

Backlog prioritization often breaks down when teams rely on spreadsheet intuition, inconsistent scoring, or overly simplified labels. This project demonstrates a stronger pattern for AI-assisted operations tooling: decision support that is explainable, reviewable, and auditable.

## Quickstart

```bash
pip install -r requirements.txt
python -m pytest
python -m streamlit run app/app.py
```

If `make` is available in your environment, the repository also includes:

```bash
make setup
make serve
make test
```

## Project layout

- `app/app.py`: Streamlit decision-support interface
- `src/project/prioritization/`: scoring engine, data loader, ranking service
- `data/backlog_items.csv`: synthetic fintech and operations backlog
- `tests/test_prioritization_engine.py`: deterministic score and ranking tests
- `docs/`: portfolio-grade product, architecture, evaluation, risk, and runbook artifacts

## Final cleanup notes

- The repo has been pruned to the prioritization app and its supporting artifacts.
- Legacy monitoring, RAG, and API starter-template files have been removed.

## Included artifacts

- `docs/00_product_brief.md`
- `docs/01_prd_lite.md`
- `docs/02_architecture.md`
- `docs/03_evaluation_report.md`
- `docs/04_model_card.md`
- `docs/05_risk_register.md`
- `docs/06_launch_plan.md`
- `docs/07_runbook.md`
