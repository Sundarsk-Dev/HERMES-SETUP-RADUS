---
name: brag
description: Draft evidence-linked accomplishment reports, standups, promotion material and product updates from user-supplied or explicitly authorized sources. Report source coverage and distinguish completed work, measured impact, estimates and plans.
---

# Brag

Use for a requested accomplishment report or product update draft. Select narrative,
technical log or announcement mode from the request. Reuse supplied dates, audience
and evidence; ask only material gaps. With no task, give brief usage and stop.

## Evidence workflow

1. Define the audience, time range, timezone and output. Default to a concise draft.
2. Use supplied records and explicitly authorized sources. Prefer connected official
   tools when available. Read [source guidance](reference/data-sources.md) only as needed.
3. State coverage: which sources and dates were checked, which were unavailable,
   excluded or not requested. Partial coverage is a valid result; never imply a full audit.
4. Deduplicate related records into deliverables using
   [clustering](reference/clustering.md). Preserve each item's actual status.
5. Link factual claims to their evidence. A merged change is not automatically a
   released product. Separate work completed, verified outcomes and future plans.
6. Label impact as measured, estimated or unmeasured. Counts of PRs, comments or
   sessions do not prove business impact or review depth. Never manufacture metrics.
7. Draft using the relevant [narrative](templates/narrative.md),
   [log](templates/log.md) or [announcement](templates/announce.md) template.
   Remove empty sections and unsupported claims.
8. Check dates, links, attribution, status, duplicate counts and coverage before delivery.

For dates, see [date guidance](reference/date-parsing.md). Estimates must name
their assumptions and must not be presented as measurements.

## Persistence and permissions

- Drafting does not authorize posting to Slack, sending messages or publishing.
  External delivery requires the user's explicit instructions and connected tools.
- Follow project instructions and the user's authorization for Git access. Use
  supplied commit or pull request exports when those are the authorized sources.
- Do not scan Codex/Claude session logs, accounts, repositories or directories
  automatically. Request scoped exports or authorization when evidence is missing.
- Impact/value records are optional outputs. Update an existing user-selected
  project document when requested; do not store personal records in the skill directory.
- Keep credentials in the host secret store/environment. No tokens in documents.
- No injected shell commands, hooks, automatic source discovery, companion installs
  or subagents. Follow project approvals and Markdown limits.
