.. |test-badge| image:: https://github.com/scottprahl/lenstest/actions/workflows/test.yaml/badge.svg
   :target: https://github.com/scottprahl/lenstest/actions/workflows/test.yaml
   :alt: Testing

.. |coverage-badge| image:: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/scottprahl/lenstest/main/.github/coverage.json
   :target: https://github.com/scottprahl/lenstest/blob/main/.github/coverage.json
   :alt: Coverage

.. |pypi-badge| image:: https://img.shields.io/pypi/v/lenstest?color=4c1
   :target: https://pypi.org/project/lenstest/
   :alt: PyPI

.. |pyversions-badge| image:: https://img.shields.io/pypi/pyversions/lenstest?color=4c1
   :target: https://pypi.org/project/lenstest/
   :alt: Python versions

.. |conda-badge| image:: https://img.shields.io/conda/vn/conda-forge/lenstest?label=conda&color=4c1
   :target: https://github.com/conda-forge/lenstest-feedstock
   :alt: Conda

.. |downloads-badge| image:: https://img.shields.io/pypi/dm/lenstest?color=4c1
   :target: https://pypi.org/project/lenstest/
   :alt: Downloads

.. |license-badge| image:: https://img.shields.io/github/license/scottprahl/lenstest?color=4c1
   :target: https://github.com/scottprahl/lenstest/blob/main/LICENSE.txt
   :alt: License

.. |readthedocs-badge| image:: https://readthedocs.org/projects/lenstest/badge
   :target: https://lenstest.readthedocs.io
   :alt: Docs

.. |doi-badge| image:: https://img.shields.io/badge/DOI-10.5281%2Fzenodo.8417590-4c1
   :target: https://doi.org/10.5281/zenodo.8417590
   :alt: DOI

.. |lite-badge| image:: https://img.shields.io/badge/try-JupyterLite-4c1.svg
   :target: https://scottprahl.github.io/lenstest/
   :alt: Try JupyterLite


lenstest
========

=================  =====================================================================
**Testing**        |test-badge| |coverage-badge|
**Package**        |pypi-badge| |conda-badge| |pyversions-badge| |downloads-badge|
**Documentation**  |readthedocs-badge| |doi-badge| |license-badge|
**Explore**        |lite-badge|
=================  =====================================================================

``lenstest`` is a collection of routines for non-interferometric testing of lenses
and mirrors. This package contains code for the
Foucault Knife Edge Test and the Ronchi Ruling Test. With ``lenstest``, users can
test the quality of their lenses and mirrors without the need for
interferometric equipment. 

Detailed documentation is available at https://lenstest.readthedocs.io.


Installation
------------

* Install with ``pip``::
    
    pip install lenstest

* or with ``conda``::

    conda install -c conda-forge lenstest

or use immediately by clicking the Jupyterlite button below

    |lite-badge|

Foucault Example
----------------

.. code-block:: python

    import matplotlib.pyplot as plt
    import lenstest

    D = 200
    RoC = 400
    z_offset = 10
    x_offset = -0.5

    lenstest.foucault.plot_lens_layout(D, RoC, x_offset, z_offset)
    plt.show()

    lenstest.foucault.plot_knife_and_screen(D, RoC, x_offset, z_offset)
    plt.show()

Produces

.. image:: https://raw.githubusercontent.com/scottprahl/lenstest/main/docs/foucault_layout.png
   :alt: Foucault layout

.. image:: https://raw.githubusercontent.com/scottprahl/lenstest/main/docs/foucault_diagram.png
   :alt: Foucault diagram

Ronchi Example
--------------

10 meter parabolic mirror comparison.

.. code-block:: python

    import matplotlib.pyplot as plt
    import lenstest

    D = 10000  # 10 meter mirror
    F = 5
    conic = -1
    lp_per_mm = 0.133  # grating frequency line-pairs/mm
    RoC =  F * D * 2

    print("    Mirror Diameter = %.0f mm" % D)
    print("                 F# = %.1f" % F)
    print("Radius of Curvature = %.0f mm" % RoC)
    print("       Focal Length = %.0f mm" % (RoC/2))
    print("   Ronchi Frequency = %.3f lp/mm" % lp_per_mm)

    plt.subplots(2,3,figsize=(13,8))

    for i, z_offset in enumerate([-63,35,133,231,329,429]):
        plt.subplot(2,3,i+1)
        x,y = lenstest.ronchi.gram(D, RoC, lp_per_mm, z_offset, conic=conic)
        plt.plot(x,y,'o', markersize=0.1, color='blue')
        lenstest.lenstest.draw_circle(D/2)
        plt.title("%.0fmm from focus"%z_offset)
        plt.gca().set_aspect("equal")
        if i in [1,2,4,5]:
            plt.yticks([])
        if i in [0,1,2]:
            plt.xticks([])
    plt.show()

Produces

.. code-block:: text

        Mirror Diameter = 10000 mm
                     F# = 5.0
    Radius of Curvature = 100000 mm
           Focal Length = 50000 mm
       Ronchi Frequency = 0.133 lp/mm
       

.. image:: https://raw.githubusercontent.com/scottprahl/lenstest/main/docs/ronchi.png
   :alt: Ronchigram

Citation
--------

If you use ``lenstest`` in academic, instructional, or applied technical work, please cite:

Prahl, S. (2026). *lenstest: A Python module for non-interferometric testing of mirrors and lenses* (Version 1.0.2) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.8417590

BibTeX
~~~~~~

.. code-block:: bibtex

   @software{lenstest_prahl_2026,
     author    = {Scott Prahl},
     title     = {lenstest: A Python module for non-interferometric testing of mirrors and lenses},
     year      = {2026},
     version   = {1.0.2},
     doi       = {10.5281/zenodo.8417590},
     url       = {https://github.com/scottprahl/lenstest},
     publisher = {Zenodo}
   }

Citing an earlier version
~~~~~~~~~~~~~~~~~~~~~~~~~

The DOI above always resolves to the newest release.  Zenodo also assigns a separate DOI
to each release.  To cite the version that you used:

1. Find your version with ``print(lenstest.__version__)``.
2. Open the `Zenodo record <https://doi.org/10.5281/zenodo.8417590>`_ and select that
   version from the list of versions.
3. In the citation above, replace the version, the year, and the DOI with those shown on
   that page.

For example, version 1.0.0 was released in 2025 and its DOI is
`10.5281/zenodo.17782628 <https://doi.org/10.5281/zenodo.17782628>`_.

Releases before 0.9.0 are not archived on Zenodo.  For these, give the version number and
the URL https://github.com/scottprahl/lenstest instead of a DOI.

License
-------

``lenstest`` is licensed under the terms of the MIT license.
