# Architecture

## Overview

The application is a local-first Streamlit app backed by a deterministic scoring engine. The design keeps the first version simple and auditable while leaving room for a future ML ranking service.

## Runtime surfaces

- Live demo: `https://decisioning-prioritization-engine-3gtdqy536k93znykdgurnd.streamlit.app/`
- Local app entrypoint: `app/app.py`
- Core package: `src/project/prioritization/`

## Components

- `app/app.py`
  - Streamlit presentation layer
  - Renders the backlog table, controls, rank chart, selected-item detail view, and review panels
- `data/backlog_items.csv`
  - Synthetic backlog input for the current demo
- `src/project/prioritization/loader.py`
  - Loads CSV backlog items into typed Python objects
- `src/project/prioritization/engine.py`
  - Normalizes factor values, calculates weighted contributions, computes total score, and generates explanation text
- `src/project/prioritization/service.py`
  - Sorts scored items and compares baseline versus active scenarios
- `tests/test_prioritization_engine.py`
  - Verifies scoring, ordering, neutral handling for missing values, and deterministic tie behavior

## App flow

1. Streamlit loads the sample backlog CSV.
2. The user adjusts factor weights in the sidebar.
3. The scoring engine computes contributions for every factor.
4. The service layer ranks the backlog and compares it against the baseline ranking.
5. The UI renders:
   - ranked backlog table
   - top-ranked score chart
   - selected-item contribution panel
   - item-by-item review expanders

## Scoring engine

The engine uses a weighted additive score:

`total_score = sum(positive_factor_score * weight) - implementation_effort * effort_weight`

Current defaults:

- business value: `1.4`
- urgency: `1.3`
- risk reduction: `1.2`
- customer impact: `1.1`
- implementation effort penalty: `0.8`
- compliance importance: `1.5`

Design choices:

- Factor inputs are normalized to a bounded `0-10` scale.
- Missing values default to a neutral midpoint to avoid accidental suppression.
- Effort is modeled as a negative contribution so high-cost work is penalized when appropriate.
- Sorting uses deterministic tie-breaks so rankings remain stable and reviewable.

## Observed baseline behavior

With the current sample backlog and default weights:

- `Payment failure issue` ranks first at `5.10`
- `Messaging compliance fix` ranks second at `5.09`
- `KYC refresh queue aging` ranks third at `4.89`

This is consistent with the intended design: urgent payment reliability work and high-compliance items should dominate the top of the queue under normal operating assumptions.

## Explainability design

Each scored item includes:

- normalized input values for every factor
- contribution values for every factor
- deterministic explanation text describing strongest positive drivers and the largest offsetting factor
- baseline-versus-current rank movement for scenario comparison

## Extensibility

The rules engine is intentionally isolated. A future release could add:

- learned ranking features from historical outcomes
- calibration against actual delivery or risk results
- reviewer notes and approval workflows
- saved scenarios or role-specific presets
- a service layer API instead of direct local file loading
