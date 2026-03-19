# Launch Plan

## Audience

Internal demo for AI leadership, product leadership, operations managers, and portfolio reviewers.

## Launch objective

Demonstrate a credible first-version decision-support tool that shows transparent ranking logic and explainability for business operations prioritization.

## Demo format

- Live demo format for the portfolio: local Streamlit application
- Launch command: `python -m streamlit run app/app.py`
- Optional container demo: `docker build -t decisioning-prioritization-engine .` then `docker run -p 8501:8501 decisioning-prioritization-engine`

## Launch checklist

- Validate local app run on a clean environment.
- Confirm sample backlog loads correctly.
- Run automated tests.
- Review top-ranked items and explanation text for credibility.
- Confirm documentation aligns with the implemented experience.

## Demo script

1. Open the app and frame the problem: teams need explainable prioritization, not black-box recommendations.
2. Review the default ranking and explain the top two items.
3. Increase compliance weight to show regulated work moving up.
4. Increase effort penalty to show expensive work moving down.
5. Open an item review panel and walk through the factor contributions.

## Immediate next steps after MVP

- Add scenario save/load support.
- Add CSV upload for custom backlogs.
- Add reviewer notes and approvals.
- Add optional ML-assisted reranking with the rules engine retained as a benchmark baseline.
