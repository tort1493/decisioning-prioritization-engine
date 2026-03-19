# Model Card

## System name

Decisioning Prioritization Engine

## System type

Deterministic rules-based ranking system with configurable weights. This is not a trained machine learning model.

## Deployment context

- Live demo: `https://decisioning-prioritization-engine-3gtdqy536k93znykdgurnd.streamlit.app/`
- Runtime: Streamlit
- Inputs: local CSV backlog plus user-controlled factor weights

## Intended use

- Prioritize operational, product, compliance, and service backlog items
- Support decision review meetings with transparent tradeoffs
- Demonstrate explainable decision support in a portfolio setting

## Out of scope

- Autonomous prioritization without human review
- Final regulatory or risk decisions
- Production workflow execution or ticket routing
- Capacity planning, dependency management, or staffing optimization

## Inputs

- Structured backlog items scored on six factors:
  - business value
  - urgency
  - risk reduction
  - customer impact
  - implementation effort
  - compliance importance

## Outputs

- Ranked list of backlog items
- Total weighted priority score
- Per-factor contribution breakdown
- Deterministic explanation text
- Scenario comparison against baseline weights

## Current observed behavior

Under default weights, the current top-ranked items are:

1. `Payment failure issue`
2. `Messaging compliance fix`
3. `KYC refresh queue aging`

Under a compliance-heavy scenario, `Messaging compliance fix` moves from rank `2` to rank `1`.

## Limitations

- Output quality depends on the quality and honesty of input scores.
- Weighting choices can encode organizational bias.
- The system cannot infer hidden dependencies, staffing limits, or strategic context unless those are represented in inputs.
- The current explanation text is concise and intentionally shallow.

## Monitoring expectations

- Review weight settings before decision meetings.
- Refresh the backlog dataset when business conditions change.
- Watch for repeated cases where the ranking conflicts with domain-expert judgment.
- Audit whether certain teams learn to overstate factor values to game the ranking.
- Track whether explanation text continues to match the visible contribution values after changes.
