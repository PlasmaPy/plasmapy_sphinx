"""Tests that the extensions can be used in parallel builds."""

import pytest
from sphinx.cmd.build import main as sphinx_build

NAMES = "abcdefghijkl"  # Sphinx reads in parallel only if there are more than 5 pages

PAGE = """
Page {this}
=======

.. confval:: option_{this}

   A configuration value.

.. event:: event-{this} (app)

   An event.

See :confval:`option_{other}` and :event:`event-{other}`.
"""


def build_in_parallel(tmp_path, conf, pages):
    """Build documentation in parallel, and return the output directory."""
    source = tmp_path / "source"
    output = tmp_path / "output"
    source.mkdir()
    (source / "conf.py").write_text(conf, encoding="utf-8")
    toctree = "".join(f"   {name}\n" for name in pages)
    (source / "index.rst").write_text(
        f"Index\n=====\n\n.. toctree::\n\n{toctree}", encoding="utf-8"
    )
    for name, text in pages.items():
        (source / f"{name}.rst").write_text(text, encoding="utf-8")
    # Sphinx warns if an extension does not declare that it is parallel safe
    arguments = ["-W", "-j", "2", "-b", "html", str(source), str(output)]
    assert sphinx_build(arguments) == 0
    return output


@pytest.mark.parametrize(
    "extension",
    [
        "plasmapy_sphinx.ext.autodoc",
        "plasmapy_sphinx.ext.automodsumm",
        "plasmapy_sphinx.ext.css",
        "plasmapy_sphinx.ext.directives",
        "plasmapy_sphinx.ext.quantity",
        "plasmapy_sphinx.theme",
    ],
)
def test_extension_is_parallel_safe(tmp_path, extension):
    pages = {f"page{name}": f"Page {name}\n=======\n" for name in NAMES}
    build_in_parallel(tmp_path, f"extensions = [{extension!r}]", pages)


def test_directives_and_theme_in_parallel(tmp_path):
    """Test references between pages that are read by different processes."""
    conf = (
        'extensions = ["plasmapy_sphinx.ext.directives", "plasmapy_sphinx.theme"]\n'
        'html_theme = "plasmapy_theme"\n'
    )
    others = dict(zip(NAMES, reversed(NAMES), strict=True))
    pages = {
        f"page{this}": PAGE.format(this=this, other=other)
        for this, other in others.items()
    }
    output = build_in_parallel(tmp_path, conf, pages)

    for this, other in others.items():
        html = (output / f"page{this}.html").read_text(encoding="utf-8")
        assert f'href="page{other}.html#confval-option_{other}"' in html
        assert f'href="page{other}.html#event-event-{other}"' in html
        assert "css/plasmapy.css" in html
