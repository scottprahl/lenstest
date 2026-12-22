# pylint: disable=protected-access
"""Tests of the values in images, layouts, and shapes."""

import matplotlib.pyplot as plt
import numpy as np
import pytest

import lenstest
from lenstest import foucault, ronchi

D = 200
ROC = 400


def _texts():
    """Return the text in the current axes."""
    return [text.get_text().strip() for text in plt.gca().texts]


@pytest.mark.parametrize(
    "conic, name",
    [
        (np.inf, "flat"),
        (0.5, "oblate spheroid"),
        (0, "sphere"),
        (-0.5, "prolate spheroid"),
        (-1, "paraboloid"),
        (-2, "hyperboloid"),
    ],
)
def test_conic_string(conic, name):
    """Each range of conic constants has a name."""
    assert lenstest.conic_string(conic) == name


@pytest.mark.parametrize("on_grid", [False, True])
def test_points_are_inside_the_mirror(on_grid):
    """Points cover the mirror and none are outside."""
    X, Y = lenstest.XY_test_points(D, N=10000, on_grid=on_grid)
    r = np.ma.compressed(np.ma.hypot(X, Y))
    assert r.max() <= D / 2
    assert np.mean(r < D / 4) == pytest.approx(0.25, abs=0.02)


def test_knife_polygon_edge():
    """The edge is at the shift, and rotates counter-clockwise about the origin."""
    x, y = lenstest.knife_polygon(10, 0, 2)
    assert (x.min(), x.max(), y.min(), y.max()) == (-8, 2, -10, 10)
    x, y = lenstest.knife_polygon(10, np.pi / 2, 2)
    np.testing.assert_allclose([x.min(), x.max(), y.min(), y.max()], [-10, 10, -8, 2], atol=1e-12)


def test_circles():
    """The polygon and the drawing are the same circle."""
    x, y = lenstest.circle_polygon(3, X0=1, Y0=2)
    np.testing.assert_allclose(np.hypot(x - 1, y - 2), 3)
    lenstest.draw_circle(3, X0=1, Y0=2, color="red")
    line = plt.gca().lines[0]
    np.testing.assert_allclose(line.get_xydata(), np.column_stack((x, y)))
    assert line.get_color() == "red"


def test_draw_lens():
    """A biconvex lens is symmetric, and thickest on the axis."""
    lenstest.draw_lens(D, ROC, middle=50)
    x, y = plt.gca().patches[0].get_xy().T
    theta = np.arctan(D / 2 / ROC)
    thickness = 2 * ROC * (1 - np.cos(theta))
    assert (x.min() + x.max()) / 2 == pytest.approx(50)
    assert x.max() - x.min() == pytest.approx(thickness)
    assert y.max() == pytest.approx(-y.min()) == pytest.approx(ROC * np.sin(theta))
    np.testing.assert_allclose(y[np.isclose(x, x.max())], 0, atol=1e-9)


def test_draw_mirror():
    """The face of the mirror is concave, with a flat back."""
    lenstest.draw_mirror(D, ROC, vertex=-ROC)
    x, _ = plt.gca().patches[0].get_xy().T
    sag = ROC * (1 - np.cos(np.arctan(D / 2 / ROC)))
    assert x.max() == pytest.approx(-ROC)
    assert x[25] == pytest.approx(-ROC - sag)
    assert x.min() == pytest.approx(-ROC - D / 10)


@pytest.mark.parametrize("module, offset", [(foucault, 1.0), (ronchi, 0.5)])
def test_inverted_gram(module, offset):
    """Inverting an image swaps the light and dark points."""
    np.random.seed(1)
    x, _ = module.gram(D, ROC, offset, 10, N=1000)
    np.random.seed(1)
    x_inverted, _ = module.gram(D, ROC, offset, 10, N=1000, invert=True)
    dark = np.ma.getmaskarray(x)
    assert 0 < dark.sum() < 1000
    np.testing.assert_array_equal(dark, ~np.ma.getmaskarray(x_inverted))


