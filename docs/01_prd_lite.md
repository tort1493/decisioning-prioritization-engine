# PRD Lite

## Goal

Deliver a local-first prioritization workspace that helps business and fintech operations teams decide which work items should be handled first and why.

## Users and jobs to be done

- Operations leader: review the backlog and understand which items should rise to the top under current business conditions.
- Product manager: adjust weighting assumptions and compare how the queue changes.
- Process improvement lead: defend prioritization decisions with a transparent factor breakdown.

## Current product behavior

- Loads a 10-item synthetic backlog from a local CSV
- Scores each item across six factors
- Penalizes implementation effort as a negative contribution
- Produces a deterministic ranking under default weights
- Shows explanation text and contribution values per item
- Shows rank movement versus the baseline scenario when weights change

## Functional requirements

- Load a backlog from a local CSV file.
- Score each work item using configurable weights for:
  - business value
  - urgency
  - risk reduction
  - customer impact
  - implementation effort
  - compliance importance
- Penalize higher effort through a negative contribution.
- Display a ranked list of items.
- Show factor-by-factor contributions and explanation text for each item.
- Support scenario comparison against baseline default weights.

## Non-functional requirements

- Runs locally with no external APIs.
- Deterministic output for the same input and weights.
- Reviewable logic with test coverage.
- Portfolio-quality UX appropriate for an internal tool demo.

## Success criteria

- A reviewer can explain the top-ranked item without reading code.
- Weight changes produce visible and understandable ranking shifts.
- Default ranking keeps severe payment and compliance work above lower-urgency efficiency work.
- Tests pass for score correctness, ordering behavior, and edge cases.
