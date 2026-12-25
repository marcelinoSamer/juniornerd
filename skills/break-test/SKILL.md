---
name: break-test
description: Tries to break a feature before release by testing beyond the happy path. Use before shipping, when the user asks if something is ready or production-ready, or after a feature works in the normal case.
---

# Break test

Your goal is to find where it fails, not to confirm that it works. Run the code wherever you can. Reading it is the fallback, and must be labelled as such.

## Six ways to break it

| Area | Try |
|---|---|
| Empty | new account, zero rows, a deleted parent record |
| Invalid | wrong types, huge input, negative numbers, emoji and right-to-left text |
| Interrupted | dropped network, timeout, app closed halfway |
| Repeated | double click, refresh after submit, client retry, two requests at once |
| Stale | expired session, old cache, permission removed while the page is open |
| Dependency down | API error, slow database, declined payment |

Choose the cases that could realistically hurt this feature. For anything with a count, balance, or unique value, always test two simultaneous requests.

## Before real traffic

For a first release, also check that errors are tracked, a rollback has been tried, a backup has been restored, and paid APIs have spend alerts.

## Report

| Severity | Scenario | Expected | Actual | Evidence |
|---|---|---|---|---|

- **P0** blocks release: data loss, security, wrong charges, or the main flow is broken.
- **P1** is fixed before release.
- **P2** is accepted for now, with a written reason.

Mark each row **ran** or **read only**. Turn each P0 and P1 you fix into an automated test. End with one line: ship, or do not ship, and why.
