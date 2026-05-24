"""Download and cache Kepler and TESS light curves via lightkurve."""

from __future__ import annotations

from pathlib import Path

import lightkurve as lk
import numpy as np


def download_kepler_lc(
    kic_id: int,
    quarter: int | None = None,
    cache_dir: str | Path = "data/raw/kepler",
) -> lk.LightCurve:
    """Return the PDCSAP light curve for a Kepler target, using disk cache.

    Downloads all available quarters if quarter is None. Saves to
    cache_dir/<kic_id>/ so re-runs skip the network fetch.

    Args:
        kic_id: Kepler Input Catalog identifier.
        quarter: Specific quarter to fetch, or None for all quarters stitched.
        cache_dir: Root directory for cached FITS files.

    Returns:
        Stitched PDCSAP LightCurve for the target.
    """
    # TODO: use lk.search_lightcurve + .download_all(), stitch quarters,
    # return PDCSAP flux. Cache at cache_dir/{kic_id}/.
    raise NotImplementedError


def download_tess_lc(
    tic_id: int,
    sector: int | None = None,
    cache_dir: str | Path = "data/raw/tess",
) -> lk.LightCurve:
    """Return the PDCSAP light curve for a TESS target, using disk cache.

    Args:
        tic_id: TESS Input Catalog identifier.
        sector: Specific sector to fetch, or None for all available sectors.
        cache_dir: Root directory for cached FITS files.

    Returns:
        Stitched PDCSAP LightCurve for the target.
    """
    # TODO: use lk.search_lightcurve(mission="TESS") + .download_all(),
    # stitch sectors, return PDCSAP flux. Cache at cache_dir/{tic_id}/.
    raise NotImplementedError


def load_cached_lc(
    cache_path: str | Path,
) -> lk.LightCurve:
    """Load a previously cached light curve from disk.

    Args:
        cache_path: Path to a cached FITS or pickle file.

    Returns:
        LightCurve object.
    """
    # TODO: detect file format and deserialise accordingly.
    raise NotImplementedError


def lc_to_arrays(
    lc: lk.LightCurve,
) -> tuple[np.ndarray, np.ndarray]:
    """Extract time and flux arrays from a LightCurve, dropping NaN cadences.

    Args:
        lc: Input LightCurve.

    Returns:
        Tuple of (time_bjd, flux_normalized), both 1-D float arrays.
    """
    # TODO: remove NaN rows, normalise flux to median=1.
    raise NotImplementedError
