# Test-case design

How the cases behind the [test plan](02-test-plan.md) are derived - so coverage is deliberate, not "click around".

## Equivalence partitioning + boundary values: discount code

Rule: discount codes are 6-10 alphanumeric characters; one use per order.

| Partition           | Example       | Expected                |
| ------------------- | ------------- | ----------------------- |
| Below min (5 chars) | `ABC12`       | Rejected: too short     |
| Min boundary (6)    | `ABC123`      | Accepted (if valid)     |
| Max boundary (10)   | `ABC1234567`  | Accepted (if valid)     |
| Above max (11)      | `ABC12345678` | Rejected: too long      |
| Non-alphanumeric    | `ABC-12`      | Rejected: invalid chars |
| Valid, second use   | `SAVE10` x2   | Second use rejected     |

## Decision table: order completion

Conditions: card valid, funds sufficient, address complete.

| Card valid | Funds | Address | Result                          |
| ---------- | ----- | ------- | ------------------------------- |
| Y          | Y     | Y       | Order confirmed                 |
| Y          | Y     | N       | Blocked: address error          |
| Y          | N     | Y       | Blocked: declined (funds)       |
| N          | -     | Y       | Blocked: card error             |
| N          | -     | N       | Blocked: card error shown first |

## State transition: checkout session

`Cart -> Address -> Payment -> Confirmed`, with `Session expired` reachable from any step returning the user to `Cart` with contents preserved. TP-7 exercises the expiry edges.

## Negative & error cases

Every P1 path has a matching negative case (declined card, expired session, duplicate discount). Error messages are asserted as user-recoverable, not just "an error appeared".

## Why this matters

Partitioning + boundaries + a decision table cover the input space with far fewer cases than brute force, and make gaps visible. Each case maps to a requirement in the [traceability matrix](../traceability/requirements-traceability-matrix.md).
