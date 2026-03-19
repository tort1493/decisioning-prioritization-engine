# Evaluation Report

## Objective

Evaluate whether the deterministic prioritization engine produces credible ranking behavior and usable explanations for the synthetic fintech and operations backlog in `data/backlog_items.csv`.

## Evaluation setup

- Dataset size: 10 backlog items
- Factors scored per item:
  - business value
  - urgency
  - risk reduction
  - customer impact
  - implementation effort
  - compliance importance
- Default weights:
  - business value: `1.4`
  - urgency: `1.3`
  - risk reduction: `1.2`
  - customer impact: `1.1`
  - implementation effort penalty: `0.8`
  - compliance importance: `1.5`

## Baseline ranking result

Observed ranking under default weights:

| Rank | Item | Score | Evaluation note |
| --- | --- | ---: | --- |
| 1 | Payment failure issue | 5.10 | Ranked first because it combines maximum business value and urgency with strong customer impact. |
| 2 | Messaging compliance fix | 5.09 | Nearly tied for first; strong compliance importance and urgency offset a lower customer-impact profile. |
| 3 | KYC refresh queue aging | 4.89 | High compliance importance, urgency, and risk reduction place it firmly in the top tier. |
| 4 | Identity verification enhancement | 4.71 | Balanced strength across compliance, value, and risk reduction. |
| 5 | Chargeback evidence package quality | 4.47 | High business value and customer impact keep it above service-operations work. |
| 6 | Customer complaint trend investigation | 4.13 | Strong urgency and customer impact, but lower compliance weight keeps it mid-pack. |
| 7 | Document intake backlog issue | 4.05 | Similar to complaint investigation, but higher effort keeps it slightly lower. |
| 8 | Collections strategy experiment | 3.54 | Moderate scores across all factors without a standout urgency signal. |
| 9 | Dashboard reliability defect | 3.17 | Useful internal reliability work, but lower business value and compliance importance reduce priority. |
| 10 | Call center workflow automation | 3.02 | Efficiency upside exists, but high effort and lower urgency push it to the bottom. |

## Ranking quality assessment

The baseline ordering is directionally credible for the intended use case:

- The top four items are all plausible executive-priority work items for a fintech operations environment.
- Compliance-sensitive items rank near the top, but do not automatically outrank severe payment reliability work.
- Pure efficiency work stays lower unless its impact is paired with urgency or risk reduction.
- High-effort work is visibly penalized, but not eliminated from the queue.

This is the expected behavior for a transparent rules engine intended to support prioritization review rather than replace it.

## Explainability checks

Each ranked item currently returns:

- a total weighted score
- per-factor contribution values
- normalized factor inputs
- a deterministic explanation string

Examples from the current backlog:

- `Payment failure issue`
  - Explanation: strongest lift comes from business value `+1.40` and urgency `+1.30`, offset by implementation effort `-0.48`
- `Messaging compliance fix`
  - Explanation: strongest lift comes from compliance importance `+1.50` and urgency `+1.17`, offset by implementation effort `-0.32`
- `Call center workflow automation`
  - Explanation: strongest lift comes from business value `+0.98` and urgency `+0.78`, offset by implementation effort `-0.56`

Result:

- The explanation text is consistent with the contribution tables shown in the UI.
- High-ranked items are explainable without reading source code.
- Negative effort impact is visible and easy to reconcile.

## Scenario sensitivity

Two weight-change scenarios were tested against the default ranking.

### Scenario A: compliance-heavy weighting

Configuration change:

- compliance importance increased from `1.5` to `2.5`

Observed ranking changes:

| Item | Baseline rank | New rank | Score delta |
| --- | ---: | ---: | ---: |
| Messaging compliance fix | 2 | 1 | +1.00 |
| Payment failure issue | 1 | 2 | +0.70 |
| Document intake backlog issue | 7 | 6 | +0.60 |
| Customer complaint trend investigation | 6 | 7 | +0.50 |

Interpretation:

- The engine responds as expected when regulatory sensitivity becomes more important.
- Messaging and KYC-related work become relatively stronger.
- Payment reliability remains top tier, which suggests the baseline business-value and urgency signals are not overly fragile.

### Scenario B: effort-heavy weighting

Configuration change:

- implementation effort penalty increased from `0.8` to `1.8`

Observed ranking changes:

| Item | Baseline rank | New rank | Score delta |
| --- | ---: | ---: | ---: |
| Messaging compliance fix | 2 | 1 | -0.40 |
| Payment failure issue | 1 | 2 | -0.60 |

Interpretation:

- Increasing the effort penalty suppresses expensive work first.
- The payment issue remains top tier but loses the number-one position because its effort penalty grows faster than the compliance fix.
- Most other items keep their relative ordering, which indicates moderate stability under weight changes.

## Test coverage status

The repository includes automated tests for:

- weighted score correctness
- expected ranking order on a fixed dataset
- neutral handling for missing values
- deterministic tie behavior

In a prior local run for this repo, the test suite completed successfully with `5 passed`.

## Known limitations

- The backlog is synthetic and intentionally small.
- Evaluation is based on heuristic plausibility, not historical delivery outcomes.
- No domain-reviewer gold ranking is included yet.
- The current explanation text is concise and deterministic, but still shallow compared with a richer decision rationale.

## Recommended next evaluation upgrades

- Add a benchmark backlog with reviewer-labeled priority tiers.
- Measure agreement between the rules engine and human reviewers.
- Track whether explanation text actually improves decision confidence in stakeholder review sessions.
- Add scenario presets for `growth`, `compliance event`, and `cost pressure` and compare rank movement by preset.
