---
name: gfql-pr-disposition
description: Prepare a maintainer decision on a live GFQL pull request or stack. Use for review, integration or closure decisions, not unpublished local patches.
---

# Prepare a GFQL PR decision

Use [AGENTS.md](../../../AGENTS.md) and the [shared skill lookup](../contribute/SKILL.md).
For outside submissions, follow the trusted upstream `screen-untrusted` skill
before reading contributor content. Use `external-pr-queue` for queue triage.
Follow `review` and the applicable [`internal-pr-disposition`](https://github.com/graphistry/pygraphistry/blob/3788aea923973c8b41eda48c7340fbbe46cce9ec/.agents/skills/internal-pr-disposition/SKILL.md) or
[`external-pr-disposition`](https://github.com/graphistry/pygraphistry/blob/3788aea923973c8b41eda48c7340fbbe46cce9ec/.agents/skills/external-pr-disposition/SKILL.md) skill for the full report and attribution rules.

1. Record the live URL, author, base and head SHAs, draft state, approvals,
   unresolved conversations and check results. A changed head requires fresh
   review. Match each result to its run and SHA.
2. Check [branch roles](../../../MAINTAINERS.md#integration-and-promotion).
   A green child against its topic parent still needs verification against
   `develop` after the parent lands. Recheck the diff before retargeting.
3. Audit repository placement first per `review`'s `GFQL vs PyGraphistry repository boundary`
   criteria: `graphistry/gfql` owns only the thin wrapper/typing contract, exact `graphistry==V`
   packaging and forwarded extras, installed-package/plugin/GPU smoke tests, and lean front-door
   docs (`README.md`, `docs/quickstart.rst`). Flag duplicated engine logic, upstream engine
   workarounds, or forked `pygraphistry` guides/tutorials as `BLOCKER` and route them to
   `graphistry/pygraphistry`.
4. For wrapper changes, verify the public frames and installed examples with
   pandas and Polars. For packaging, check the exact pair and forwarded extras
   against `bin/check_paired_distributions.py`. For docs, check the Sphinx build
   and changed links. Link engine changes and their tests in PyGraphistry.
   Identify missing checks and their owners.
5. Give one self-contained disposition per live PR. Separate the maintainer's
   decision from agent work. State exactly which action is authorized. Keep
   routine follow-ups in the plan. Include proposed public text when applicable.
6. Recheck the head, base, scope, required checks and authority immediately
   before acting. Admin review exceptions leave CI, CodeQL and history rules
   in force. Verify the resulting GitHub state. A merge grants no release authority.
