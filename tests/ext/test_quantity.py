"""Tests of `plasmapy_sphinx.ext.quantity`."""

import astropy.units as u
import pytest

from sphinx.cmd.build import main as sphinx_build

from plasmapy_sphinx.ext.quantity import simplify_quantity_annotations

EXAMPLE_MODULE = '''
"""Module to be documented."""

from typing import Optional

import astropy.units as u


def density(length: u.Quantity[u.m], ratio: u.Quantity[u.dimensionless_unscaled]) -> u.Quantity[u.m**-3]:
    """Function with units."""


def optional(speed: Optional[u.Quantity[u.m / u.s]] = None) -> None:
    """Function with an optional argument."""


class Example:
    """Class with a method."""

    def method(self, x: int) -> u.Quantity[u.K]:
        """Method with units."""
'''

CONF = """
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
extensions = ["plasmapy_sphinx.ext.quantity"]
autodoc_typehints_format = "short"
"""

INDEX = """
Example
=======

.. automodule:: quantity_example_module
   :members:
"""


def simplify(signature, return_annotation=None):
    return simplify_quantity_annotations(
        None, "function", "name", None, None, signature, return_annotation
    )


@pytest.mark.parametrize(
    "annotated",
    [
        'Annotated[Quantity, Unit("{unit}")]',
        '~typing.Annotated[~astropy.units.quantity.Quantity, Unit("{unit}")]',
        'typing.Annotated[astropy.units.Quantity, Unit("{unit}")]',
        # Sphinx may use this module for Annotated before Python 3.12
        "~astropy.units.quantity.Annotated"
        '[~astropy.units.quantity.Quantity, Unit("{unit}")]',
    ],
)
@pytest.mark.parametrize(
    ("unit", "expected"),
    [("1 / m3", "m⁻³"), ("m / s", "m s⁻¹"), ("K", "K")],
)
def test_units(annotated, unit, expected):
    annotation = annotated.format(unit=unit)
    simplified = f"~astropy.units.Quantity['{expected}']"
    assert simplify(f"(x: {annotation}, y: {annotation} | None)", annotation) == (
        f"(x: {simplified}, y: {simplified} | None)",
        simplified,
    )


def test_dimensionless():
    annotation = f"Annotated[Quantity, {u.dimensionless_unscaled!r}]"
    assert simplify("()", annotation) == (
        "()",
        "~astropy.units.Quantity['dimensionless']",
    )


@pytest.mark.parametrize(
    "text", [None, "", "(x: int)", "(x: Annotated[int, 'metadata'])"]
)
def test_unchanged(text):
    assert simplify(text, text) == (text, text)


@pytest.fixture(scope="module")
def documentation(tmp_path_factory):
    """Build documentation using only this extension, and return its text."""
    source = tmp_path_factory.mktemp("source")
    build = tmp_path_factory.mktemp("build")
    (source / "conf.py").write_text(CONF, encoding="utf-8")
    (source / "index.rst").write_text(INDEX, encoding="utf-8")
    (source / "quantity_example_module.py").write_text(
        EXAMPLE_MODULE, encoding="utf-8"
    )
    assert sphinx_build(["-W", "-b", "text", str(source), str(build)]) == 0
    return (build / "index.txt").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "expected",
    [
        "length: Quantity['m']",
        "ratio: Quantity['dimensionless']",
        "-> Quantity['m⁻³']",
        "speed: Quantity['m s⁻¹'] | None = None",
        "method(x: int) -> Quantity['K']",
    ],
)
def test_documentation_build(documentation, expected):
    assert expected in documentation
