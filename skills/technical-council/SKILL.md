---
name: technical-council
description: Review consequential architecture or business tradeoffs through independent perspectives, anonymized critique, and evidence-based synthesis when the user asks for a council or multiple reviewers.
license: MIT
---

# Council review

This is an original Codex workflow, not the aiwithremy or ercoledevs package. Role diversity within one model is not independent model-provider evidence. Use for genuine decisions with competing options; routine factual questions and small fixes do not need a council.

Frame the decision neutrally with requirements, constraints, available evidence, and options. Choose perspectives that fit: architecture, reliability/security, performance/cost, product/customer, and implementation feasibility are examples. Keep evidence separate from speculation and retain dissent.

Before a multi-agent run, establish explicit user authorization, the intended review size, and resource expectations. Verify that the host supports delegation and keep each batch within its concurrency limit. Send each independent reviewer the decision packet and relevant evidence. If delegation is unavailable, offer a single-agent tradeoff discussion and describe its scope clearly.

Collect perspectives, anonymize candidate responses, and run a bounded critical review. Synthesize the recommendation, evidence, disagreements, missing information, and a concrete next action. Confidence follows evidence rather than vote count. Do not describe sequential role-play in the primary model as independent subagent review.

Save the decision and unresolved risks in the project's handoff when useful. Verify authorization for implementation, external provider calls, paid services, or deployment before taking those steps.
