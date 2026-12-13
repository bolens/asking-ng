# Packaging plan

The existing `.woodpecker.yml` remains a matching fallback; `.woodpecker/` adds
`packaging.yml` beside the existing automation gate. The packaging script owns
build, nonroot smoke and cleanup. This is a trusted-code local VM boundary, not
an untrusted container sandbox. The host controller owns admission, scheduling
pause/drain, resource limits and lifecycle. Main publication remains separate.
