# Runbook

## Runtime targets

- Public demo: `https://decisioning-prioritization-engine-3gtdqy536k93znykdgurnd.streamlit.app/`
- Local app: `python -m streamlit run app/app.py`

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

1. Launch the app and confirm the backlog table is populated with 10 items.
2. Confirm the default top-ranked item is `Payment failure issue`.
3. Confirm `Messaging compliance fix` appears in the top two under default weights.
4. Increase compliance weight and verify `Messaging compliance fix` can move to rank `1`.
5. Open the selected-item panel and verify the contribution table matches the visible explanation text.
6. Run `pytest` and confirm the prioritization tests pass.

## Failure symptoms

- App starts but the ranked table is empty
- CSV parsing fails because required columns are missing
- Scores display but the contribution panel is blank
- Weight changes do not alter rank movement or score deltas
- Tests fail on score math or ranking order
- The top-ranked item changes unexpectedly under default weights after a code or data change

## Likely causes

- `data/backlog_items.csv` was edited with invalid headers or malformed values
- Dependencies were not installed in the active environment
- Import path issues prevent `src/` modules from loading
- Recent code changes altered factor names, weights, tie-break logic, or contribution math

## Rollback criteria

- A known high-priority regulatory or customer issue falls below clearly lower-value work without an intentional weight change
- Explanation text no longer matches the contribution values
- Tests for deterministic ranking or neutral missing-value handling fail
- The app cannot load the local backlog dataset
- Default ranking no longer places severe payment or compliance items in the top tier

## Recovery steps

1. Re-run `pytest` to identify whether the issue is in score math or ordering.
2. Inspect `data/backlog_items.csv` for broken headers or malformed values.
3. Confirm the default `ScoreWeights` in `src/project/prioritization/models.py`.
4. Review `src/project/prioritization/engine.py` for normalization or contribution changes.
5. Compare the observed top ranks with the documented baseline in `docs/03_evaluation_report.md`.
6. If needed, revert the last prioritization-specific code or data change and re-test.

## Ownership

- Product owner: repository maintainer
- Technical owner: repository maintainer
- Demo operator: repository maintainer
