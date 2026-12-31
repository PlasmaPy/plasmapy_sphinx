"""Tests of `plasmapy_sphinx.directives.event`."""

import pytest
from sphinx import addnodes
from sphinx.cmd.build import main as sphinx_build

from plasmapy_sphinx.directives.event import parse_event


@pytest.mark.parametrize(
    ("signature", "name", "parameters"),
    [
        ("builder-inited (app)", "builder-inited", ["app"]),
        ("event_name(app, env)", "event_name", ["app", "env"]),
        ("event-0 (app)", "event-0", ["app"]),
        ("html5-page2-context(app)", "html5-page2-context", ["app"]),
        ("2nd-event (app)", "2nd-event", ["app"]),
        ("event-0", "event-0", []),
    ],
)
def test_parse_event(signature, name, parameters):
    node = addnodes.desc_signature()
    assert parse_event(None, signature, node) == name
    assert [n.astext() for n in node.findall(addnodes.desc_name)] == [name]
    assert [n.astext() for n in node.findall(addnodes.desc_parameter)] == parameters


def test_reference_to_event_with_digits(tmp_path):
    source = tmp_path / "source"
    output = tmp_path / "output"
    source.mkdir()
    (source / "conf.py").write_text(
        'extensions = ["plasmapy_sphinx.directives.event"]', encoding="utf-8"
    )
    (source / "index.rst").write_text(
        "Title\n=====\n\n.. event:: event-0 (app)\n\n   Text.\n\nSee :event:`event-0`.\n",
        encoding="utf-8",
    )
    assert sphinx_build(["-W", "-b", "html", str(source), str(output)]) == 0
    html = (output / "index.html").read_text(encoding="utf-8")
    assert '<a class="reference internal" href="#event-event-0">' in html
