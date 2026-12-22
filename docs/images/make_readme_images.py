"""Generate the images in README.rst, using the code shown there."""

from pathlib import Path

import matplotlib.pyplot as plt

import lenstest

# not in docs/images because the pages of older releases on pypi.org link to docs/*.png
DOCS = Path(__file__).resolve().parents[1]


def save(name):
    """Save the current figure in docs."""
    plt.savefig(DOCS / name, dpi=300)
    plt.close("all")
    print(f"wrote {DOCS / name}")


def make_foucault_images():
    """Layout of a Foucault test, and what is seen on the screen."""
    D = 200
    RoC = 400
    z_offset = 10
    x_offset = -0.5

    lenstest.foucault.plot_lens_layout(D, RoC, x_offset, z_offset)
    save("foucault_layout.png")

    lenstest.foucault.plot_knife_and_screen(D, RoC, x_offset, z_offset)
    save("foucault_diagram.png")


def make_ronchi_image():
    """Ronchigrams of a 10 meter parabolic mirror."""
    D = 10000  # 10 meter mirror
    F = 5
    conic = -1
    lp_per_mm = 0.133  # grating frequency line-pairs/mm
    RoC = F * D * 2

    plt.subplots(2, 3, figsize=(13, 8))

    for i, z_offset in enumerate([-63, 35, 133, 231, 329, 429]):
        plt.subplot(2, 3, i + 1)
        x, y = lenstest.ronchi.gram(D, RoC, lp_per_mm, z_offset, conic=conic)
        plt.plot(x, y, "o", markersize=0.1, color="blue")
        lenstest.lenstest.draw_circle(D / 2)
        plt.title("%.0fmm from focus" % z_offset)
        plt.gca().set_aspect("equal")
        if i in [1, 2, 4, 5]:
            plt.yticks([])
        if i in [0, 1, 2]:
            plt.xticks([])
    save("ronchi.png")


if __name__ == "__main__":
    plt.switch_backend("Agg")
    make_foucault_images()
    make_ronchi_image()
