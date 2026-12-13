# Selecting step-based cases

Trace a supported path from the initial state to the final decision. At each step, ask which change of role, data, timing, or history would require a different check.

| Signal | Technique | How to choose cases |
| --- | --- | --- |
| Inputs with equivalent behavior | Equivalence partitioning | Pick one per class. Keep separate cases when the reason for rejection differs. |
| Amount, count, or deadline | Boundary values | Check below, at, and above the threshold where defined. Ask about unspecified equality or precision. |
| Several eligibility conditions | Decision table | Isolate decisive conditions and check overlaps. Ask which rule wins if they conflict. |
| Repeated actions or changing availability | State transitions | Vary the starting state or event order. Verify only documented effects of a retry or interruption. |
| Alternate or rejected path | Exception analysis | Identify where the sequence diverges and what the actor can observe there. End the case at that outcome unless recovery is in scope. |

If only the data changes, reuse the steps with a small dataset that links each input to its expected result. Split cases when the actions or checks change. Avoid permutations that exercise the same decision.

Use a variant map only when it explains a non-obvious selection:

| Criterion | Variation | Coverage decision |
| --- | --- | --- |
| [source] | [changed condition] | [case and step, equivalent case and reason, or open question] |
