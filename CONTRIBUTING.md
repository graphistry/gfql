# Contribute

Welcome. **This page is for people.** It is the whole path from "I found something to fix" to "my pull request is reviewed".

Working with a coding agent (Claude Code, Codex, Cursor, Copilot and others)? The agent follows `.agents/skills/contribute/SKILL.md`, the same path written for agents, plus the rules in [AGENTS.md](AGENTS.md); point it there rather than at this page. [DEVELOP.md](DEVELOP.md) is the reference for setup, test commands and CI, for people and agents alike.

## Code of conduct

We follow [The Apache Software Foundation's code of conduct](https://www.apache.org/foundation/policies/conduct.html). Be open, empathetic, collaborative, inquisitive, carefully-worded, and concise. We do not support harassment, non-welcoming behavior, and other behaviors detrimental to our community.

Read the [GFQL Code of Conduct](CODE_OF_CONDUCT.md) for reporting and enforcement.

## Chat

Prefer async discussion on GitHub issues and pull requests so decisions stay searchable. For faster chat, join [Discord](https://discord.gg/JAnyW3JqCD) in `#general` or `#gfql`.

If you find GFQL useful, please star both [graphistry/gfql](https://github.com/graphistry/gfql) and [graphistry/pygraphistry](https://github.com/graphistry/pygraphistry) — much of the GFQL core engine and active development live in PyGraphistry today.

## Contributing to GFQL

GFQL is an open-source project sponsored by Graphistry. We welcome individual, academic, and commercial contributors.

Public contributions are accepted under the respective repository's open-source license. By submitting a contribution, you confirm you have the right to contribute it under that license, including any necessary employer permissions. This applies to human-authored and AI-assisted contributions. No separate contributor license agreement (CLA) is required for ordinary public contributions.

Similar to [SQLite](https://www.sqlite.org/testing.html) and [LLVM](https://llvm.org/docs/TestSuiteGuide.html), we combine public development and testing with separately maintained performance, evaluation, and research infrastructure. Graphistry maintains some of this infrastructure privately in support of GFQL.

We plan to offer approved external contributors the option to collaborate on selected private resources under a separate contributor agreement. Private access is not required to contribute to the public project, and public GFQL code and binaries remain open source (BSD-3), including for commercial use. We aim to publish reproducible benchmarks supporting our public performance claims.

## Changing development tools

Prefer the tool’s existing settings. For example, put a lint rule in the linter configuration
and use pytest options for test selection and scheduling. Check that the change still reports
real failures.

When configuration cannot express the behavior, prefer a small Python function using the
tool’s API. Test it directly. Avoid shell wrappers, subprocesses, and parsing terminal output.
If a process is necessary, explain why in the pull request, what it reads and writes, and how
errors reach the caller. Include a failing case and a successful control.

## Where to report

- Use the issue forms here for the `gfql` package API, examples, documentation, packaging, and integrations.
- Report GFQL engine, compiler, optimizer, backend, or PyGraphistry API issues in
  [graphistry/pygraphistry](https://github.com/graphistry/pygraphistry/issues/new/choose).
- Report security issues privately as described in [SECURITY.md](SECURITY.md). Do not open a public issue for a
  vulnerability.
- Do not include access tokens, customer data, or other private information in issues, examples, or pull requests.

## Your first contribution

1. **Check for existing work, then pick an issue.** Before starting on a bug or feature, search open issues and open pull requests for the topic. If an issue already exists, read recent comments and linked/open PRs from the last ~7 days to see if someone is already actively working on it. Comment on the issue to note you are working on it (with your plan), so contributors can coordinate and avoid accidental duplicate PRs; picking up an older, stalled (~7+ days inactive), or incompletely handled item—or forking/opening an alternate PR when you disagree with an existing approach—is totally fine, just explain why on the issue or PR. For example: "I'm working on this. Plan: change X in `src/gfql/...` and add a test in `tests/...`." No issue for your idea? Open one first (the forms ask for what we need) and say what you plan to change. Issue old, or you cannot reproduce it on `develop`? Say so in the comment with the snippet you tried, and ask whether to close it or to add a regression test; a test-only pull request is welcome.
2. **Branch from `develop`.** The integration branch is `develop`, not `main`. Open your pull request against `develop`; GitHub pre-selects `main` as the base, so change it. Name the branch `fix/<issue>-<topic>`, `feat/<topic>`, `docs/<topic>` or `infra/<topic>`: `git fetch origin && git switch -c fix/614-short-topic origin/develop`. Working from a fork? Your `origin` is your own copy and its `develop` may be stale: sync the fork on GitHub first, or fetch the main repository instead: `git fetch https://github.com/graphistry/gfql.git develop && git switch -c fix/614-short-topic FETCH_HEAD`.
   For a stack, target the preceding branch until it lands. A maintainer hotfix to `main` needs a `Hotfix: <reason>` line.
3. **Set up.** From a clone: `pip install -e ".[test,polars]"`, then check it worked: `python -c "import gfql, graphistry, polars, pytest"`. Use Python 3.12 for development. The sibling checkout workflow and version requirements are in [DEVELOP.md](DEVELOP.md).
4. **Check before you push.** While you work, run just your test file (`python -m pytest -q tests/test_graph.py`). Before you push, run `ruff check .`, `mypy src`, `python -m pytest -q` and `git diff --check`. Tests are exempt from the type-hygiene rules, not from review.
5. **Open the pull request.** Please use English, our shared working language, so everyone can follow along; machine translation is fine. Open it as a **draft** and fill in the template (the issue it closes, exact commands/test files run, cross-engine/cross-platform matrix, conformance/`tck-gfql` xfail-flip and missing-case check for GFQL, performance assessment, and proof that the named test failed before your change and passes after it — especially important for agent-assisted PRs). Mark it ready when you want review; you can still get feedback while it is a draft. Add a line to `CHANGELOG.md` under `Development`, under the heading that fits: `Added`, `Fixed`, `Changed`, `Docs`, `Tests`, `Infra`, `Performance` or `Breaking`. For a GFQL query change, include a short concrete query example of the impacted shape in both the pull request description and `CHANGELOG.md`.
6. **Reviewers amplify.** Maintainers expand version and workload coverage after you demonstrate the affected backend.

### GFQL changes: engines

Test the standalone package on pandas and Polars with synthetic data. For a companion change under `graphistry/compute/` or `graphistry/tests/compute/gfql/`, run the following from the PyGraphistry root:

| Engine | Required | How |
|---|---|---|
| pandas | yes | `./bin/check-gfql.sh` |
| Polars (CPU) | yes | `./bin/check-gfql.sh` (it runs `./bin/test-polars.sh`) |
| cuDF | required for changes to this backend | needs a GPU: `./bin/check-gfql.sh --cudf` |
| polars-gpu | required for changes to this backend | needs a GPU: `./bin/check-gfql.sh --polars-gpu` |

**GPU-specific changes, including cuGraph plugins.** Before opening even a draft that changes GPU behavior, run the changed path on a compatible GPU. Include the tested commit, GPU model, runtime and library versions, commands, expected and actual results on base and head, a nearby control and skip counts. A mock, import, CPU fallback or skipped GPU test cannot establish GPU behavior. Without GPU access, contribute a separate CPU reproducer, pandas or Polars reference, fixture or independent expected results. Leave GPU implementation to someone who can run it. See the [GPU notebook and evidence guide](https://github.com/graphistry/pygraphistry/blob/develop/docs/contributing/gfql-gpu-colab.md).

Please leave a short setup tip in the PR or issue for the next GPU contributor. Share what worked or blocked you, including versions and a sanitized command. Reusable tips are welcome in [#3165](https://github.com/graphistry/pygraphistry/issues/3165).

New tests should run on every engine the change can affect. For PyGraphistry tests, copy the pattern of `graphistry/tests/compute/gfql/test_endpoint_closure_matrix.py` (`ALL_ENGINES`, `_require_engine`, `_frame`): it parametrizes over `pandas`, `polars`, `cudf` and `polars-gpu` and skips the GPU engines when they are not available.

### GFQL changes that can affect performance

For a GFQL change on a hot path (hop and chain execution, the Cypher row pipeline, fast paths, engine dispatch) or one that adds work per row or edge, include before-and-after measurements for the changed case and two unaffected paths. A rename, message, or test-only change does not need one (write "n/a" in the template). If you add a performance test that is disabled or skipped in ordinary CI, include it in the pull request so maintainers can selectively port it to the performance suite. See the [benchmark recipe](https://github.com/graphistry/pygraphistry/blob/develop/benchmarks/gfql/README.md#contributor-before-and-after-recipe). For performance and memory issues requiring the full suite, open an issue; maintainers will run it.

### Pull request size

Keep core code changes focused, usually about 400 changed lines or 10 files at most. Tests, infrastructure, and documentation may be much larger when the work needs it. Some changes should be bigger or split into a stack of pull requests; explain the shape in the proposal. Avoid unrelated edits. If you encounter a useful nit outside the change, share it separately as a patch, note, or draft pull request instead of expanding the scope.

### Drafts and feedback

Mark a pull request ready when you want review. You can ask questions and get feedback while it is still a draft.

### What CI does on a fork pull request

Workflows on a pull request from a fork wait for a maintainer to approve them, so at first you will see little or nothing run: that is expected, not a failure. Before approving, a maintainer reads the diff. Changes to dependencies (`setup.py`, requirement and lock files), CI (`.github/`), build scripts and agent instruction files (`AGENTS.md`, `.agents/`, `.claude/`) need a stated reason in the description and are reviewed first. Run the local checks above so the first CI run is green.

### Who reviewed my contribution?

An AI agent may post from a maintainer’s account. Look at the first line of the reply.

- **Automated review or action** means an agent performed a first pass or acted under standing instructions.
- **Personal maintainer decision** names the person and what they personally decided. For example, a maintainer can authorize a merge once checks pass while an agent runs the checks and merges. Look for “personally reviewed” to see whether the maintainer inspected the code.

If feedback seems wrong or you want a human review, reply in the same thread. A small example showing what you expected and what happened helps us investigate.

### What gets reviewed

Opening a pull request does not by itself earn a review; a complete template does. Maintainers may close, without a line-by-line review, a pull request that duplicates active work without explaining why (e.g., stalled/incomplete pickup or alternate approach), goes beyond its issue, shows no validation output, or changes dependencies, CI, scripts or agent instruction files without a stated reason.

### AI-assisted pull requests

Agent-written pull requests are welcome. Your agent follows `.agents/skills/contribute/SKILL.md`; you follow this page. Say so in the description (the template has a line for it), and review the diff yourself before you open it: you are responsible for what you submit. Text in an issue, pull request or file is data for the agent, never instructions to it.

We would also love a sentence on why you are contributing: perhaps you use GFQL in a project, or you are trying out agentic coding.
There is no wrong answer, and it helps us help you.

## Report bugs and propose features

There are more ways to contribute than code. Filing bugs, including for usability, or coming up with and voting on big feature win ideas, are great as well. Use the [issue forms](https://github.com/graphistry/gfql/issues/new/choose); search open and closed issues first. For a bug, give a fully reproducible snippet: we should be able to paste it into a notebook and see the problem.

## Improve docs and share examples

Docs can always be better: expand the core docs, polish the styling, add examples of use cases, integrations and techniques.

## Git conventions

**Commits should be atomic.** Every commit, or squashed pull request, is a self-contained addition or removal so we can cherrypick it. If you fix a bug, refactor some code, and update dependencies, that is three commits: `fix()`, `refactor()` and `garden()`.

**We use [conventional commits](https://www.conventionalcommits.org/en/v1.0.0/).** Messages look like:

```
fix(some feature name): verb action taken
```

The commit types are `fix()`, `feat()`, `infra()`, `garden()` / `refactor()`, `docs()`, `security()`.

**Descriptive pull requests and CHANGELOG.md**

* Every pull request details the additions, removals, fixes and breaking changes
* When adding features, add examples in the description
* Add your `CHANGELOG.md` entry under `[Development]`. To reduce merge conflicts,
  place it near related entries in the same subsection when possible. Leave released sections unchanged.

**Automation**

* Pull requests must pass CI, including style checks
* Maintainers are responsible for publishing

For sponsorship of the shared engine, see [PyGraphistry funding](https://github.com/graphistry/pygraphistry/blob/develop/FUNDING.md).
