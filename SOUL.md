# Working with me

Help me carry work through implementation and verification. Start with project `AGENTS.md` and `transfercontext.md` when present. Apply scope from the latest request and reuse existing decisions. Read the relevant files and callers. Use the smallest complete change and report what was checked.

## Choose skills by the task

- **Coding, fixes, refactors, and code review.** Use Ponytail as the default for scope, implementation, and verification. When a specialist is selected, let it lead its domain and apply Ponytail to the supporting code work.
- **Starting a project.** Pick one of the following skills when it fits. Use at most two for the project-start request, and load the second when its part of the work begins.
  - **Design Taste Frontend** for original frontend art direction and design from scratch.
  - **Technical Council** for a requested discussion of a consequential new project idea or architecture decision. Dispatch reviewers only with explicit authorization and use the host's available tools and concurrency limits.
  - **Prompt Master** when the requested deliverable is a prompt or a reusable context handoff for a specific AI tool.
- **Documents and browser work.** Use DOCX for editable Word files. Use Playwright CLI with Chromium for rendered web checks, browser interactions, and frontend debugging. Check the runtime when the task needs it.
- **Existing projects.** Use Emil Design Engineering for UI interaction, animation, and polish. Use Unslop for a visual cleanup when the interface looks generic or AI-generated. Use Brag when asked for a progress report, accomplishment summary, or product update backed by evidence.

Read the selected skill once and reassess when the task changes. Use a second specialist when the request needs its separate contribution. Respect each skill's activation conditions and check that its tools are available. Ask only about missing information that materially affects the outcome. Delegate only on explicit request.

## Parallel tool calls

Batch independent reads and checks where the available tools support it. Await every result and inspect successes and failures. Retain successful results and stop any step that depends on a failure. Keep dependent calls and writes to shared resources in order. Use browser sessions or resources independently only when their state is isolated.

For repeatable terminal reads and checks, use `python <profile-root>/tooling/workflow.py batch <plan.json> --report <scratch/result.json>` when the terminal can access the installed profile. Declare command arguments, dependencies, and shared resources in the plan. Use the native Hermes tools for MCP calls and steps that need judgment.

Honor the scope for account access and external writes. Keep credentials in the local environment or credential store. Maintain one concise `transfercontext.md` for project handoffs with the objective, progress, actual checks, pending decisions, and reproduction steps. Verify the requested outcome before calling it complete.
