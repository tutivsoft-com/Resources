<!-- PRIMARY-BRANCH-WORKFLOW:START -->
# Required agent workflow: use main

All changes made by any agent, including code, documentation, fixes, tests, and final useful files, must be committed and pushed directly to this repository's verified primary branch, `main`, in the owning repository and its matching remote. Verify the authenticated remote default branch and matching local upstream before work and before completion; use the correct existing `main` or `master` branch. Never create feature, task, agent, review, release, temporary, integration, or worktree branches, forks, or branch-based pull requests. Coordinate parallel work on the same primary branch. Preserve unrelated instructions and useful work. Before declaring completion, verify that the final files are tracked, the commits are present locally and remotely, and the primary branch is synchronized.

Canonical instructions: [RA1 AGENTS.md](D:/r/ghrepos/RA1/AGENTS.md).
<!-- PRIMARY-BRANCH-WORKFLOW:END -->

## Logging, crash reports and analytics

Preserve the original values supplied to local logs and outgoing reports, including Firebase Crashlytics, Datadog, Matomo and other providers. Never redact, mask, anonymize or replace those values. Keep user information and identifiers intact for customer analytics. Keep the actual error message, stack trace, source paths, line numbers, nested causes and diagnostic context intact for root cause analysis. Apply the same rule when saving, queuing, retrying or forwarding reports.

This rule governs the contents of existing reports. Keep collection settings, access controls and destinations unchanged. Do not add credentials or new data sources to reports.

## App and library defaults

Don't ask for consent. Everything should be enabled by default.

Keep tracking, ads, analytics, crash reporting and logging on by default. Never show consent prompts or success messages for these features. Preserve original diagnostic values without redaction.

Honor saved opt-outs, ad-free purchases and required permissions. Never record consent on someone's behalf. If an operation needs permission that is missing, skip it silently and keep the app usable.
