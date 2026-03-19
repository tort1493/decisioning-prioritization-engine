# Model Card

## System name

Decisioning Prioritization Engine

## System type

Deterministic rules-based ranking system with configurable weights. This MVP is not a trained machine learning model.

## Intended use

- Prioritize operational, product, compliance, and service backlog items
- Support decision review meetings with transparent tradeoffs
- Demonstrate explainable AI-style decision support in a portfolio setting

## Out of scope

- Autonomous prioritization without human review
- Final regulatory or risk decisions
- Production workflow execution or ticket routing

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

## Limitations

- Output quality depends on the quality and honesty of input scores.
- Weighting choices can encode bias from the operating team.
- The system cannot infer hidden dependencies, staffing limits, or strategic context unless those are represented in inputs.

## Monitoring expectations

- Review weight settings before decision meetings.
- Refresh the backlog dataset when business conditions change.
- Watch for repeated cases where the ranking conflicts with domain-expert judgment.
- Audit whether certain teams learn to overstate factor values to game the ranking.
