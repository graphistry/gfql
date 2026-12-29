---
name: gfql-release
description: Prepare, check or recover a paired GFQL and PyGraphistry release. Use for version pairing, promotion evidence and partial publication, not routine package development.
---

# Check a paired release

Start with the [plan](../plan/SKILL.md) and [maintainer rules](../../../MAINTAINERS.md).
Use the [PyGraphistry release flow](https://github.com/graphistry/pygraphistry/blob/3788aea923973c8b41eda48c7340fbbe46cce9ec/DEVELOP.md#release-and-hotfix-branch-flow)
for branch handling. Inspect the [current publisher](https://github.com/graphistry/pygraphistry/blob/develop/.github/workflows/publish-pypi.yml)
at the proposed engine revision before relying on a trigger. A PyGraphistry tag
can publish `graphistry`. The GFQL CI workflow does not publish `gfql`.

## Readiness

1. Record the intended version, both repositories' exact revisions, checks,
   changelog entries and authorized actions. Verify the stable branch is an
   ancestor of the tested integration revision in each repository. Stop on drift.
2. Check the wheel and source distribution for each project before either upload.
   Record filenames and SHA-256 digests. Verify metadata, version, license,
   GFQL typing marker and exact base and Polars dependency pins. Reconcile the
   GFQL source distribution's VERSION with the wheel. Reject a mismatch.
3. In clean environments outside the source trees, test the exact wheel pair
   with pandas and with Polars. Verify import origins, versions, `pip check`
   and the [examples](../../../examples/). Record versions and skips. Verify the
   source builds separately. Metadata checks alone cannot establish this.
4. Verify release tag restrictions, project ownership, trusted publisher bindings
   and environment reviewers for each destination. Report missing setup as a
   blocker. Record which checks are proposed and which actually ran.

## Authorized release or recovery

Branch promotion, tagging, uploads and settings each need applicable authority.
Use the [upstream publication guide](https://github.com/graphistry/pygraphistry/blob/3788aea923973c8b41eda48c7340fbbe46cce9ec/DEVELOP.md#publish-merge-tag--upload)
for the engine. Inspect the workflow after a tag push. A waiting `pypi-release`
job needs an eligible maintainer to select **Review deployments**.

Check TestPyPI before PyPI. Compare every published file against the approved
manifest for that index. If only one project published, freeze the original
files. Recheck public metadata after propagation. Resume only the missing
upload with verified bytes and explicit authority. Never rebuild under an
already published filename or repeat a successful upload. Stop on digest
conflict, missing evidence or a changed version.

Report both index states, workflow links, approved hashes, remaining gaps,
GitHub releases and Read the Docs versions. Keep partial releases open in the
plan until both distributions and their evidence are accounted for.
