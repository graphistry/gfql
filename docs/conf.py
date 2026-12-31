"""Use the PyGraphistry GFQL subtree as this site's Sphinx root."""
import html
import json
import os
import re
import sys
from pathlib import Path

from docutils import nodes

sys.path.insert(0, str(Path(__file__).resolve().parent / "_ext"))

project = "GFQL"
copyright = "2026, Graphistry, Inc."
author = "Graphistry, Inc."
root_doc = "gfql/index"
extensions = ["myst_parser", "nbsphinx", "sphinx_copybutton", "sphinx.ext.graphviz", "gfql_bench"]
nbsphinx_execute = "never"
graphviz_output_format = "svg"
pygments_style = "sphinx"

html_theme = "sphinx_book_theme"
html_title = "GFQL Documentation"
html_short_title = "GFQL"
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL") or "https://docs.gfql.org/en/latest/"
html_logo = "graphistry_banner_transparent_colored.png"
html_favicon = "static/favicon.ico"
html_static_path = ["static"]
html_show_sphinx = False
html_theme_options = {
    "repository_url": "https://github.com/graphistry/gfql",
    "use_repository_button": True,
    "logo": {
        "alt_text": "Graphistry, Inc.",
    },
}

_OG_DESCRIPTION = "Embeddable Graph dataFrame Query Language for pandas, Polars, and cuDF."
_OG_IMAGE_PATH = "_images/gfql-mascot.png"

ENGINE = "https://pygraphistry.readthedocs.io/en/latest/"
LABELS = {
    "10min-pygraphistry": ("10min", "10 Minutes to PyGraphistry"),
    "10min-viz": ("visualization/10min", "Visualization quickstart"),
    "community": ("community", "Community"),
    "graphblas": ("api/plugins/compute/graphblas", "GraphBLAS"),
    "rapids-version-support": ("install/extended", "RAPIDS version support"),
}

_JSON_FENCE_RE = re.compile(r"```json\n(.*?)```", re.DOTALL)


def _is_valid_json(snippet: str) -> bool:
    try:
        json.loads(snippet)
    except ValueError:
        return False
    return True


def external_reference(app, env, node, content):
    """Keep links outside the GFQL tree on their original site."""
    target = node["reftarget"]
    if node["reftype"] == "ref" and target in LABELS:
        path, title = LABELS[target]
        url = f"{ENGINE}{path}.html#{target}"
    elif node["reftype"] == "doc" and target.startswith(
        ("/api/", "../api/", "../install/", "/visualization/", "../demos/", "/CONTRIBUTING")
    ):
        path = target.removeprefix("../").lstrip("/")
        title = path.removesuffix("/index").replace("_", " ")
        url = f"{ENGINE}{path}.html"
    else:
        return None
    link = nodes.reference("", "", refuri=url)
    link += content if node["refexplicit"] else nodes.Text(title)
    return link


def adapt_shared_pages(app, docname, source):
    if docname == "gfql/datetime_filtering":
        for page in ("chain", "predicates"):
            source[0] = source[0].replace(f"](../api/gfql/{page}.rst)", f"]({ENGINE}api/gfql/{page}.html)")
    if docname == "gfql/spec/llm_guide":
        # Pseudo-JSON schema sketches fail strict Pygments JSON lexing; keep valid JSON blocks intact.
        source[0] = _JSON_FENCE_RE.sub(
            lambda m: m.group(0) if _is_valid_json(m.group(1)) else f"```text\n{m.group(1)}```",
            source[0],
        )
    if docname == root_doc:
        title, text = source[0].split("\n\n", 1)
        star_note = ""
        if "github.com/graphistry/gfql" not in source[0]:
            star_note = (
                "\nIf GFQL helps your work, star both "
                "`graphistry/gfql <https://github.com/graphistry/gfql>`_ and "
                "`graphistry/pygraphistry <https://github.com/graphistry/pygraphistry>`_, "
                "where much of the GFQL core engine and active development live today.\n"
            )
        source[0] = title + """

.. image:: _static/gfql-mascot.png
   :alt: GFQL mascot
   :width: 200px
   :align: center

.. toctree::
   :maxdepth: 1
   :caption: Python package

   Standalone quickstart </quickstart>
   hop_bounds
""" + star_note + "\n" + text


def add_opengraph_meta(app, pagename, templatename, context, doctree):
    title = context.get("title") or html_title
    base = html_baseurl.rstrip("/")
    url = f"{base}/" if pagename == "index" else f"{base}/{pagename}.html"
    image_url = f"{base}/{_OG_IMAGE_PATH}"
    og_tags = (
        f'<meta property="og:title" content="{html.escape(str(title), quote=True)}" />\n'
        '<meta property="og:type" content="website" />\n'
        f'<meta property="og:url" content="{html.escape(url, quote=True)}" />\n'
        f'<meta property="og:site_name" content="{html.escape(html_title, quote=True)}" />\n'
        f'<meta property="og:description" content="{html.escape(_OG_DESCRIPTION, quote=True)}" />\n'
        f'<meta property="og:image" content="{html.escape(image_url, quote=True)}" />\n'
        '<meta name="twitter:card" content="summary" />\n'
    )
    context["metatags"] = context.get("metatags", "") + og_tags


def add_plausible(app, pagename, templatename, context, doctree):
    # The root page immediately redirects to gfql/index. Count only the destination.
    if pagename == "index":
        return
    app.add_js_file("https://plausible.io/js/pa-q8O0b1uKrB8ZWsYiRoW1d.js", loading_method="async")
    app.add_js_file(None, body="""
        window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
        plausible.init()
    """)


def setup(app):
    if os.environ.get("READTHEDOCS") == "True" and os.environ.get("READTHEDOCS_VERSION_TYPE") in {"branch", "tag"}:
        app.connect("html-page-context", add_plausible)
    app.connect("source-read", adapt_shared_pages)
    app.connect("missing-reference", external_reference)
    app.connect("html-page-context", add_opengraph_meta)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
