---
name: adlc-project-audit
description: Review an existing project against the ADLC playbook and return prioritised findings with evidence. Use for adoption reviews, reliability gaps, agent handoffs or repeated verification costs.
---

# Audit an existing project

Resolve this skill’s installed link to its source. Follow **Audit an existing project** in [project workflows](../../guide/project-workflows.md). Read the repository instructions first. An audit is read-only. Do not install the playbook, edit settings, run deployments or buy usage as part of discovery.

1. State the revision and the user journey being assessed. Inspect the smallest set of files and existing results that can answer the applicable questions. Skip secrets, personal records and unrelated work.
   For a full project assessment, perform both specialist reviews below and use their findings in the same report. Read their procedures and carry out the applicable read-only steps. For a narrowly requested review, respect that scope. Call either specialist directly when that is all the owner wants.
   - **Project instructions.** Use the [instruction audit](../adlc-instruction-audit/SKILL.md) in Normal mode by default. Trace written rules to checks and exceptions. Use Intense mode only when requested.
   - **Tests and CI.** Use the [test and CI review](../test-ci-optimiser/SKILL.md) to map what runs locally, before merge and on release, what each check proves, and where coverage or effort is duplicated. Read configuration and existing results. Do not start the test suite or hosted jobs by default. If there is no CI, still assess local verification and explain the missing or inapplicable part.
   Keep the broader lifecycle review covering user outcomes, handoff, privacy, release and recovery. Share evidence between the two reviews. For each return the scope, one finding or a supported no-finding, and what remains unknown. Mark an unavailable or irrelevant area explicitly. Do not invoke project setup, install anything or implement either specialist’s recommendations.
2. For each material finding, record status, evidence location, affected person or resource, the smallest repair and its acceptance check. Separate checked behaviour, missing evidence, exceptions and inapplicable recommendations.
3. Prioritise findings by consequence. If no issue is supported, say what was checked and what remains unknown. A missing file name alone cannot prove a missing capability.
4. Return the audit in the conversation unless the owner asks to save it. Finish with the most valuable next action. Look up [engineering terms](../../guide/patterns.md) or [tool and cost guidance](../../guide/working-with-agents.md) only where relevant.
