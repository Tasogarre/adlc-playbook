# Spend fewer GitHub Actions minutes

Follow one real change from the first push to release. Write down every job it starts, what each proves, how long setup and tests take, and which runner you pay for. Include previews, scheduled jobs, generated documents and automated reviews. Use your [actual GitHub usage](https://docs.github.com/en/billing/concepts/product-billing/github-actions) as the baseline. A faster release and a smaller bill are separate outcomes.

Before a batch of changes, estimate how many pushes, reviews, previews and releases it will trigger. Keep independently useful changes reviewable. If several edits must ship together, finish and review them locally before submitting the group. Use the same lint, type and test commands locally as CI. A fast check before a commit or push can catch a mistake before it consumes a hosted run. A missing tool must produce a visible failure.

## Remove repeated work first

| Where minutes go | What to change | What must still happen |
|---|---|---|
| Pushing to an open pull request starts the same suite twice. | Give ordinary branch validation one trigger. Cancel an obsolete branch run when its replacement covers the newer change. | Keep release tags, merge-queue checks and state-changing work such as deployments and migrations. An old rerun must never cancel the current check. |
| Every small edit starts a full suite, preview or paid review. | Run affected tests locally during editing. Give passive documentation a cheap path and request expensive optional reviews when needed. Classify the change before starting a runner or building a preview. | Use trusted rules to classify the actual change. Keep document, secret and privacy checks. Instructions that affect execution, shared dependencies and uncertain changes need wider checks. Test this on both the pull request and the merge. |
| A seconds-long check starts a fresh machine and installs dependencies again. | Combine compatible checks as named steps, share verified setup and remove subsets already run by a larger suite. Measure before adding workers. | Report independent failures even when an earlier step fails. Isolate databases and other shared state. Bound caches and prove the uncached run works. A cache hit alone proves no test passed. |
| Merging repeats checks that already passed in review. | Match the files that actually passed on the proposed merge with the files that landed. Reuse a successful result only when all inputs to that check are unchanged. | Rerun checks that depend on the event, commit ID, history range, environment or live service. If provenance is unclear, run the full check. |
| Every push gets an entire browser or end-to-end suite. | Separate per-change feedback from full release coverage. Where justified, agree which changes or scheduled runs need the whole suite and how recent it must be. | Preserve required user journeys, browsers and platforms. Check the actual deployment before release where deployed behaviour matters. Changing test frequency needs its own approval. |

For example, changing the wording in a help page may need link and privacy checks. Changing the instructions used to generate a help page can affect software behaviour even though both files end in Markdown. Test both cases before letting a rule skip the build. If a release already has a tested preview, reuse it only after verifying the exact deployment and configuration are still suitable.

## When GitHub can accept a local result

For an expensive check that genuinely repeats local work, a project can teach GitHub to verify a **signed receipt**. This is useful for repeatable checks such as linting, type checking, unit tests and builds. Browser or end-to-end suites need additional evidence about the environment they exercised. A quick local test is useful feedback. Only a complete qualifying run can earn a receipt for its stated scope.

1. **Agree what counts.** The owner approves the machine and the specific checks it can certify. Start with a full hosted comparison. Keep untrusted contributions on hosted runners. Installing this guide grants no machine that authority.
2. **Record what actually ran.** On a clean copy of the exact change, record the tools, dependency versions, test configuration, expected and actual tests, skips and results. A final isolated process signs after the run. Test code never receives the signing key. For browser proof, also record the exact approved deployment, required browsers and screen sizes, retries and cleanup.
3. **Have GitHub check the receipt independently.** Use a verifier and approved keys from the trusted base branch. Check the repository, merged file contents, purpose, inputs, completeness and expiry. A receipt for unit tests cannot certify a browser run. Keep checks for anything the machine could not prove, such as native Linux behaviour, deployment permissions or current database state.
4. **Practise rejection and recovery.** Try a valid receipt, a changed file, an expired receipt and a missing test. Only the valid one should replace the named job. A changed verifier or trust policy needs fresh hosted qualification. Missing or invalid proof runs the full hosted check when authorised, or blocks the release with a clear next step. Keep a full-run option and a way to revoke a machine's key.

## How to tell whether it worked

Read recent run records. Count how often GitHub accepted the result, why it fell back and whether the expensive job actually stayed off. If ordinary changes always take the long route, the expected saving is still zero. Compare representative before-and-after runs, including the local machine time, hosted setup, retries and any build cost moved to a different service.

Start with one duplicated job. Record the result, retained checks and rollback in the [verification contract](../templates/verification-contract.md). If there is little duplication, a short local check and the existing hosted suite may already be the right arrangement.
