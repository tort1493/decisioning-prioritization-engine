# Architecture

## Overview

The application is a local-first Streamlit app backed by a deterministic scoring engine. The design keeps the MVP simple and auditable while leaving room for a future ML ranking service.

## Components

- `app/app.py`
  - Streamlit presentation layer
  - Renders the backlog table, controls, charts, and detail panels
- `data/backlog_items.csv`
  - Synthetic backlog input for the MVP
- `src/project/prioritization/loader.py`
  - Loads CSV backlog items into typed Python objects
- `src/project/prioritization/engine.py`
  - Calculates normalized factor scores, weighted contributions, total score, and explanation text
- `src/project/prioritization/service.py`
  - Sorts scored items and compares baseline versus active scenarios
- `tests/test_prioritization_engine.py`
  - Verifies scoring, ordering, neutral handling for missing values, and tie behavior

## App flow

1. Streamlit loads the sample backlog CSV.
2. The user adjusts factor weights in the sidebar.
3. The scoring engine computes contributions for every factor.
4. The service layer ranks the backlog and compares it against the baseline ranking.
5. The UI renders:
   - ranked backlog table
   - score chart
   - selected-item contribution panel
   - per-item review expanders

## Scoring engine

The engine uses a weighted additive score:

`total_score = sum(positive_factor_score * weight) - implementation_effort * effort_weight`

Design choices:

- Factor inputs are normalized to a bounded `0-10` scale.
- Missing values default to a neutral midpoint to avoid accidental suppression.
- Effort is modeled as a negative contribution so high-cost work is penalized when appropriate.
- Sorting uses deterministic tie-breaks so rankings remain stable and reviewable.

## Explainability

Each scored item includes:

- the normalized input for every factor
- the contribution value for every factor
- a short explanation string describing strongest positive drivers and the largest offsetting factor
- baseline-versus-current rank movement for scenario comparison

## Extensibility

The rules engine is intentionally isolated. A future release could add:

- learned ranking features from historical outcomes
- calibration against actual delivery or risk results
- user roles and saved scenarios
- approval workflows and audit history
- a service layer API instead of direct local file loading
