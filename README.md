# plasmapy_sphinx

[![PyPI version](https://img.shields.io/pypi/v/plasmapy-sphinx)](https://pypi.org/project/plasmapy-sphinx)
[![Documentation](https://readthedocs.org/projects/plasmapy-sphinx/badge/?version=latest)](https://plasmapy-sphinx.readthedocs.io)

`plasmapy_sphinx` is a collection of [Sphinx] extensions and a theme used
to document [PlasmaPy's packages]. The extensions can be used together or
individually.

## Installation

`plasmapy_sphinx` requires Python 3.13 or newer. To install it from
[PyPI], run:

```bash
pip install plasmapy_sphinx
```

To include the requirements of `plasmapy_sphinx.ext.quantity`, run:

```bash
pip install "plasmapy_sphinx[quantity]"
```

## Usage

Add the extensions that you want to use to `extensions` in `conf.py`:

```python
extensions = [
    "plasmapy_sphinx.ext.autodoc",
    "plasmapy_sphinx.ext.directives",
    "plasmapy_sphinx.ext.quantity",
    "plasmapy_sphinx.theme",
]

html_theme = "plasmapy_theme"  # requires "plasmapy_sphinx.theme"
```

| Extension | Purpose |
| --- | --- |
| `plasmapy_sphinx.ext.autodoc` | Adds the `automodapi` directive, which documents the contents of a module, and the `automodsumm` directive |
| `plasmapy_sphinx.ext.automodsumm` | Adds only the `automodsumm` directive, which creates summary tables of the contents of a module |
| `plasmapy_sphinx.ext.css` | Adds the PlasmaPy style sheet |
| `plasmapy_sphinx.ext.directives` | Adds the `confval` and `event` directives for documenting Sphinx configuration values and events |
| `plasmapy_sphinx.ext.quantity` | Simplifies how annotations with units, like `u.Quantity[u.m]`, are displayed in signatures |
| `plasmapy_sphinx.theme` | Adds the PlasmaPy theme, which is based on `sphinx_rtd_theme` |

For more information, see the [documentation].

## License

`plasmapy_sphinx` is distributed under a
[BSD 2-Clause License](https://github.com/PlasmaPy/plasmapy_sphinx/blob/main/LICENSE.md).

[documentation]: https://plasmapy-sphinx.readthedocs.io
[PlasmaPy's packages]: https://github.com/PlasmaPy
[PyPI]: https://pypi.org/project/plasmapy-sphinx
[Sphinx]: https://www.sphinx-doc.org
