# Test management workflow

How work, coverage, and defects are tracked with Jira + a test-management tool (TestRail or Xray) - the process a team actually runs on.

## Tools

- **Jira** - stories, defects, release scope.
- **Xray / TestRail** - test cases, test runs, and the coverage report back to Jira issues.
- **CI** - the source of truth for automated results, pushed into the run.

## Case and run structure

```text
Test Plan (release)
 └─ Test Set: Checkout
     ├─ Test Case TC-201  (linked to story SHOP-14)
     ├─ Test Case TC-202  (linked to story SHOP-14)
     └─ Test Execution (per build) -> pass/fail + evidence
```

Every test case links to the requirement it covers, so the [traceability matrix](../traceability/requirements-traceability-matrix.md) is generated, not maintained by hand.

## Defect workflow

`Open -> Triaged -> In progress -> In review -> Verified -> Closed`, with `Reopened` from Verified when a fix fails re-test. Severity (business impact) is tracked separately from priority (fix order) - see the [bug report template](../bug-reports/template.md).

## Definition of done (QA slice)

- Acceptance criteria covered by at least one case.
- Automated where the strategy says so; exploratory session done for high-risk stories.
- No open blocker/critical defects; run recorded against the build.

## Metrics that drive decisions

| Metric                       | Why                       |
| ---------------------------- | ------------------------- |
| Escaped defects (prod)       | Is the gate working?      |
| Flaky-test rate              | Is the suite trustworthy? |
| Automated vs manual coverage | Where to invest next      |
| Mean time to detect          | Fast feedback health      |

Metrics are a compass, not a scoreboard - they point at the next improvement, not at people.
