"""Shared pytest fixtures. All fixtures are network-free."""

from __future__ import annotations

import numpy as np
import pytest


@pytest.fixture
def synthetic_light_curve() -> dict[str, np.ndarray]:
    """Return a tiny synthetic PDCSAP light curve suitable for unit tests.

    Generates 500 cadences of a sinusoidal transit signal with Gaussian noise.
    No network access required.

    Returns:
        Dict with keys:
          time        — BJD timestamps (float64, length 500)
          flux        — normalised flux with a shallow box transit (float64)
          centroid_row — simulated row centroid in pixels (float64)
          centroid_col — simulated column centroid in pixels (float64)
    """
    rng = np.random.default_rng(42)
    n = 500
    period = 3.5          # days
    t0 = 1.0              # transit epoch
    duration = 0.1        # days
    depth = 0.01

    time = np.linspace(0.0, 15.0, n)
    phase = ((time - t0) % period) / period
    phase[phase > 0.5] -= 1.0
    in_transit = np.abs(phase) < (duration / period / 2)

    flux = np.ones(n) + rng.normal(0, 0.001, n)
    flux[in_transit] -= depth

    centroid_row = 512.0 + rng.normal(0, 0.05, n)
    centroid_col = 256.0 + rng.normal(0, 0.05, n)
    centroid_row[in_transit] += 0.2   # small centroid shift during transit

    return {
        "time": time,
        "flux": flux,
        "centroid_row": centroid_row,
        "centroid_col": centroid_col,
        "period": period,
        "t0": t0,
        "duration": duration,
    }
