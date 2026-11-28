# Authorized evidence sources

Use user-supplied documents/exports or sources explicitly authorized for this task.
A connected account does not authorize scanning every workspace or channel.

| Source | What to preserve | Boundary |
|---|---|---|
| PR/task exports | URL, author, dates, status, release evidence | Merged does not imply deployed |
| Local project evidence | Deliverables, check commands/results, relevant dates | Read only needed project files |
| Session summaries | User-provided summary and its scope | No automatic session-log scans |
| Approved connectors | Relevant record IDs/links and access limits | Use official tools; no posting |
| Incident/monitoring records | Actual time window, affected scope, measured recovery | Do not infer avoided cost |
| User estimates | Assumptions, source and uncertainty | Label estimated |

Every report states checked dates/sources and missing, excluded or unavailable ones.
If only supplied local evidence was used, say that Git/GitHub, Slack, tasks,
monitoring and sessions were not queried. Do not treat an absent source as proof
that no work occurred.

Follow project Git restrictions and external-write authorization. Missing accounts
are optional coverage gaps; do not initiate OAuth, install connectors or ask for passwords.
