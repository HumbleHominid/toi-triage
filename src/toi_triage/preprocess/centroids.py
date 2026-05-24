"""Centroid offset time series preprocessing.

Centroid motion during transit indicates a background eclipsing binary
rather than an on-target planet transit. This module generates the
centroid offset channel used in the multi-modal model.

Reference: Ansdell et al. 2018, arXiv:1810.13434, Section 2.2.
"""

from __future__ import annotations

import numpy as np


def compute_centroid_offsets(
    time: np.ndarray,
    centroid_row: np.ndarray,
    centroid_col: np.ndarray,
) -> np.ndarray:
    """Return the time series of centroid displacement from its out-of-transit mean.

    Displacement is defined as Euclidean distance from the mean out-of-transit
    centroid position. A large in-transit offset is a false-positive indicator.

    Reference: Ansdell et al. 2018, arXiv:1810.13434, Section 2.2.

    Args:
        time: 1-D BJD time array.
        centroid_row: 1-D row centroid array (CCD pixels).
        centroid_col: 1-D column centroid array (CCD pixels).

    Returns:
        1-D offset array, same length as time.
    """
    # TODO: compute mean centroid position using out-of-transit cadences,
    # subtract to get delta_row/delta_col, return sqrt(delta_row**2 + delta_col**2).
    raise NotImplementedError


def centroid_view(
    time: np.ndarray,
    centroid_offsets: np.ndarray,
    period: float,
    t0: float,
    duration: float,
    n_bins: int = 201,
) -> np.ndarray:
    """Return a phase-folded, binned centroid offset time series.

    Follows the same phase folding and binning as views.global_view so the
    centroid channel can be concatenated with the light curve channels.

    Reference: Ansdell et al. 2018, arXiv:1810.13434, Section 2.2.

    Args:
        time: BJD time array.
        centroid_offsets: Centroid displacement array from compute_centroid_offsets.
        period: Orbital period in days.
        t0: Transit epoch in BJD.
        duration: Transit duration in days (used for local window variant).
        n_bins: Number of phase bins (default 201 to match global view).

    Returns:
        1-D array of length n_bins.
    """
    # TODO: call preprocess.views.phase_fold and bin_phase_curve on
    # centroid_offsets instead of flux.
    raise NotImplementedError
