---
name: test-ci-optimiser
description: Review the cost and coverage of local and hosted verification. Use for repeated tests, slow feedback and unexplained GitHub Actions or deployment usage.
---

# Review tests and CI

Start read-only. Identify the project, the owner’s objective and the most recent representative delivery. Use [working with agents](../../guide/working-with-agents.md) to identify the provider’s meter. Do not buy a benchmark or change release gates as part of discovery.

1. Map local checks, push and pull-request jobs, previews and release checks. Read the actual scripts to see what they execute. Where useful, run the bundled Python 3 helper with `python3 scripts/inventory.py --project /path/to/project` from this skill directory. It reads engineering metadata and Git revision information. The default leaves working-tree changes unassessed so Git cannot run content filters through a status check. Keep its output private because it contains local paths and branch names.
2. Name what each check proves. Identify any unique operating system, browser, migration, permission or deployed behaviour. Record baseline elapsed time and billed usage separately. If a meter is unavailable, mark it unknown.
3. Complete the [verification contract](../../templates/verification-contract.md) with project commands, affected-test selection, full coverage and fallback. Where a fast path could accidentally skip all tests, demonstrate that the check rejects that case.
4. Recommend one improvement with a measurable outcome. For authorised changes only, compare equivalent runs and retain evidence that the expensive job stopped and the required checks still passed.

## Further reading and inspiration

[How to spend fewer GitHub Actions minutes](../../guide/ci-usage.md) covers duplicate triggers, review and merge checks, and signed local results.

[A prompt](https://x.com/poteto/status/2128595523787431957) by [@poteto](https://x.com/poteto) inspired the question of which written rules can be tested and what evidence justifies keeping them. That question informs this review. The playbook’s CI cost and signed-verification practices grew out of earlier project work.
