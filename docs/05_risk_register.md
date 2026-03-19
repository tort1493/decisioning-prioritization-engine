# Risk Register

| Risk | Description | Impact | Current signal | Mitigation |
| --- | --- | --- | --- | --- |
| Biased weighting | Leaders may set weights that systematically favor one function or outcome. | High | Compliance-heavy scenario materially shifts the top rank. | Publish default weights, review changes in meetings, and log rationale for material updates. |
| Over-trusting rankings | Teams may treat the score as a final decision instead of decision support. | High | The top two items are nearly tied at `5.10` and `5.09`, which shows false precision risk. | Position the output as advisory and require human review for final prioritization. |
| Stale backlog data | Old factor scores can make the ranking misleading. | High | Static local dataset with no freshness metadata. | Define refresh cadence and include data recency checks in the operating process. |
| Gaming the score | Teams may inflate urgency or value to move work higher. | High | The system trusts manually assigned factor inputs. | Add review ownership, calibration sessions, and spot audits for scoring discipline. |
| Missing context | Dependencies, team capacity, or strategic timing may be absent from the inputs. | Medium | Current schema contains no dependency or resource fields. | Keep narrative summaries with each item and require meeting review before commitment. |
| False precision | Numeric scores can imply more certainty than exists. | Medium | Rank 1 and rank 2 are separated by `0.01`. | Display explanation text and factor breakdowns alongside the total score. |
| Effort overweighting | Increasing effort penalty can suppress work that is still strategically necessary. | Medium | Raising effort penalty to `1.8` changes the top-ranked item. | Use scenario review deliberately and avoid applying a single weighting preset universally. |
| Tie instability | Similar items could swap positions unexpectedly without deterministic logic. | Medium | Multiple mid-tier items are close in score. | Use fixed tie-breakers and automated tests. |
