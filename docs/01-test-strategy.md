# Risk-based test strategy

Sample strategy for **ShopFast**, a web checkout product (login, catalogue, cart, checkout, payment). It shows how I decide _what to test, how hard, and where to automate_ - before writing a single test.

## Quality goals

- Checkout and payment work for every supported path (the money flow).
- No regression reaches production without a green release gate.
- Mean time to detect a broken build is minutes, not a release cycle.

## Risk assessment

Risk = likelihood x impact. Effort follows risk, not feature count.

| Area                     | Likelihood | Impact   | Risk       | Test focus                                                      |
| ------------------------ | ---------- | -------- | ---------- | --------------------------------------------------------------- |
| Payment / checkout       | Medium     | Critical | **High**   | Automated E2E + API contract + manual exploratory on edge cases |
| Cart totals / discounts  | High       | High     | **High**   | Automated unit + API, boundary-value test cases                 |
| Auth / sessions          | Low        | Critical | **Medium** | Automated happy + negative, security review                     |
| Catalogue / search       | Medium     | Medium   | **Medium** | Automated smoke, exploratory                                    |
| Static / marketing pages | Low        | Low      | **Low**    | Smoke + link check only                                         |

## Test levels and ownership

| Level          | Owns       | Tooling                            |
| -------------- | ---------- | ---------------------------------- |
| Unit           | Developers | Jest / JUnit / pytest              |
| API / contract | QA + Dev   | REST Assured, Playwright API, Pact |
| E2E UI         | QA         | Playwright, Selenium               |
| Exploratory    | QA         | Session-based charters             |
| Non-functional | QA + SRE   | k6 (load), axe (a11y)              |

## Automation policy

Automate what is **stable, repeatable, and high-risk**; keep exploratory effort for the **new, ambiguous, and high-impact**. A test earns a place in the regression suite only if a failure would block a release.

## Entry / exit criteria

- **Entry:** build deploys to staging, smoke suite green, test data seeded.
- **Exit:** 100% of high-risk cases pass, no open critical/blocker defects, coverage of the money flow verified, release gate green in CI.

## Environments

Local -> CI (ephemeral) -> Staging (production-like) -> Production (smoke + monitoring). See [test management](05-test-management.md) for how runs and defects are tracked.