def test_foucault_shadow():
    """After the focus, a knife from the left blocks light from the right side of a sphere."""
    x, _ = foucault.gram(D, ROC, 0, 10)
    assert x.compressed().max() <= 0
    x, _ = foucault.gram(D, ROC, 0, -10)
    assert x.compressed().min() >= 0
    x, _ = foucault.gram(D, ROC, -1, 10)
    assert x.compressed().max() == pytest.approx(1 * ROC / 10, abs=0.1)


def test_ronchi_bands_of_a_sphere():
    """The bands are straight, and further apart when the ruling is nearer the focus."""
    for z_offset in (10, 5):
        x, _ = ronchi.gram(D, ROC, 1, z_offset, N=100000)
        x = np.abs(x.compressed())
        width = ROC / z_offset / 4  # of each band on the mirror
        assert np.all((x + width / 2) // width % 2 == 1)


def test_ronchi_ruling_is_the_size_of_the_beam():
    """The points are scaled to the beam at the ruling."""
    x, y = ronchi.gram(D, ROC, 1, 10, mask=True)
    assert np.ma.hypot(x, y).max() == pytest.approx(D / 2 * 10 / ROC, rel=0.01)


def test_foucault_plot_gram():
    """The image is labelled, and a little larger than the mirror."""
    foucault.plot_gram(D, ROC, 0, 10, conic=-1)
    axes = plt.gca()
    assert axes.get_title() == "Screen is 400 mm from Focus"
    assert _texts() == ["Mirror/Lens is paraboloid"]
    assert axes.get_xlim() == axes.get_ylim() == pytest.approx((-120, 120))


def test_ronchi_plot_gram():
    """The image has the outline of the mirror and the light points."""
    ronchi.plot_gram(D, ROC, 1, 10)
    axes = plt.gca()
    assert [line.get_color() for line in axes.lines] == ["white", "green"]
    assert axes.get_xlim() == axes.get_ylim() == pytest.approx((-120, 120))


@pytest.mark.parametrize("plot", [foucault.plot_knife_and_screen, ronchi.plot_ruling_and_screen])
@pytest.mark.parametrize(
    "z_offset, title", [(-10, "10.000mm before focus"), (0, "at focus"), (10, "10.000mm after focus")]
)
def test_titles_of_plane_and_screen(plot, z_offset, title):
    """The titles give the positions relative to the focus."""
    _, axes = plot(D, ROC, 1, z_offset)
    assert [ax.get_title() for ax in axes] == [title, "400mm from Focus"]


@pytest.mark.parametrize("plot", [foucault.plot_knife_and_screen, ronchi.plot_ruling_and_screen])
def test_drawing_in_an_existing_figure(plot):
    """No figure is made when updating one."""
    figure = plt.figure()
    assert plot(D, ROC, 1, 10, init=False) == (None, None)
    assert plt.get_fignums() == [figure.number]
    assert len(figure.axes) == 2


def test_inverted_ruling_has_a_dark_center():
    """The cross at the center contrasts with the ruling."""
    for invert, color in ((False, "w"), (True, "k")):
        _, axes = ronchi.plot_ruling_and_screen(D, ROC, 1, 10, invert=invert)
        assert axes[0].lines[2].get_color() == color


@pytest.mark.parametrize("layout", [foucault.plot_lens_layout, foucault.plot_mirror_layout])
@pytest.mark.parametrize(
    "x_offset, z_offset, slope",
    [
        (1, 10, 0.1),
        (1, -10, -0.1),
        (1, 0, 0),
        (100, 10, D / 2 / ROC),  # the knife misses the beam
        (-100, 10, -D / 2 / ROC),
    ],
)
def test_foucault_layouts(layout, x_offset, z_offset, slope):
    """The ray that touches the knife passes through the focus."""
    _, axes = layout(D, ROC, x_offset, z_offset)
    dashed = [line for line in axes.lines if line.get_linestyle() == "--"]
    assert len(dashed) == 1
    np.testing.assert_allclose(dashed[0].get_ydata()[1:], [-slope * ROC, slope * ROC])
    assert _texts() == ["lens / mirror", "optical axis", "knife", "projection screen"]


@pytest.mark.parametrize(
    "layout, part, screen",
    [(ronchi.plot_lens_layout, "lens under test", 2 * ROC), (ronchi.plot_mirror_layout, "mirror under test", D)],
)
def test_ronchi_layouts(layout, part, screen):
    """The ruling is at its offset, and the screen is after the focus."""
    _, axes = layout(D, ROC, 10)
    assert _texts() == ["point source", part, "Ronchi Ruling", "projection screen"]
    ruling = [line for line in axes.lines if line.get_linestyle() == "--"]
    assert list(ruling[0].get_xdata()) == [10, 10]
    assert list(axes.lines[-1].get_xdata()) == [screen, screen]


@pytest.mark.parametrize("plot", [foucault.plot_knife_and_screen, ronchi.plot_ruling_and_screen])
def test_beam_size_at_the_focus(plot):
    """The beam at the focus is limited by diffraction of 1000 nm light."""
    _, axes = plot(D, ROC, 0.001, 0)
    circle = [line for line in axes[0].lines if len(line.get_xdata()) == 100][0]
    radius_um = 1000 * np.hypot(*circle.get_xydata().T)
    np.testing.assert_allclose(radius_um, 0.5 * 1.0 * (ROC / 2) / D)


def test_sagitta_of_a_flat_surface():
    """A flat surface has no sagitta, except for its aberrations."""
    x = np.array([0.0, 1.0, 2.0])
    np.testing.assert_array_equal(lenstest.sagitta(ROC, np.inf, x, 0 * x), [0, 0, 0])
    np.testing.assert_array_equal(lenstest.sagitta(ROC, np.inf, x, 0 * x, A=1, D=2), [0, 3, 24])
    assert lenstest.sagitta(ROC, np.inf, 5, 0) == 0


def test_images_of_a_flat_surface():
    """The knife and the ruling cast full-size shadows in collimated light."""
    x, _ = foucault.gram(D, ROC, 3, 10, conic=np.inf)
    assert x.compressed().min() == pytest.approx(3, abs=0.1)
    x, _ = ronchi.gram(D, ROC, 0.01, 10, conic=np.inf)
    x = np.abs(x.compressed())
    assert np.all((x + 12.5) // 25 % 2 == 1)
    x, _ = ronchi.gram(D, ROC, 1, 10, conic=np.inf, mask=True)
    assert 0 < np.ma.getmaskarray(x).mean() < 1


@pytest.mark.parametrize("K", [-1, 0.5])
@pytest.mark.parametrize("z_offset", [-5, 0, 5])
def test_aberration_that_matches_a_conic(K, z_offset):
    """The surfaces of a conic and a sphere differ mostly by spherical aberration."""
    X, Y = lenstest.XY_test_points(D, N=100000)
    conic = foucault._transmitted(2000, 0.03, z_offset, X, Y, conic=K)
    sphere = foucault._transmitted(2000, 0.03, z_offset, X, Y)
    aberrated = foucault._transmitted(2000, 0.03, z_offset, X, Y, A=K / (8 * 2000**3))
    assert np.mean(sphere != conic) > 0.005
    assert np.mean(aberrated != conic) < 0.1 * np.mean(sphere != conic)


@pytest.mark.parametrize("K", [-1, 0, 1, np.inf])
@pytest.mark.parametrize("A", [-2e-11, 2e-11])
def test_aberration_matches_the_normal_of_the_surface(K, A):
    """The shadow is where the normal of the surface crosses the plane of the knife."""
    RoC, z_offset, knife = 2000, 5, 0.1 if np.isfinite(K) else 30
    X, Y = lenstest.XY_test_points(D, N=20000)
    r, dr = np.hypot(X, Y), 1e-2
    slope = (lenstest.sagitta(RoC, K, r + dr, 0, A=A) - lenstest.sagitta(RoC, K, r - dr, 0, A=A)) / (2 * dr)
    height = r - slope * (RoC + z_offset - lenstest.sagitta(RoC, K, r, 0, A=A))
    expected = height * X / r < knife
    assert np.mean(foucault._transmitted(RoC, knife, z_offset, X, Y, conic=K, A=A) != expected) < 0.003


def test_aberration_changes_the_image():
    """The images of a sphere with and without aberration are different."""
    images = []
    for A in (0, 2e-9):
        np.random.seed(1)
        images.append(np.ma.getmaskarray(foucault.gram(D, ROC, 0.5, 5, A=A)[0]))
    assert np.mean(images[0] != images[1]) > 0.1
