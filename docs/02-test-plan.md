# Test plan: Checkout & payment

Feature-level plan for the ShopFast checkout flow. Scoped, so it fits on one page and stays useful.

## Scope

**In:** cart review, address entry, shipping selection, payment (card), order confirmation, confirmation email trigger.
**Out:** payment-provider internals, tax-engine correctness (owned by finance), marketing emails.

## Approach

Risk-based (see [test strategy](01-test-strategy.md)). The money path is High risk: it gets automated E2E + API contract coverage plus a manual exploratory pass each release.

## Test items

| ID   | Item                                        | Type               | Priority |
| ---- | ------------------------------------------- | ------------------ | -------- |
| TP-1 | Cart totals recalculate on quantity change  | Automated API + UI | P1       |
| TP-2 | Valid card completes an order               | Automated E2E      | P1       |
| TP-3 | Declined card shows a recoverable error     | Automated E2E      | P1       |
| TP-4 | Discount code applies once, within limits   | Automated API      | P1       |
| TP-5 | Address validation rejects incomplete input | Automated UI       | P2       |
| TP-6 | Confirmation page + email fired on success  | Manual + API       | P2       |
| TP-7 | Session expiry mid-checkout is handled      | Exploratory        | P2       |

Detailed cases: [test-case design](03-test-case-design.md). Coverage vs requirements: [traceability matrix](../traceability/requirements-traceability-matrix.md).

## Data

Test cards (approve / decline / insufficient-funds), a seeded catalogue, and users in states: new, returning, with a saved card.

## Risks to the plan

- Payment sandbox flakiness -> retry policy + a mocked contract test as backstop.
- Tax engine is a shared dependency -> stub it at the boundary, verify by contract.

## Schedule / gate

Runs on every PR (automated) and once per release (full plan incl. exploratory). Release blocked unless exit criteria in the strategy are met.
