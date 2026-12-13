# Reviewing an existing suite

Use the supplied scenario IDs or titles. Include the relevant `Background` and assess each `Examples` row in context. Cite the row when only that case is affected.

1. **Coverage gaps:** For each criterion, locate checks for its conditions, event, and required effects. A matching title or setup alone is insufficient. Identify the missing effect for partial coverage. For a wholly missing behavior, cite the criterion and mark the scenario as **none**.
2. **Unsupported expectations:** Trace each asserted result back to the source. Flag contradictions, invented messages or limits, and outcomes chosen for unresolved conditions. Cite the closest criterion and the unsupported step; if no rule applies, say **no supporting criterion**. An undecided outcome calls for a question, not a coverage gap.
3. **Duplicates:** Compare the business conditions, event, and outcome. Cite both scenarios when different wording or sample data exercises the same decision without adding coverage.
4. **Unclear wording:** Quote the phrase that hides the actor, initial state, action, or observable result. Explain what a reader cannot verify.

## Findings template

| Finding | Criterion | Scenario(s) | Evidence and impact |
| --- | --- | --- | --- |
| [type] | [ID or excerpt] | [ID, title, row, or none] | [specific mismatch and what it leaves unverified] |

Attach any open question to the finding it resolves. If there are no findings, state the scope checked and any limits on the assessment. Stop at the report unless a rewrite was requested.
