#!/usr/bin/env bash
# From the GFQL root, optionally set PYGRAPHISTRY_ROOT to a local clone.
set -euo pipefail
rev=640f8a8eadf9eb1e08989c68e26289e662013fb9
mkdir -p build
if [[ -z "${PYGRAPHISTRY_ROOT:-}" ]]; then
  PYGRAPHISTRY_ROOT=build/pygraphistry.git
  git init --bare -q "$PYGRAPHISTRY_ROOT"
  git -C "$PYGRAPHISTRY_ROOT" config remote.origin.url https://github.com/graphistry/pygraphistry.git
  git -C "$PYGRAPHISTRY_ROOT" fetch --depth=1 --filter=blob:none origin "$rev"
fi

# Keep upstream paths intact for Sphinx roles, notebook links and benchmark data.
stage=$(mktemp -d build/docs.XXXXXXXX)
git -C "$PYGRAPHISTRY_ROOT" archive "$rev:docs/source" \
  gfql static/gfql _ext _data | tar -x -C "$stage"
cp docs/{conf.py,index.rst,quickstart.rst} "$stage/"
cp -r examples "$stage/"
ln -sfnT "$(basename "$stage")" build/source
