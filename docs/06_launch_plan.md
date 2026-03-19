# Launch Plan

## Audience

Internal demo for AI leadership, product leadership, operations managers, and portfolio reviewers.

## Launch objective

Demonstrate a credible first-version decision-support tool that shows transparent ranking logic and explainability for business operations prioritization.

## Demo format

- Public Streamlit demo: `https://decisioning-prioritization-engine-3gtdqy536k93znykdgurnd.streamlit.app/`
- Local launch command: `python -m streamlit run app/app.py`
- Optional container demo: `docker build -t decisioning-prioritization-engine .` then `docker run -p 8501:8501 decisioning-prioritization-engine`

## Launch checklist

- Validate local or hosted app run on a clean environment.
- Confirm sample backlog loads correctly.
- Run automated tests.
- Review the top-ranked items and explanation text for credibility.
- Confirm documentation aligns with the implemented experience.

## Demo script

1. Open the app and frame the problem: teams need explainable prioritization, not black-box recommendations.
2. Review the default ranking and call out the top four items:
   - Payment failure issue
   - Messaging compliance fix
   - KYC refresh queue aging
   - Identity verification enhancement
3. Increase compliance weight to show `Messaging compliance fix` move from rank `2` to rank `1`.
4. Increase effort penalty to show high-cost work losing relative priority.
5. Open an item review panel and walk through the factor contributions and explanation text.

## Immediate next steps after MVP

- Add scenario save and load support.
- Add CSV upload for custom backlogs.
- Add reviewer notes and approvals.
- Add optional ML-assisted reranking with the rules engine retained as a benchmark baseline.
