# Work across coding tools without paying twice

Give the agent one user outcome, a boundary and a way to check the result. For example, “An exported booking list includes cancelled bookings once each. Use synthetic data, keep the existing column order and show the test that catches a duplicate.” That is enough to start. Load more context when a decision calls for it.

## Moving between tools

| Tool | How to start | What to verify |
| --- | --- | --- |
| [OpenAI Codex](https://developers.openai.com/codex/guides/agents-md/) | Keep shared project instructions in `AGENTS.md`. Use a small skill for a repeatable workflow. | Check the effective project root, overrides, instruction budget and available skills in a fresh session. Instructions above an independent Git root may need an explicit pointer. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Follow the installed version’s instruction settings. When both tools should see identical rules, point project `CLAUDE.md` at `AGENTS.md` or import it into existing Claude instructions. | Use `/memory` to see the files loaded. Preserve existing imports. Confirm the intended skill is available in the new session. |
| [OpenClaw](https://docs.openclaw.ai/concepts/context) or another host | Give it a path to the project instructions and the relevant guide. Use its own supported instruction and permission mechanisms. | Check the selected workspace, visible tools and effective context. If the host cannot discover skills, the Markdown workflows also work as manual instructions. |

A project handoff should fit in a few lines. Give the next agent the revision, changed paths, approved scope, result of the last check and the remaining decision. Keep credentials and private transcripts out of handoffs.

## Choose an agent for the work

One agent can usually own a small change through verification. When a second agent can answer an independent question, give it the smallest useful brief. For parallel implementation, give each writer a disjoint area, an isolated checkout and one integration owner. A fresh conversation and a separate working directory solve different problems. Shared files, databases or release jobs may still require serial work.

Keep a capable owner for decisions and final review. A lower-cost model earns a role when its work can be checked cheaply and that saving survives briefing, retries, integration and repair. Reuse a warm session for related work. Give a new agent only the history it needs. Confirm its tests exercise the change before accepting the result.

On 5 December 2026 the relevant provider guidance included [OpenAI GPT-6.2](https://developers.openai.com/api/docs/guides/latest-model) and [Anthropic’s Fable and Mythos 5.2 release](https://www.anthropic.com/claude-fable-and-mythos-5-2). For a Claude Code team comparing cost tiers, the same [model catalogue](https://www.anthropic.com/system-cards) also lists Opus, Sonnet and Haiku 5.5. Availability, permissions and effort settings vary by account and host. A release announcement does not establish which model your session actually served. Use the local selector and any available response receipt. [Anthropic’s effort guide](https://platform.claude.com/docs/en/build-with-claude/effort) describes a behavioural control. Turning it up cannot verify that a test ran.

To compare routes, give each the same representative task, starting revision and acceptance checks. Record pass or failure, elapsed time, observed usage, retries and review effort. For a subscription, record the quota unit the service actually exposes. Mark it unknown if the service hides it. Do not equate API list prices with subscription charges. Recheck when the model, contract or task mix changes.

## Spend less on verification

Start with the last successful delivery. List each event that caused a check, preview or database to exist. Keep the checks that prove different things. A local test can prove application behaviour while a hosted check proves the deployed configuration.

| Service | Check the actual meter | First place to look |
| --- | --- | --- |
| [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) | Account plan, shared compute allowance, runner SKU, job rounding and storage. | Look for push and pull-request jobs proving the same revision. Cancel superseded branch runs where safe. Preserve required merge and release checks. |
| [Vercel builds](https://vercel.com/docs/builds) | Deployment count, concurrent slots, build usage and runtime resources on the project’s plan. | An ignored build can still count as a deployment and occupy a slot. Where supported, skip an unaffected project before allocation. Keep a real preview when deployment behaviour is what needs testing. |
| [Supabase billing](https://supabase.com/docs/guides/platform/billing-on-supabase) | Organisation allowance, project compute, branch lifetime, storage and egress. | Use local synthetic fixtures for repeatable checks. Give each authorised preview database an owner and an expiry. Check [Spend Cap exclusions](https://supabase.com/docs/guides/platform/cost-control) before assuming a ceiling. |

Record the before and after on comparable changes. Count a saving only when the expensive job actually stopped running and the required evidence still exists. Keep a documented fallback when local evidence is missing. None of these services is required to use the playbook.
