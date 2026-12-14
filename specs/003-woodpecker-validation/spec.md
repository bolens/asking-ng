# Woodpecker automation validation

Run workflow syntax/security, selected source lint, and managed Spec Kit integrity
on the shared Woodpecker site for pull requests, main pushes, and manual checks.
This repository has no product runtime or product test suite.

Use the same immutable tooling revisions and security thresholds as the existing
hosted checks. Fail on failed producer commands. Contributor code receives no
publication credentials, privileged mode, host socket, or host Nix store.
Retire duplicate hosted checks only after genuine native PR and main success.
Keep GitHub metadata assignment and scheduled updater workflows on GitHub.

Move the existing default CodeQL Actions scan to a native job using the immutable
shared helper bundle. Pin both its commit and manifest SHA-256; verify all five
helper files before execution. Keep native analysis tokenless. A trusted main-only
GitHub workflow validates current native/forge identities and publishes Actions
SARIF for this repository only, retaining 90-day evidence and checkpoint state.

Qualify native PR and merged-main analysis before the controlled default-setup
cutover. Preserve the existing default configuration and hosted success; disable
default setup to permit the first external SARIF upload, verify processing, and
restore the saved configuration if publication fails. This adds automation
coverage only; product functionality remains unimplemented.
