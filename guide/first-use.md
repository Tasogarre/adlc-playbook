# Give your agent its first playbook task

Open the project you want to work on in your coding tool. Start a fresh chat after installation. Paste one prompt at a time into the chat. If you have only downloaded the playbook, tell your agent where the checkout is and ask it to read the named file under `skills/<skill name>/SKILL.md`. These prompts also work without installing the skills globally.

## Check the installation

```text
Find the adlc-project-audit skill. Tell me the path you loaded and name the two specialist reviews it includes. Stop after this check. Do not edit files or start an audit yet.
```

The path should be in the checkout you installed or a skill link pointing there. The two reviews cover written project instructions and tests and CI. If the tool cannot find the skill, give it the checkout path and open the file directly.

## Start here for an existing project

```text
Use adlc-project-audit on the project open in this chat. Start read-only. Include both the written instructions and the tests and CI. Give me the three most useful findings in plain English. For each, show the evidence, what I should approve, and how I would know a fix worked. Do not edit files or start hosted jobs.
```

## Set up a new project

```text
Use adlc-project-setup for the project open in this chat. Help me choose the first thing a user should be able to do, a quick local check and a check before release. Show the setup changes you recommend and why. Start with a plan. Leave existing files, accounts and settings unchanged.
```

## Review written rules in Normal mode

```text
Use adlc-instruction-audit in Normal mode. Sample our most important written rules. Show one rule our software already checks, one worth automating and one a person still needs to decide, where the evidence supports each. Quote the wording you would keep. Leave everything untouched.
```

## Test one promise in Intense mode

Replace the bracketed phrase with one promise that matters to your users.

```text
Use adlc-instruction-audit in Intense mode for [our promise that exporting preserves every saved item]. Trace each rule in that area to its check. If safe, try a deliberately broken example in a disposable copy. Show what the checks caught or missed, what you would approve, and the wording to keep. Do not change the project or contact live services.
```

## Find wasted GitHub Actions minutes

```text
Use test-ci-optimiser. Follow one recent change from local checks through review, merge and release using available records. Show where we paid to prove the same thing twice, what could safely run locally, and what GitHub must still verify. Separate measured usage from estimates. Give me one recommendation. Do not start CI, change workflows or spend money.
```

## Act on an approved finding

Once you have picked a recommendation, replace the bracketed text with that one finding.

```text
Implement only [the finding I approve] in this project. Preserve other work and approval rules. Run the relevant safe local check and show what changed, what passed, what is still unverified and how to undo it. Stop before publishing, deploying or spending money.
```
