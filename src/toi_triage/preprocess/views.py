"""Phase-folded light curve view generation.

Implements the dual-view representation from Shallue & Vanderburg 2018:
  - Global view: 201 bins covering the full phase range [-0.5, 0.5].
  - Local view:  61 bins covering a narrow window around the transit centre.

Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Section 2.2.
"""

from __future__ import annotations

import numpy as np

GLOBAL_BINS: int = 201
LOCAL_BINS: int = 61


def phase_fold(
    time: np.ndarray,
    flux: np.ndarray,
    period: float,
    t0: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Fold a light curve to phase coordinates in [-0.5, 0.5].

    Args:
        time: 1-D BJD time array (detrended, outliers removed).
        flux: 1-D detrended flux array.
        period: Orbital period in days.
        t0: Time of first transit mid-point in BJD.

    Returns:
        Tuple of (phase, flux) sorted by phase.
    """
    phase = ((time - t0) / period) % 1.0
    phase[phase > 0.5] -= 1.0
    sort_idx = np.argsort(phase)
    return phase[sort_idx], flux[sort_idx]


def bin_phase_curve(
    phase: np.ndarray,
    flux: np.ndarray,
    n_bins: int,
    phase_min: float = -0.5,
    phase_max: float = 0.5,
) -> np.ndarray:
    """Median-bin a phase-sorted light curve into n_bins equal-width bins.

    Empty bins are filled with 0.0 (normalised baseline). Returns a fixed-
    length representation regardless of cadence count.

    Args:
        phase: Sorted phase array in [phase_min, phase_max].
        flux: Flux array corresponding to phase.
        n_bins: Number of output bins.
        phase_min: Lower edge of phase range.
        phase_max: Upper edge of phase range.

    Returns:
        1-D array of length n_bins with median flux per bin.
    """
    bin_width = (phase_max - phase_min) / n_bins
    indices = np.clip(
        ((phase - phase_min) / bin_width).astype(int), 0, n_bins - 1
    )
    result = np.zeros(n_bins)
    for i in range(n_bins):
        mask = indices == i
        if mask.any():
            result[i] = np.median(flux[mask])
    return result


def global_view(
    time: np.ndarray,
    flux: np.ndarray,
    period: float,
    t0: float,
) -> np.ndarray:
    """Return the 201-bin global phase-folded view.

    Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Figure 1 (top).

    Args:
        time: Detrended BJD time array.
        flux: Detrended flux array.
        period: Orbital period in days.
        t0: Transit epoch in BJD.

    Returns:
        1-D array of length 201.
    """
    phase, f = phase_fold(time, flux, period, t0)
    return bin_phase_curve(phase, f, GLOBAL_BINS)


def local_view(
    time: np.ndarray,
    flux: np.ndarray,
    period: float,
    t0: float,
    duration: float,
    num_durations: float = 4.0,
) -> np.ndarray:
    """Return the 61-bin local phase-folded view centred on the transit.

    The local window covers +/- num_durations * duration / period in phase.

    Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Figure 1 (bottom).

    Args:
        time: Detrended BJD time array.
        flux: Detrended flux array.
        period: Orbital period in days.
        t0: Transit epoch in BJD.
        duration: Transit duration in days.
        num_durations: Half-width of local window in units of transit duration.

    Returns:
        1-D array of length 61.
    """
    phase, f = phase_fold(time, flux, period, t0)
    half_window = num_durations * duration / period
    mask = np.abs(phase) <= half_window
    return bin_phase_curve(phase[mask], f[mask], LOCAL_BINS, -half_window, half_window)
