Changelog
=========

1.0.2 (2026-12-23)
------------------
* require Python 3.11 or later, and support Python 3.15
* fix the size of the beam at the focus in ``foucault.plot_knife_and_screen()`` and ``ronchi.plot_ruling_and_screen()``, which was 1000 times too small
* fix the spherical aberration ``A`` in the ``foucault`` functions, which was multiplied by the conic constant and so had no effect on a sphere
* support flat surfaces: ``sagitta()`` with an infinite conic constant is zero instead of ``nan``, and ``gram()`` treats the light as collimated
* remove a stray parenthesis from the title of ``ronchi.plot_ruling_and_screen()``
* fix the DOI in ``CITATION.cff``, which was the one for version 0.9.0
* show the text output of the Ronchi example in the README
* explain how to cite an earlier version
* restyle the README badges
* add tests of values, plots, and layouts, and require 100% coverage
* run the tests on GitHub, which only installed the package before
* test on Linux for each push, and on Linux, macOS, and Windows before a release, with the same workflow files as other packages
* measure test coverage and show it in the README
* publish to PyPI only from a tag, after the tests pass
* move the Makefile targets shared with other packages to ``common.mk``, and run the checks in ``make rcheck`` in parallel
* use ``uv`` with the extras ``dev``, ``docs``, and ``lite`` in the Makefile
* add ``make citation`` and remove the citation workflow, so that a tagged release contains its own citation
* move the script that draws the README images to ``docs/images/make_readme_images.py``
* replace ``tests/test_all_notebooks.py``, which was GPL-licensed, with a simpler one that is not
* use a line length of 120
* write the changelog as valid GitHub Markdown, so that it can be pasted into a release

1.0.1 (2026-01-14)
------------------
* remove ``requirements*.txt``, all deps in ``pyproject.toml``
* update readthedocs configuration
* update ``docs/conf.py``
* update github actions
* improve ``update_citation.py``
* move ``jupyter_lite_config.json`` to ofiber folder

1.0.0 (2025-12-01)
------------------
* Jupyterlite support
* improve citation
* add ``make lab`` target
* add ``make readme`` target for images
* simplify ronchi-dynamic and foucault-dynamic
* fix README so code is correct
* bump minimum python to 3.9
* fix zenodo links in README
* use venv for packaging and testing
* remove ``setup.py`` and setup.sh
* no longer package test files
* clean up MANIFEST.IN
* improve ``pyproject.toml``
* ``requirements-dev.txt`` is now complete

0.9.0 (2023-10-07)
------------------
* restructure module
* add citation
* add conda support
* add github test action
* add github pypi action
* add github citation action
* add copyright stuff
* add ruff support
* overall linting of files
* use build.os for .readthedocs
* add more badges, tweak colors

0.5.1 (2021-08-07)
------------------
* create pure python packaging
* include wheel file
* package as python3 only
* fix flake8 warnings
* add pypi badge
* add new targets
* automate notebook checking

0.5.0 (2021-04-12)
------------------
* initial check-in
* basic functionality for Ronchi tests
* basic functionality for Foucault knife edge tests
