# Woodpecker automation

The shared native pipeline runs the existing source lint, Spec Kit integrity,
actionlint and offline zizmor contracts through `bash scripts/ci/check-fleet.sh`.
The tooling revisions, checksummed actionlint and security thresholds match the
previous hosted checks. Keep the native current-head status required in branch
protection, and verify the genuine merged-main pipeline after delivery.

## CI organization

The [shared purpose phases](https://github.com/bolens/.github/blob/main/docs/woodpecker-transition.md#ci-organization)
describe repository automation here. Product behavior, a product test suite and
product publication remain unspecified.

| Phase | Check group / canonical local command | Native workflow / step | Retained hosted owner / boundary |
| --- | --- | --- | --- |
| `validate` | Complete Linux automation gate: `bash scripts/ci/check-fleet.sh` | `woodpecker` / `fleet-contracts` | PR, main push and native manual execution; Linux/amd64 tooling downloads are pinned and invocation-owned |
| `validate` | Focused workflow checks: `actionlint`; `zizmor --offline --min-severity medium --min-confidence medium .github` | Included in the same fleet helper | Manual hosted validation fallbacks retain their current entrypoints |
| `test` | Development-image tooling: `bash .devcontainer/smoke.sh` inside the built devcontainer | Separate from native policy checks | Native packaging builds the actual image on protected main and reviewed immutable commit refs; hosted manual fallback remains available |

The full helper reuses the existing pinned source and Spec Kit validators; it
requires the documented CI tools and network access for temporary downloads.
Use [the devcontainer guide](../.devcontainer/README.md) for that environment.
The native identity, protected check and hosted metadata/update authority remain
unchanged.

GitHub retains manual validation fallbacks, scheduled/explicit Spec Kit updates,
and metadata assignment. Native packaging builds the actual Dockerfile and runs
setup smoke with a read-only root filesystem, no network, and a nonroot editor.
The job-owned setup checkout remains writable. Native tooling checks alone do
not prove a container builds.

The container images are immutable. Review Woodpecker image pins and helper
tooling revisions monthly and after security releases; existing dependency
automation does not discover them. The retained GitHub action references have
weekly grouped Dependabot monitoring; actual update execution is separate evidence.
Updates need a reviewed PR and genuine native evidence. Recover by corrective or
revert PR. This repository has no product runtime or versioned artifact release.

## Actual editor packaging

The dedicated `build01` VM uses a capacity-one local backend. Protected main
pushes/manual runs qualify the merged result. PR authors do not automatically
enter this persistent root runner. A maintainer reviews an exact canonical PR
head, then uses `workspace-fleet native-promote bolens/asking-ng PR
--reviewed-head FULL_SHA` on the controller host to create an immutable
`ci/packaging/FULL_SHA` ref and private authorization receipt. The server's
mandatory repository, event and branch filters bind the job; admission requires
the exact receipt and a live GitHub policy that prohibits all ref updates and
deletions without bypass actors. Creating a matching ref directly grants no
runner admission. A changed PR head needs a new review, receipt and successful
native image check on that SHA before merge.

Publishing credentials are absent from the guest. The controller serializes
Grove memory with lin02 and drains an agent before shutdown. Require
`ci/woodpecker/push/packaging` on the PR commit after qualification; the normal
`ci/woodpecker/pr/woodpecker` gate remains required. The hosted manual fallback
can diagnose Docker regressions but does not replace native acceptance.
