---
name: adlc-project-audit
description: Review an existing project against the ADLC playbook and return prioritised findings with evidence. Use for adoption reviews, reliability gaps, agent handoffs or repeated verification costs.
---

# Audit an existing project

Resolve this skill’s installed link to its source. Follow **Audit an existing project** in [project workflows](../../guide/project-workflows.md). Read the repository instructions first. An audit is read-only. Do not install the playbook, edit settings, run deployments or buy usage as part of discovery.

1. State the revision and the user journey being assessed. Inspect the smallest set of files and existing results that can answer the applicable questions. Skip secrets, personal records and unrelated work.
   Sample one always-loaded instruction when identifiable. Follow its pointer or check and record drift if found. If repetition or conflict warrants deeper review, use the [instruction audit](../adlc-instruction-audit/SKILL.md). No experiment or document changes are needed for this check.
2. For each material finding, record status, evidence location, affected person or resource, the smallest repair and its acceptance check. Separate checked behaviour, missing evidence, exceptions and inapplicable recommendations.
3. Prioritise findings by consequence. If no issue is supported, say what was checked and what remains unknown. A missing file name alone cannot prove a missing capability.
4. Return the audit in the conversation unless the owner asks to save it. Finish with the most valuable next action. Look up [engineering terms](../../guide/patterns.md) or [tool and cost guidance](../../guide/working-with-agents.md) only where relevant.
