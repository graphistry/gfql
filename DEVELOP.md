# Developing GFQL

Start with one checkout. The `gfql` package installs the matching `graphistry`
distribution from [PyGraphistry](https://github.com/graphistry/pygraphistry).
You only need a second checkout to change or debug the engine.

## Where a query runs

[Graph](src/gfql/graph.py) validates dataframe and column bindings.
[The native adapter](src/gfql/_native.py) builds an isolated PyGraphistry graph
and delegates `gfql()` and `get_degrees()` to it. The wrapper exposes the result
through `.nodes` and `.edges`. These frames are borrowed. Copy a frame before
editing it if another caller needs the original.

`Graph.from_graphistry(g).to_graphistry()` returns the same object as `g`.
The [chain constructors](src/gfql/__init__.py) also retain their upstream identity.
For a wrong query result, try the same query and options on
`graph.to_graphistry().gfql(...)` with the same input and engine.

| If the change concerns | Start here |
| --- | --- |
| Public bindings, exports, typing or wrapper-only behavior | [GFQL source](src/gfql/) and [wrapper tests](tests/test_graph.py) |
| Installation, version pairing or extras | [Build metadata](_build_version.py), [setup](setup.py) and [packaging tests](tests/test_packaging.py) |
| Examples or standalone docs | [Examples](examples/), [example tests](tests/test_examples.py) and [quickstart](https://docs.gfql.org/en/latest/gfql/quickstart.html) |
| Query semantics, Cypher parsing, optimization, backend execution or algorithms | [PyGraphistry compute](https://github.com/graphistry/pygraphistry/tree/develop/graphistry/compute) and [architecture](https://github.com/graphistry/pygraphistry/blob/develop/ARCHITECTURE.md) |

Keep compiler and backend fixes upstream. If a fix changes the public wrapper
contract too, link the two PRs and add a small public regression case here.

## Run a local checkout

Use Python 3.12 for development. From the GFQL root on Linux or macOS, run the following commands.

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test,polars]'
python -m pip check
python -m pytest -q tests/test_graph.py
python -I examples/quickstart.py
python -I examples/quickstart_polars.py
```

If `python3.12 -m venv .venv` fails on Debian/Ubuntu because `ensurepip` is missing, either install
`python3.12-venv` or create the environment with `uv` (`--clear` removes any partial `.venv`):

```bash
uv venv --clear .venv --python 3.12
uv pip install --python .venv/bin/python -e '.[test,polars]'
```

On Windows, create the environment with `py -3.12 -m venv .venv` and activate it
with `.\.venv\Scripts\Activate.ps1` in PowerShell. The remaining Python commands work
in that shell. Both examples run locally without credentials. Expect targets
`b` and `c`, with degree 2 for `a` and 1 each for `b` and `c`. In Graphistry
0.63.3 the Polars example returns pandas nodes for degrees.

Before pushing, run these checks from the same environment (using `python -m` avoids stale global launchers on `PATH`):

```bash
python -m ruff check .
python -m mypy src
python -m pytest -q
git diff --check
```

`tests/test_graph.py` exercises pandas, eager Polars, and `polars.LazyFrame` on CPU. Opt-in GPU tests (`cuDF` and `polars-gpu`) are deselected by default and run explicitly on CUDA hardware with:

```bash
python -m pytest -q -m gpu tests/test_gpu.py
```

For the docs build, use Python 3.12, Bash, Pandoc and Graphviz on Linux.
The build reads the GFQL guides and notebooks from a pinned PyGraphistry
revision. Set `PYGRAPHISTRY_ROOT` to a local clone with that commit to skip
the fetch. Edit the shared guides, including
`docs/source/gfql/quickstart.rst`, in PyGraphistry. Update the revision in
`docs/prepare.sh` to publish those changes here. Keep `docs/quickstart.rst`
as a redirect for older links. Generated files under `build/` are disposable.

```bash
uv pip install --python .venv/bin/python --require-hashes -r requirements/rtd-py3.12.lock
bash docs/prepare.sh
python -m sphinx -W -b html build/source build/html
```

CI and Read the Docs install `uv` from the hashed `requirements/uv.lock` bootstrap and enforce a 6-day dependency cooldown (`UV_EXCLUDE_NEWER: "6 days"` and `[tool.uv] exclude-newer = "6 days"`, exempting the paired `graphistry` release). After changing `docs/requirements.txt` or `requirements/zizmor.in`, regenerate and commit the hashed lockfiles with:

```bash
./bin/generate-lockfiles.sh
```

Open `build/html/index.html`. The notebooks render without executing cells.

The [CI workflow](.github/workflows/ci.yml) tests a built wheel on Python 3.8
with pandas. The source build and Polars extra require Python 3.9 or newer.

## Test an engine change in a sibling checkout

Use a fresh environment for this comparison. Start with the GFQL checkout as
your working directory and PyGraphistry at `../pygraphistry`. Check the engine
branch and record both commits before comparing results.

```bash
git rev-parse HEAD
git -C ../pygraphistry rev-parse HEAD
python3.12 -m venv .venv-pair
. .venv-pair/bin/activate
python -m pip install -e '../pygraphistry[polars]'
engine_version=$(python -c 'from importlib.metadata import version; print(version("graphistry"))')
GFQL_RELEASE_VERSION="$engine_version" python -m pip install -e '.[test,polars]'
python -m pip check
python -I - <<'PY'
from importlib.metadata import version
from pathlib import Path
import gfql
import graphistry

assert version("gfql") == version("graphistry")
for module, root in [(gfql, Path("src")), (graphistry, Path("../pygraphistry"))]:
    path = Path(module.__file__).resolve()
    print(module.__name__, version(module.__name__), path)
    assert path.is_relative_to(root.resolve())
PY
python -m pytest -q tests/test_graph.py tests/test_examples.py
```

The build reads [VERSION](VERSION) unless the install command supplies
`GFQL_RELEASE_VERSION`. The override sets the local distribution version and
both exact dependency pins. Keep it scoped to the install. Reinstall both projects
after changing the engine revision. If an import points outside either checkout,
stop and recreate the environment. Run packaging tests against the original
baseline too. A paired editable install cannot prove the release wheels work.

## Send changes for review

Follow [CONTRIBUTING.md](CONTRIBUTING.md) for draft PRs to `develop`.
PyGraphistry has its own [development workflow](https://github.com/graphistry/pygraphistry/blob/develop/DEVELOP.md).
Its stable branch is `master`. GFQL uses `main`. See [MAINTAINERS.md](MAINTAINERS.md)
for promotion and the [release checklist](.agents/skills/gfql-release/SKILL.md)
for package verification.
