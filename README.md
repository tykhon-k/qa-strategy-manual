# qa-strategy-manual

[![CI](https://github.com/tykhon-k/qa-strategy-manual/actions/workflows/ci.yml/badge.svg)](https://github.com/tykhon-k/qa-strategy-manual/actions/workflows/ci.yml)

The **thinking** side of QA - test strategy, manual and exploratory testing, and test management - as the artifacts a team actually uses. Automation proves the known paths; this repo shows how I decide _what_ to test, find what automation misses, and keep coverage and defects traceable.

Built around a sample checkout product (**ShopFast**) so the documents are concrete, not abstract templates.

## Contents

| Area                                                            | Document                                                                                             |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Risk-based strategy                                             | [docs/01-test-strategy.md](docs/01-test-strategy.md)                                                 |
| Feature test plan                                               | [docs/02-test-plan.md](docs/02-test-plan.md)                                                         |
| Test-case design (equivalence, boundary, decision table, state) | [docs/03-test-case-design.md](docs/03-test-case-design.md)                                           |
| Exploratory charters (SBTM)                                     | [docs/04-exploratory-charters.md](docs/04-exploratory-charters.md)                                   |
| Test management (Jira / TestRail / Xray)                        | [docs/05-test-management.md](docs/05-test-management.md)                                             |
| Bug reports + template                                          | [bug-reports/](bug-reports/)                                                                         |
| Requirements traceability matrix                                | [traceability/requirements-traceability-matrix.md](traceability/requirements-traceability-matrix.md) |
| BDD / Gherkin specs                                             | [bdd/](bdd/)                                                                                         |

## How to read it

Start with the [strategy](docs/01-test-strategy.md) (what gets tested and why), then the [plan](docs/02-test-plan.md) and [case design](docs/03-test-case-design.md) (how), the [exploratory charters](docs/04-exploratory-charters.md) (finding the unknowns), and the [RTM](traceability/requirements-traceability-matrix.md) (coverage back to requirements). Two worked [bug reports](bug-reports/) show the reporting standard.

## Validated in CI

Not just prose: CI runs **markdownlint** on every document and a **Gherkin structural check** on every `.feature` file, so the artifacts stay well-formed.

```bash
npx markdownlint-cli2 "**/*.md"
python3 scripts/check_gherkin.py
```
