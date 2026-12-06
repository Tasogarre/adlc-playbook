---
name: adlc-instruction-audit
description: Review agent-facing instructions for repeated context, drift and gaps in enforcement. Produce a read-only, evidence-backed recommendation. Use when guidance is costly, contradictory or growing hard to maintain.
---

# Review project instructions

Find the smallest change that would save repeated work without losing a decision, a safeguard or someone’s ability to recover. The default deliverable is a short report in the conversation. Do not delete, shorten, move, archive or disable instructions during the audit. Do not add CI jobs, run repository scripts or launch model experiments as a side effect.

## Choose the depth

**Normal (default).** Trace a small, representative set of consequential rules across the project’s active entry points. Include an existing control, a candidate for automation and a judgement or exception when present. For each mechanical rule, find its actual trigger and determine whether it distinguishes a good example from a bad one. A test with the right name is a starting point. Record cases it misses, even when the suite is green. Stop when more sampling would not change the owner’s next decision.

**Intense (on request).** Use the [intense procedure](intense.md) for a claim-by-claim review of a stated scope, challenging tests with counterexamples and proposing exact checks and retained wording. Both modes are read-only. A narrow request can use either mode without launching the wider project audit.

## Trace rules to evidence

1. Identify the project revision, the coding tool, the working directory and the task. For a broad review, inventory the relevant instruction files, skill entries, scoped rules and design documents. The optional [inventory helper](scripts/inventory.py) lists candidate paths and stored byte sizes at a local Git commit. It reads no document bodies. Add relevant ignored, untracked, global, imported or generated instructions to the coverage notes without collecting secrets.
2. Separate what is **automatically supplied**, **advertised by name**, **read on demand**, **human reference**, or **unknown**. Inspect the tool’s effective configuration or an authorised session trace if available. File size measures storage. A file-open event alone cannot establish context use or cost.
3. Select a repeated decision, conflicting rule or costly always-loaded passage. Work at the claim or paragraph level. Identify its readers, trigger, authoritative source and what could go wrong if someone missed it. Preserve mixed-purpose files. Stop when the next finding would not change the recommendation. Avoid a target percentage for text removal.

## Recommend a disposition

| What the evidence shows | Default recommendation |
| --- | --- |
| Permission, privacy, spending, destructive actions, release, rollback, incident recovery, compliance, an exception or an unresolved decision | **Keep and protect.** Preserve the wording and its point of discovery. If outdated or conflicting, name the conflict and its owner. Retain the existing boundary until it is resolved. |
| A person needs the purpose, trade-off or rare workflow | **Keep.** A routine task cannot measure the value of disaster recovery or explain why a policy exists. |
| Several passages repeat the same current mechanics | **Point to one source.** Propose a short pointer in a preview. Keep prerequisites, local exceptions and human navigation visible. Check other consumers, including external users. |
| A stable, deterministic rule can be checked cheaply | **Add proof first.** Prefer an existing type, test or lint. Check a valid case, a violation and any allowed exception. If a proposed check does not yet exist, describe the expected results and label them untested. Retain the intent, remedy and who may authorise exceptions. Count maintenance and CI cost. |
| A file was never opened, ownership is missing, or reachability is uncertain | **Keep pending evidence.** Silence, age, apparent duplication and a passing suite are insufficient grounds for removal. |

For each automation candidate, name when the check should run, why that point is suitable, what a false alarm would cost, and the exact wording the owner should keep. Choose an earlier local warning for ambiguous cases. Reserve blocking checks for reliable rules with clear exceptions.

Rank by expected benefit, confidence and the cost of being wrong. For a first pass, choose one high-confidence improvement someone can reverse easily. State the recommended action yourself and why it is safe. Do not hand the owner a list of files to judge. For each material finding give the source path and section, audience or loading evidence, consequence of a wrong decision, smallest reversible next step, acceptance check and remaining uncertainty. Where useful, show the proposed wording next to the original in the report. If the recommendation cannot be justified, leave the original alone. An audit never approves its own edits.

## Worked examples

See [a tested comparison of two agent guides](examples/two-agent-guides.md) for the owner’s decision, the results and the limits of the trial. For a Normal finding followed through in Intense mode, see [the fictional reading-list export](examples/reading-list-export.md).

- A setup guide and three skill files list supported file extensions. A parser owns the list, but one skill documents an exception for legacy imports. Preview a link to the parser and keep the exception where import reviewers will see it. Verify both a supported extension and the legacy case.
- A release rule requires the owner’s approval. CI rejects malformed releases but cannot grant approval. Keep the rule in the release path even if every ordinary build passes.
- A rollback runbook never appeared in two feature sessions. Neither session needed a rollback. Keep the runbook and its entry point. A recovery drill can test whether someone can find and follow it.

## When an experiment earns its cost

Use a static review and existing checks first. A separate, authorised experiment can compare the current version with **one** reversible change to low-risk guidance. Preserve all authority and recovery instructions in both conditions. Use disposable, isolated copies with synthetic inputs, without credentials, external writes or shared state.

Before running, choose representative tasks and an edge case, critical pass/fail checks, a quality margin, and a time or token budget. Hold the model, effort, harness, permissions, tools and starting code fixed. Start fresh sessions, vary run order and record which instructions were actually supplied. Prefer deterministic probes and blind review of the resulting artefact. Check the relevant actions and failure traces as well. A good final diff can hide an unsafe intermediate action. Count retries, review and failed runs. If the context or grading leaked, mark the result inconclusive.

A handful of runs is a pilot. Report paired observations and uncertainty. One critical regression vetoes the candidate. An inconclusive comparison keeps the baseline. A favourable pilot may justify a reviewed preview. Preserve the source. If implementation is requested separately, use a small versioned diff, verify discovery and behaviour in each affected tool, and name the exact revert. Keep a separate restorable copy for material outside version control before changing it.

## Inspiration

[A prompt](https://x.com/poteto/status/2128595523787431957) by [@poteto](https://x.com/poteto) inspired the question of which written rules can be tested and what evidence justifies keeping them. This adaptation reports recommendations and preserves the owner’s decision about changing or removing instructions.
