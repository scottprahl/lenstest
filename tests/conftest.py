"""Settings for all tests."""

import matplotlib.pyplot as plt
import numpy as np
import pytest


@pytest.fixture(autouse=True)
def _plots_and_random_points():
    """Draw without a window, close every figure, and always use the same random points."""
    plt.switch_backend("Agg")
    np.random.seed(0)
    yield
    plt.close("all")
