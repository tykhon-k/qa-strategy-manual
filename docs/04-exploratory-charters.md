# Exploratory testing charters

Session-based exploratory testing (SBTM). Automation covers the known paths; these charters go after the unknown. Each session is time-boxed (60-90 min) and produces notes, bugs, and new test ideas.

## Charter template

> **Explore** (target)
> **With** (resources / tools)
> **To discover** (information)

## Charter 1: discount + payment interaction

> **Explore** the discount code applied during payment retries
> **With** approve/decline test cards and valid/expired codes
> **To discover** whether a code can be consumed without a completed order, or applied twice across retries

Notes: on a declined-then-retried payment, confirm the code is not marked used until the order is confirmed. Raised [BUG-002](../bug-reports/BUG-002-discount-double-apply.md).

## Charter 2: session expiry mid-checkout

> **Explore** checkout across a session timeout
> **With** a short-lived session and a full cart
> **To discover** whether cart contents and entered address survive re-auth

Notes: cart preserved, address lost. Logged as a P2 usability issue; matches state model in [test-case design](03-test-case-design.md).

## Charter 3: input abuse on address form

> **Explore** the address form
> **With** very long strings, unicode, emoji, RTL text, pasted whitespace
> **To discover** validation gaps and layout breakage

Notes: 512-char city name overflowed the confirmation email template. Raised [BUG-001](../bug-reports/BUG-001-checkout-total.md) area follow-up.

## Debrief

After each session: what was covered, what was blocked, bugs found, and follow-up charters. High-value findings become new automated regression cases.
