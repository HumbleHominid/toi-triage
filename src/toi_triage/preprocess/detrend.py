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
    transit_mask: np.ndarray | None = None,
) -> np.ndarray:
    """Fit and divide out a piecewise cubic spline to remove long-term trends.

    Produces a flattened light curve suitable for phase folding. Knot
    placement follows the approach in Shallue & Vanderburg 2018,
    arXiv:1712.05044, Section 2.1.

    Knots in time gaps (e.g. Kepler quarterly gaps) are dropped to prevent
    LSQUnivariateSpline from misbehaving where no data exists.

    When transit_mask is provided, the spline is fit to out-of-transit cadences
    only, preventing the spline from absorbing the transit signal (per S&V 2018
    Section 2.1). All cadences (including in-transit) are divided by the fitted
    spline.

    Args:
        time: 1-D array of BJD timestamps (outliers already removed).
        flux: 1-D normalised flux.
        breakpoint_spacing_days: Approximate spacing between spline knots.
        transit_mask: Optional boolean array (True = in transit). When provided,
            these cadences are excluded from the spline fit.

    Returns:
        Detrended flux array (flux / spline_fit).
    """
    spacing = breakpoint_spacing_days
    fit_mask = ~transit_mask if transit_mask is not None else np.ones(len(time), dtype=bool)
    fit_time = time[fit_mask]
    fit_flux = flux[fit_mask]
    candidates = np.arange(fit_time[0] + spacing, fit_time[-1], spacing)
    knots = [k for k in candidates if np.min(np.abs(fit_time - k)) < 0.5 * spacing]
    spline = LSQUnivariateSpline(fit_time, fit_flux, t=knots, k=3)
    return flux / spline(time)


def preprocess_lc(
    time: np.ndarray,
    flux: np.ndarray,
    sigma: float = 3.0,
    breakpoint_spacing_days: float = 1.5,
    period: float | None = None,
    t0: float | None = None,
    duration: float | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Apply sigma clipping then spline detrending in one call.

    When period, t0, and duration are all provided, transit cadences are masked
    during spline fitting so the spline does not absorb transit signal — essential
    for accurate depth measurement (per Shallue & Vanderburg 2018, Section 2.1).

    Args:
        time: Raw BJD time array.
        flux: Raw normalised flux array.
        sigma: Clipping threshold.
        breakpoint_spacing_days: Spline knot spacing.
        period: Orbital period in days. Provide with t0 and duration to enable
            transit masking.
        t0: Transit epoch in BJD. Provide with period and duration.
        duration: Transit duration in days. Provide with period and t0.

    Returns:
        Tuple of (time, detrended_flux) ready for phase folding.
    """
    t, f = sigma_clip(time, flux, sigma=sigma)
    transit_mask = None
    if period is not None and t0 is not None and duration is not None:
        phase = ((t - t0) % period) / period
        phase[phase > 0.5] -= 1.0
        transit_mask = np.abs(phase) < 0.5 * duration / period
    return t, spline_detrend(t, f, breakpoint_spacing_days, transit_mask=transit_mask)
