"""PDCSAP light curve detrending: sigma clipping and spline normalisation."""

from __future__ import annotations

import numpy as np


def sigma_clip(
    time: np.ndarray,
    flux: np.ndarray,
    sigma: float = 3.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Remove outlier cadences beyond sigma standard deviations from the median.

    Args:
        time: 1-D array of BJD timestamps.
        flux: 1-D array of normalised flux values.
        sigma: Clipping threshold in units of standard deviation.

    Returns:
        Tuple of (time, flux) with outliers removed.
    """
    # TODO: iteratively mask cadences where |flux - median| > sigma * std
    # until convergence.
    raise NotImplementedError


def spline_detrend(
    time: np.ndarray,
    flux: np.ndarray,
    breakpoint_spacing_days: float = 1.5,
) -> np.ndarray:
    """Fit and divide out a piecewise cubic spline to remove long-term trends.

    Produces a flattened light curve suitable for phase folding. Knot
    placement follows the approach in Shallue & Vanderburg 2018,
    arXiv:1712.05044, Section 2.1.

    Args:
        time: 1-D array of BJD timestamps (outliers already removed).
        flux: 1-D normalised flux.
        breakpoint_spacing_days: Approximate spacing between spline knots.

    Returns:
        Detrended flux array (flux / spline_fit).
    """
    # TODO: place knots at regular intervals via scipy.interpolate.LSQUnivariateSpline,
    # divide raw flux by the fit.
    raise NotImplementedError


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
    # TODO: call sigma_clip then spline_detrend.
    raise NotImplementedError
