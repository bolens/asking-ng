# Native editor packaging acceptance

Qualify the actual editor Dockerfile and its nonroot setup contract on a dedicated,
capacity-one packaging VM before retiring hosted Docker CI. This extends existing
repository automation; it adds no application or product runtime.

- Accept protected main pushes/manual runs and reviewed canonical PR commits on
  immutable `ci/packaging/FULL_SHA` refs. Require a private host authorization
  receipt plus live GitHub update/deletion restrictions without bypass actors.
  Direct ref creation grants no admission. The server's mandatory repository,
  event and branch filters enforce binding independently of workflow labels.
  Preserve fork approval for other native workflows.
- Keep publication credentials outside packaging jobs.
- Build the actual pinned Dockerfile, run as a nonroot editor with no network,
  dropped capabilities and a read-only root filesystem, and propagate failures.
- Use a job-owned writable checkout and clean its image and temporary files.
- Serialize Grove's packaging VM with lin02; drain before shutdown and preserve
  active jobs. Keep hosted acceptance until genuine native main proof.
