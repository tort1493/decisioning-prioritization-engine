# Data Card

## Dataset

`data/backlog_items.csv` is a synthetic backlog for a fintech and operations prioritization workflow.

## Intended use

- Demonstrate deterministic backlog ranking in the Streamlit app
- Support score explainability examples in docs and demos
- Provide stable test and portfolio inputs

## Fields

- `item_id`: stable identifier
- `title`: work item name
- `domain`: business area
- `team`: owning team
- `owner`: primary reviewer or owner
- `summary`: short work description
- `business_value`: expected business impact on a 0-10 scale
- `urgency`: time sensitivity on a 0-10 scale
- `risk_reduction`: expected reduction in operational or fraud risk on a 0-10 scale
- `customer_impact`: customer effect on a 0-10 scale
- `implementation_effort`: delivery effort on a 0-10 scale
- `compliance_importance`: regulatory or control importance on a 0-10 scale

## Generation approach

- Hand-authored synthetic examples based on realistic fintech and operations backlog themes
- No production tickets, customer records, or proprietary company data

## Privacy

- No PII
- No customer data
- Safe to commit to source control

## Known limitations

- Scores are synthetic and reflect one hypothetical operating context
- The backlog is too small for benchmarking real organizational behavior
- Inputs can still encode human bias if reused in a broader tool
