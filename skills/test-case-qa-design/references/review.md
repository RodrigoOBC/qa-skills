# Reviewing step-based test cases

Read the suite against the requirements, then walk each case as if starting from its stated preconditions. Use row positions when steps are unnumbered.

1. **Coverage:** Find the step that actually verifies each required effect. Performing the action alone does not verify the result. For a missing case, cite the criterion and mark the case and step as **none**.
2. **Sequence:** Check that the actor, data, and state needed for each action are available. Flag missing setup, hidden dependencies on another case, impossible transitions, and actions after a terminal result.
3. **Observability:** Quote vague results, missing checks, or combined actions that make it impossible to locate a failure. Identify which effect the tester cannot verify.
4. **Support:** Trace outcomes to the requirements. Flag invented messages, controls, limits, or side effects. Cite the closest criterion or state **no supporting criterion**. Ask about unresolved behavior rather than treating it as a defined obligation.
5. **Duplicates:** Cite both cases when they exercise the same decision with equivalent data and checks. Shared navigation alone is not duplication.

| Finding | Criterion | Case / step | Evidence and impact |
| --- | --- | --- | --- |
| [type] | [ID or excerpt] | [case ID and step number] | [specific problem and what cannot be verified] |

Report open questions with the affected findings. If requirements are unavailable, state the coverage limitation and request the missing source; still report observable sequence or wording issues.
