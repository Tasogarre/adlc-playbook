# How to deliver a change

These are the decisions behind the playbook. Use them when writing a brief, reviewing an agent’s work or deciding whether a change is ready for someone else to use.

## Plan and implement

1. **Keep a change reviewable.** Give it one user outcome and a clear boundary. Land small, complete changes while the decisions are still fresh. Split independent work when doing so makes verification easier.
2. **Review before publishing.** Read the actual diff and the relevant checks before opening a pull request. Give a second reader the expected behaviour and the change itself. Resolve findings, rerun affected checks and confirm that the reviewed revision is the one being promoted.
3. **Decide where generated files come from.** Give each generated artefact an authoritative input and an owner. Commit source and output together if consumers require both. If the main branch generates the output, feature branches should avoid publishing competing copies.
4. **Give concurrent writers isolated checkouts.** Verify root, branch and revision before either agent writes. List shared databases, ports, deployments and fixtures separately. A worktree isolates Git state but cannot isolate a shared service.

## Prove what matters

5. **Check the actual state.** A status string can appear in a filename or error message. Inspect the expected structured field and the operation’s result. Mark an unreadable or missing response as unknown.
6. **Demonstrate a guard failing.** In a safe test, supply a case the guard must reject. If weakening the guard still produces a passing test, find the branch the test actually reached.
7. **Check that the right tests ran.** Verify the command’s exit status, which tests were collected and any unexplained skips. A green report with an empty suite proves very little. Keep the component under test real and substitute a dependency at an explicit seam.
8. **Check fixtures against the real contract.** Compare a synthetic fixture with a documented schema or an authorised, minimised sample. Include a missing field and an unexpected value. Keep raw private inputs outside public examples.
9. **Inspect what the user receives.** Open the exported file, read the stored result or exercise the deployed route. The command line that requested an output can look right even when its result is wrong.

## Release and learn

10. **Name the environment.** Confirm the intended revision, database and deployment before interpreting a result or changing state. Use synthetic data in previews. Determine how migrations affect both the old and new application versions.
11. **Leave evidence another person can use.** Record the check, the observed result and material limits. A deployment approval, a passing local test and a successful production check are separate facts. Time and cost estimates should say what they measure.
12. **Fix the cause of repeat incidents.** Ask what would allow a similar mistake elsewhere. A single useful test, a simpler interface or a clearer ownership rule often costs less than adding a new process for every project.

## When the product grows

- **Models and prompts.** Keep a small set of representative inputs, expected facts and unacceptable failures. Compare candidate and baseline on the same cases. Review ambiguous outputs without showing the model name where practical. Record variability and cost before switching.
- **Tools and sensitive data.** Treat retrieved content as data. Grant the agent only the authority its current task needs. Keep an audit trail for externally visible actions. Use the [project audit](../skills/adlc-project-audit/SKILL.md) when adding a new integration or moving from private use to a public demo.
- **Release and recovery.** Keep preview and production settings distinguishable. Verify permissions as the intended user, exercise a restore where state matters, and explain what cannot be reversed. For unattended work, record permitted actions, stop conditions and who can approve promotion before the run starts.
- **Verification costs.** Use a fast local check while editing, then complete the checks required for the exact release. Keep hosted proof for platform-specific behaviour. A [verification contract](../templates/verification-contract.md) makes the difference visible.
