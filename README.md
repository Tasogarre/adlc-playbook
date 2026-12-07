# ADLC Playbook

Build software with coding agents while keeping control of what changes, what it costs and what goes live. This playbook is written for one person who may start a feature in Codex, review it in Claude Code and finish it in another tool.

| Where are you starting? | What to open |
| --- | --- |
| I have an idea for a project. | [Set up a project](skills/adlc-project-setup/SKILL.md) to define one useful first feature and how you will check it. |
| I already have working software. | [Audit a project](skills/adlc-project-audit/SKILL.md) to see what works, what could go wrong and what to fix first. |
| My agents or builds are using too much of my plan. | [Review tests and CI](skills/test-ci-optimiser/SKILL.md) to find repeated checks and what each one costs. |
| Instructions keep repeating or disagreeing. | [Review project instructions](skills/adlc-instruction-audit/SKILL.md) for a recommendation that leaves your files intact. |

## Install and run your first audit

Install the playbook once with the tool you use. You can then call its skills in any project. No checkout or project-folder setup is required.

**Codex** — run these commands in Terminal.

```sh
codex plugin marketplace add Tasogarre/adlc-playbook
codex plugin add adlc-playbook@adlc-playbook
```

**Claude Code** — enter each command in Claude Code.

```text
/plugin marketplace add https://github.com/Tasogarre/adlc-playbook
/plugin install adlc-playbook@adlc-playbook
```

After installation, Claude Code also accepts `/adlc-playbook:adlc-project-audit` to start a project review.

**Prefer to ask your agent?**

```text
Use https://github.com/Tasogarre/adlc-playbook as the plugin marketplace and install the ADLC Playbook from it with this tool’s plugin manager. Use my current tool profile. Leave my project files and existing skills untouched. Confirm the project audit skill is available.
```

**First run.** Open a fresh chat in the project you want reviewed, then paste this request.

```text
Use the ADLC project audit on this project. Review the written instructions, tests and CI. Leave everything unchanged. Show the most important finding, the evidence and the smallest fix worth approving.
```

[More prompts for setup, Normal and Intense audits, CI costs and acting on a finding](guide/first-use.md).

## Where the GitHub minutes go

[Spend fewer GitHub Actions minutes](guide/ci-usage.md) walks through duplicate runs, documentation changes, optional reviews, repeated setup and checks that already passed before merge. It also explains when GitHub can trust a signed local result and what still needs to run on GitHub.

## What a project audit includes

A full [project audit](skills/adlc-project-audit/SKILL.md) reviews the project from setup through release and recovery. It includes **both** the [instruction audit](skills/adlc-instruction-audit/SKILL.md) and the [test and CI review](skills/test-ci-optimiser/SKILL.md). It examines existing checks and results without starting builds, spending money or editing the project.

## When to use Normal or Intense

**Start with Normal** for a first review, routine housekeeping or instructions that repeat or disagree. It samples important rules, follows them to the checks that run and recommends what to keep or automate. Stop there if you have enough evidence to decide.

**Choose [Intense](skills/adlc-instruction-audit/intense.md)** when a specific promise matters to users and you still doubt its protection. Name one area, such as an export. Ask the reviewer to examine each rule there and try a deliberately broken example in a disposable copy. A useful result tells you which mistake the current checks missed, which change is worth approving and what wording still matters.

Both modes leave the project untouched. Any implementation or deletion is a separate decision. For test coverage, speed or cost alone, ask for the [test and CI review](skills/test-ci-optimiser/SKILL.md).

[Try the fictional reading-list example](skills/adlc-instruction-audit/examples/reading-list-export.md) to see why a passing export test can still miss a book.

## Inside the guide

[How to deliver a change](guide/delivery.md) covers the twelve engineering principles behind the playbook. [Working with agents](guide/working-with-agents.md) covers Codex, Claude Code, model choice and usage in GitHub Actions, Vercel and Supabase. [Project workflows](guide/project-workflows.md) takes you from setup through verification, release and recovery. [Twelve engineering terms](guide/patterns.md) explains choices such as safe retries and testing a rule across many inputs. Read the section that fits your next decision.

[MIT licence](LICENSE)
