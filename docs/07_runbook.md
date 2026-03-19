# Runbook

## Local run

```bash
pip install -r requirements.txt
python -m streamlit run app/app.py
```

Optional:

```bash
make setup
make serve
make test
```

## Smoke tests

1. Launch the app and confirm the backlog table is populated.
2. Confirm the sidebar sliders change the ranking order.
3. Open the selected-item panel and verify the contribution table matches the chart.
4. Expand one review panel and confirm explanation text is present.
5. Run `pytest` and confirm the prioritization tests pass.

## Failure symptoms

- App starts but the ranked table is empty
- CSV parsing fails because required columns are missing
- Scores display but the contribution panel is blank
- Weight changes do not alter rank movement or score deltas
- Tests fail on score math or ranking order

## Likely causes

- `data/backlog_items.csv` was edited with invalid headers or empty required fields
- Dependencies were not installed in the active environment
- Import path issues prevent `src/` modules from loading
- Recent code changes altered factor names or contribution logic

## Rollback criteria

- A known high-priority regulatory or customer issue falls below clearly lower-value work without an intentional weight change
- Explanation text no longer matches the contribution values
- Tests for deterministic ranking or neutral missing-value handling fail
- The app cannot load the local backlog dataset

## Recovery steps

1. Re-run `pytest` to identify whether the issue is in score math or ordering.
2. Inspect `data/backlog_items.csv` for broken headers or malformed values.
3. Confirm the default `ScoreWeights` in `src/project/prioritization/models.py`.
4. Review `src/project/prioritization/engine.py` for factor normalization or contribution changes.
5. If needed, revert the last prioritization-specific code change and re-test.

## Ownership

- Product owner: repository maintainer
- Technical owner: repository maintainer
- Demo operator: repository maintainer
