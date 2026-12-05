---
name: adlc-project-setup
description: Set up a new project for a solo owner using one or more coding agents. Establish the first user journey, local instructions, verification and spending boundaries.
---

# Set up a new project

Resolve this skill’s installed link to its source. Read the project instructions and the **Start a new project** section of [project workflows](../../guide/project-workflows.md). If the repository already ships working software and the request is to assess it, use the audit workflow.

- Identify the target root and any existing conventions. Preserve owner edits and record project-specific exceptions locally.
- If asked for a setup plan, return proposed changes. For authorised adoption, write the minimum useful pointer and project notes. Use the checkout’s pointer helper if available and appropriate, or add a normal Markdown link to the locally installed playbook. Check the diff and confirm that a repeat would leave unrelated instructions intact.
- For each new instruction, decide who needs it and when. Put a reliable mechanical check beside the code and link to it. Keep authority, exceptions and recovery steps visible.
- Select one end-to-end user outcome, one quick check and the release check. Keep paid and live dependencies outside local tests. Load [engineering terms](../../guide/patterns.md) only if a specific risk calls for one.
- Return the changed paths, observed result, unverified dependencies and next action. A setup request by itself does not enable production changes, external posting or paid services.
