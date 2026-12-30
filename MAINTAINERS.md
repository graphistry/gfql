# Maintainer Checklist

## Triage and routing

- Route `gfql` package API, examples, packaging, and integration issues here.
- Route GFQL engine, compiler, optimizer, backend, and PyGraphistry issues to `graphistry/pygraphistry`.
- Keep vulnerability reports private and follow [SECURITY.md](SECURITY.md).
- Do not ask for credentials, private datasets, or customer identifiers.

## Review

- Review the public API surface for typing, composition, and accidental exposure of PyGraphistry server or
  visualization methods.
- Verify `graphistry==V`, `polars` extra `graphistry[polars]==V`, the single release input, and no runtime import for
  build metadata.
- Require Pandas and Polars evidence for query changes, including nulls, empty results, parameter binding, errors, and
  no in-place mutation.
- Require the exact commands and results in the pull request. Distinguish local static checks from built or installed
  package evidence.
- Check examples, docs, `LICENSE`, and `py.typed` when packaging or API details change.

## Repository settings

Repository settings are a separate maintainer action. Before enabling required checks:

- Set the default GitHub Actions token to read-only and allowlist selected actions.
- Require full commit SHA pins for third-party actions.
- Keep secrets out of untrusted pull request workflows and avoid privileged fork triggers.
- Use one no-conflict CodeQL configuration for Python and Actions when CodeQL is enabled.
- Require pull requests for `develop` and `main` and prevent force pushes and deletion. Protect release tags before publishing.
- Review workflow runs from all external contributors before approving them.
- Require CI checks only after a successful baseline on the target branch, and verify the aggregate required check does not lock out
  contributors.
- Record previous settings and restore them individually if a setting causes a lockout.

## Releases

- Pair the release version `V` with `graphistry==V` and test the installed wheel and sdist metadata, license, typing,
  `pip check`, and imports with and without Polars.
- Publish from immutable reviewed artifacts. TestPyPI verification precedes PyPI publication.
- Trusted-publisher setup, package registration, and publication require explicit maintainer approval.

## Integration and promotion

- Integrate ordinary PRs into `develop` with merge commits. For a stack, recheck the
  next PR's base, diff and checks after its parent lands.
- Require one approval. A sole maintainer may use the admin review exception on a
  PR after reviewing the exact diff and recording the decision. CI and history
  protections apply independently.
- Promote only the tested `develop` SHA by a maintainer fast-forward to `main`.
  Confirm that `main` is an ancestor first. Stop on divergence or missing checks.
  Never force-push. Promotion does not authorize package publication.
- For urgent fixes, use a maintainer PR to `main` with a `Hotfix: <reason>` line.
  Immediately open a forwarding PR from a dedicated branch at the merged SHA to
  `develop` and any active stabilization branch. Preserve ancestry with merge commits.

## Maintainer workflows

- [PR review and disposition](.agents/skills/gfql-pr-disposition/SKILL.md)
  applies PyGraphistry's decision process to GFQL stacks.
- [Paired release checks](.agents/skills/gfql-release/SKILL.md)
  cover both distributions and recovery if only one publishes.
- [DEVELOP.md](DEVELOP.md) explains which repository owns a change.
