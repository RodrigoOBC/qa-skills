# [Business capability]

Adapt the headings to the project. For a small request, put sources and deductions beside each scenario and omit the separate rule list.

## Rules

- **[Source ID] — Explicit:** [condition and required effect, with a short quote or source location]
- **[Deduction ID] — Logical deduction from [source IDs]:** [necessary conclusion and why it follows]

## Scenarios

**[Scenario ID] — Sources:** [rule and deduction IDs]

```gherkin
Scenario: [Business result under a specific condition]
  Given [relevant starting state and representative data]
  When [actor's business action or triggering event]
  Then [observable outcome]
```

Use `And` for another aspect of the same result. Describe the meaning of a required message; quote exact copy only when prescribed. Use `Background` for shared state only. Use `Scenario Outline` with `Examples` when distinct cases share the same behavior and step structure. Preserve the source for each row if it varies.

## Open questions

- **[Question ID] — [source ID]:** [What should happen under the unresolved condition?] [Which check depends on the answer?]
