# Requirements traceability matrix (RTM)

Maps requirements to the cases and defects that cover them, so coverage gaps are visible at a glance. In a real project this is generated from the test-management tool (see [test management](../docs/05-test-management.md)); here it is shown by hand.

| Req ID | Requirement                                 | Test case(s)   | Type             | Status  | Defects                                                    |
| ------ | ------------------------------------------- | -------------- | ---------------- | ------- | ---------------------------------------------------------- |
| REQ-1  | Cart totals recalculate on change           | TC-201, TC-202 | Automated API+UI | Pass\*  | [BUG-001](../bug-reports/BUG-001-checkout-total.md)        |
| REQ-2  | Valid card completes an order               | TC-210         | Automated E2E    | Pass    | -                                                          |
| REQ-3  | Declined card is recoverable                | TC-211         | Automated E2E    | Pass    | -                                                          |
| REQ-4  | Discount is single-use, within limits       | TC-220, TC-221 | Automated API    | Fail    | [BUG-002](../bug-reports/BUG-002-discount-double-apply.md) |
| REQ-5  | Address validation rejects incomplete input | TC-230         | Automated UI     | Pass    | -                                                          |
| REQ-6  | Confirmation page + email on success        | TC-240         | Manual + API     | Pass    | -                                                          |
| REQ-7  | Session expiry mid-checkout preserves cart  | TC-250         | Exploratory      | Partial | usability follow-up                                        |

\* REQ-1 passes the automated case but has an open edge-case defect (final-item removal); release gate treats it as not-done until BUG-001 is fixed.

## Coverage summary

- Requirements with at least one case: **7 / 7 (100%)**
- High-risk requirements automated: **REQ-1..REQ-5**
- Open defects blocking release: **BUG-001 (P1), BUG-002 (P1)**
