# Coupon discount

## Ticket excerpt

- **AC1:** A valid coupon reduces the product subtotal by 10%.
- **AC2:** The minimum product subtotal is R$100. Above the minimum the coupon qualifies. Below it, explain the shortfall and leave the subtotal unchanged.
- **AC3:** Removing the coupon restores the original product subtotal.

## Design

**S1 — AC1, AC2.** Logical deduction: R$200 qualifies because it exceeds R$100. The discount is 10% of R$200, or R$20, leaving R$180.

```gherkin
Scenario: A qualifying purchase receives the coupon discount
  Given the customer's product subtotal is R$200
  When the customer applies the 10% coupon
  Then the discount is R$20
  And the discounted product subtotal is R$180
```

**S2 — AC2.** Explicit rule: below the minimum, the customer learns why the coupon does not apply and keeps the original subtotal.

```gherkin
Scenario: The purchase falls short of the coupon minimum
  Given the customer's product subtotal is R$90
  When the customer applies the coupon with a minimum subtotal of R$100
  Then the customer is informed that the purchase is below the coupon minimum
  And the product subtotal remains R$90
```

**S3 — AC3.** Explicit rule: removal restores the original subtotal.

```gherkin
Scenario: Removing the coupon restores the pre-discount subtotal
  Given the customer's original product subtotal is R$200
  And the coupon discount is in effect
  When the customer removes the coupon
  Then the product subtotal returns to R$200
```

**Open question — AC2:** Does a purchase of exactly R$100 qualify? The ticket specifies only the outcomes above and below that amount.

## Review

**Input:** A different, existing suite for the same ticket, summarized below.

| ID | Existing check |
| --- | --- |
| A | Apply the coupon to R$200; expect a R$20 discount and R$180 subtotal. |
| B | Apply the coupon to R$300; expect a R$30 discount and R$270 subtotal. |
| C | Apply the coupon to exactly R$100; expect a R$10 discount. |
| D | Apply the coupon to R$90; expect “appropriate feedback” and an unchanged subtotal. |

**Findings**

| Finding | Criterion | Scenario(s) | Evidence and impact |
| --- | --- | --- | --- |
| Coverage gap | AC3 | None | Every check applies a coupon. None verifies restoration after removal. |
| Duplicate | AC1, AC2 | A, B | Both exercise the same above-minimum calculation with no distinct boundary or rounding risk. |
| Unsupported expectation | AC2 | C | The R$10 discount assumes equality qualifies. Does the coupon apply at exactly R$100? |
| Unclear wording / partial coverage | AC2 | D | “Appropriate feedback” cannot distinguish a generic refusal from an explanation of the shortfall. |
