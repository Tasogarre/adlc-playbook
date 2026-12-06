# Twelve engineering terms that help you ask for the right change

Start with what could go wrong for the person using the software. Pick the term that helps explain that risk and ask for an observable result. These are design choices. Applying all twelve to a small change would usually make it harder to review.

The idea for this guide came from [a post about engineering vocabulary](https://x.com/vineerpasam/status/2128536866387636702) by [@vineerpasam](https://x.com/vineerpasam). The examples and verification questions here are the playbook’s own.

## When something must stay true

| Term | When it earns its place | What to ask an agent to show |
| --- | --- | --- |
| [Idempotency](https://docs.stripe.com/api/idempotent_requests) | A repeated request could create a second charge, booking or job. Give one logical operation a durable identity. Persist its outcome or reconcile with the provider when the outcome is unknown. Check the provider’s key scope, retention and payload rules. | In a fake provider, let the charge succeed and lose the response. Retry the same purchase and verify one charge. A second intentional purchase still works. A key generated afresh on each attempt fails this test. |
| [Invariant](https://www.eiffel.org/doc/eiffel/Design_by_Contract_and_Assertions) | A rule must hold whenever the system exposes a completed change. Specify the boundary, units and rounding. For shared state, a check before a write can lose a race. | Two people try to reserve the final place at once. Once both transactions finish, at most one reservation is confirmed and capacity is never negative. |
| [Single source of truth](https://developer.android.com/topic/architecture/data-layer) | Two editable versions of the same fact can disagree. Assign one authority for each fact and define how derived views refresh. History can represent a different fact. | Change a catalogue price. New quotes use the new price after the stated refresh interval. Yesterday’s receipt still shows the price actually paid. |

## When choosing what to build

| Term | When it earns its place | What to ask an agent to show |
| --- | --- | --- |
| [Tracer bullet](https://media.pragprog.com/articles/other-published-articles/ArtInProgramming.pdf) | The risky part is whether several components work together. Build the smallest working path through those components and keep it as the starting point for later work. | Save one synthetic record through the actual form, API and store, then reload it. List any stubbed boundaries. A working form backed only by a stub leaves persistence unproven. |
| [Deep module](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign) | Callers have to understand internal steps, ordering or representation. Give them a small, coherent interface that hides those decisions. Several public methods can be appropriate. | Show a caller before and after. It can now fetch a report by ID without coordinating cache and storage itself. It can still tell an absent report from a storage failure. |
| [Seam](https://ptgmedia.pearsoncmg.com/images/9780131177055/samplepages/0131177052.pdf) | A test needs to control time, a service or another dependency with side effects. Put the choice of implementation where the consuming code can stay unchanged. | Run checkout against a fake gateway that declines the charge. Assert the order stays unpaid and no network call is possible. A separate contract check covers the real adapter. |
| [Guard clause](https://refactoring.com/catalog/replaceNestedConditionalWithGuardClauses.html) | Early handling of an invalid or special case makes the ordinary path easier to read. Preserve which error wins, cleanup and transaction semantics. | Give the handler two invalid fields at once. It returns the same documented error as before and writes nothing. A valid request still writes once. |

## When a change reaches users or another service

| Term | When it earns its place | What to ask an agent to show |
| --- | --- | --- |
| [Blast radius](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel10-bp03.html) | A failure could spread through a shared dependency. Estimate the users, data and operations affected. A one-line schema change can affect every tenant. | Trace who shares the changed table or queue. Exercise a failure in a synthetic tenant and check the neighbouring tenant still works before claiming isolation. |
| [Feature flag](https://martinfowler.com/articles/feature-toggles.html) | A staged release benefits from changing exposure independently of shipping code. Define the audience, fallback, owner and retirement condition for a temporary flag. | Test both settings and a missing flag value. Switch new requests back to the old path. Explain what happens to in-flight orders and data already written. |
| [Exponential backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) | A transient failure may clear. For operations safe to repeat, spread retries across clients, respect the service’s retry instructions and bound total time and attempts. Choose one layer to own retries. | With a fake clock and controlled randomness, return two temporary failures then success. Verify delay bounds, cancellation and the deadline. Permanent errors stop immediately. Five attempts is an example, not a default. |

## When choosing a test

| Term | When it earns its place | What to ask an agent to show |
| --- | --- | --- |
| [Golden test](https://jestjs.io/docs/snapshot-testing) | A reviewable, stable output is the contract. Save an independently checked example and control volatile fields. An existing output may contain a bug. | Remove a column from a synthetic export and see a readable diff. Review any baseline update. For varied model prose, test required facts or use a rubric unless exact text is the contract. |
| [Property-based test](https://hypothesis.readthedocs.io/en/latest/quickstart.html) | A rule holds over a broad domain. Generate relevant inputs, retain edge examples and replay a minimal failing case. Sample count alone says little. | For a sort, check that output is ordered and preserves every input value with its multiplicity. Sorting twice gives the same result even for a broken function that always returns an empty list. |

Source review, 5 December 2026. The links establish the concepts. The examples are proposed checks using synthetic data. None implies permission to call a live provider.
