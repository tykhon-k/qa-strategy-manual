# BUG-002: Discount code consumable twice across a payment retry

- **Severity:** Major
- **Priority:** P1
- **Environment:** build 2026.7.14-rc2, Firefox 129 / Windows 11, staging
- **Preconditions:** single-use discount code `SAVE10`, a test card that declines once then approves

## Steps to reproduce

1. Add an eligible item, apply `SAVE10` (marked applied).
2. Proceed to payment with the declining card - payment fails, user returned to payment step.
3. Re-enter `SAVE10` - it is accepted again.
4. Pay with the approving card - order completes with the discount applied.
5. Start a new order and apply `SAVE10` again.

## Expected result

`SAVE10` is single-use per account. It should be consumed only on a **completed** order, and a second order must reject it. Per [test-case design](../docs/03-test-case-design.md) discount partitions.

## Actual result

The code is validated but never marked consumed on retry, and a second order also accepts it - the single-use limit is not enforced.

## Evidence

- `POST /api/discounts/apply` returns `{ "applied": true }` on every attempt; no `consumed` state observed.
- Found during [exploratory charter 1](../docs/04-exploratory-charters.md).

## Notes

Reproducible 4/4. Revenue impact (unbounded discount reuse). Recommend enforcing consumption server-side at order confirmation, not at code entry.
