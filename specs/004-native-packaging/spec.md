# Native editor packaging acceptance

Qualify the actual editor Dockerfile and its nonroot setup contract on a dedicated,
capacity-one packaging VM before retiring hosted Docker CI. This extends existing
repository automation; it adds no application or product runtime.

- Accept only protected main pushes and explicit main manual runs. The server's
  mandatory repository, event and branch filters enforce admission independently
  of workflow labels. Preserve fork approval for other native workflows.
- Keep publication credentials outside packaging jobs.
- Build the actual pinned Dockerfile, run as a nonroot editor with no network,
  dropped capabilities and a read-only root filesystem, and propagate failures.
- Use a job-owned writable checkout and clean its image and temporary files.
- Serialize Grove's packaging VM with lin02; drain before shutdown and preserve
  active jobs. Keep hosted acceptance until genuine native main proof.
