"""PDCSAP light curve detrending: sigma clipping and spline normalisation."""

from __future__ import annotations

import numpy as np
from scipy.interpolate import LSQUnivariateSpline


def sigma_clip(
    time: np.ndarray,
    flux: np.ndarray,
    sigma: float = 3.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Remove upward outlier cadences beyond sigma standard deviations from the median.

    Only clips positive outliers so transit dips are preserved.

    Args:
        time: 1-D array of BJD timestamps.
        flux: 1-D array of normalised flux values.
        sigma: Clipping threshold in units of standard deviation.

    Returns:
        Tuple of (time, flux) with upward outliers removed.
    """
    mask = np.ones(len(flux), dtype=bool)
    while True:
        med = np.median(flux[mask])
        std = np.std(flux[mask])
        new_mask = mask & (flux <= med + sigma * std)
        if np.array_equal(new_mask, mask):
            break
        mask = new_mask
    return time[mask], flux[mask]


def spline_detrend(
    time: np.ndarray,
    flux: np.ndarray,
    breakpoint_spacing_days: float = 1.5,
) -> np.ndarray:
    """Fit and divide out a piecewise cubic spline to remove long-term trends.

    Produces a flattened light curve suitable for phase folding. Knot
    placement follows the approach in Shallue & Vanderburg 2018,
    arXiv:1712.05044, Section 2.1.

    Knots in time gaps (e.g. Kepler quarterly gaps) are dropped to prevent
    LSQUnivariateSpline from misbehaving where no data exists.

    Args:
        time: 1-D array of BJD timestamps (outliers already removed).
        flux: 1-D normalised flux.
        breakpoint_spacing_days: Approximate spacing between spline knots.

    Returns:
        Detrended flux array (flux / spline_fit).
    """
    spacing = breakpoint_spacing_days
    candidates = np.arange(time[0] + spacing, time[-1], spacing)
    knots = [k for k in candidates if np.min(np.abs(time - k)) < 0.5 * spacing]
    spline = LSQUnivariateSpline(time, flux, t=knots, k=3)
    return flux / spline(time)


def preprocess_lc(
    time: np.ndarray,
    flux: np.ndarray,
    sigma: float = 3.0,
    breakpoint_spacing_days: float = 1.5,
) -> tuple[np.ndarray, np.ndarray]:
    """Apply sigma clipping then spline detrending in one call.

    Args:
        time: Raw BJD time array.
        flux: Raw normalised flux array.
        sigma: Clipping threshold.
        breakpoint_spacing_days: Spline knot spacing.

    Returns:
        Tuple of (time, detrended_flux) ready for phase folding.
    """
    t, f = sigma_clip(time, flux, sigma=sigma)
    return t, spline_detrend(t, f, breakpoint_spacing_days=breakpoint_spacing_days)
