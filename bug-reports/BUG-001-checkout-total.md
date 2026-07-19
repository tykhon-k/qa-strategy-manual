# BUG-001: Cart total not updated after removing the last discounted item

- **Severity:** Critical
- **Priority:** P1
- **Environment:** build 2026.7.14-rc2, Chrome 138 / macOS 14, staging
- **Preconditions:** logged-in user, cart with 2 items, discount code `SAVE10` applied

## Steps to reproduce

1. Open the cart with 2 items and `SAVE10` applied (total shows the discounted amount).
2. Remove item A.
3. Remove item B (cart now empty of discounted items).
4. Observe the order summary total.

## Expected result

Total recalculates to reflect the current cart; discount no longer applies to a zero-eligible cart. Per [test-case design](../docs/03-test-case-design.md) TP-1/TP-4.

## Actual result

Summary keeps the previously discounted total (`-10%`) even though no eligible item remains. Proceeding to payment charges the stale amount.

## Evidence

- `network: POST /api/cart/recalculate` returns 200 but response `total` unchanged from prior state.
- Screenshot: summary shows `EUR 44.99` for an effectively empty discounted cart.

## Notes

Reproducible 5/5. First seen in rc2. Workaround: refresh the cart page forces a correct recalculation. Suggests the client caches the total and does not re-render on the final removal.
