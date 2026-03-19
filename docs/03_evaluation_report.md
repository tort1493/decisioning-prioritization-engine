# Evaluation Report

## Objective

Evaluate whether the prioritization engine produces sensible rankings and understandable explanations for a business and fintech operations backlog.

## Offline evaluation plan

- Score correctness
  - Verify weighted totals and factor contributions against fixed examples.
- Ordering behavior
  - Confirm obviously urgent and high-impact items outrank low-urgency efficiency work under default weights.
- Stability
  - Confirm tie-break behavior remains deterministic.
- Missing-data handling
  - Confirm blank fields fall back to a neutral score instead of failing or collapsing the item.
- Scenario sensitivity
  - Confirm rank changes are visible when compliance or urgency weights increase materially.

## Explainability checks

- Every item must expose factor-by-factor contributions.
- Explanation text must reference at least one positive driver.
- Explanation text must mention the largest negative offset when one exists.
- Reviewers should be able to reconcile charted contributions with the displayed total score.

## Current MVP result

- The repository includes automated tests for score math, ordering, missing values, and equal-score tie handling.
- The UI exposes both per-factor contribution tables and a contribution chart.
- Scenario comparison is implemented through baseline versus active weight ranking deltas.

## Known limitations

- Ranking quality is heuristic, not learned from historical outcomes.
- The sample backlog is synthetic and may not represent full enterprise variability.
- No human-label benchmark set is included yet.

## Next evaluation upgrades

- Add a labeled benchmark backlog with expected priority tiers from domain reviewers.
- Measure agreement between engine ranking and reviewer ranking.
- Track explanation usefulness through structured review feedback.
