"""Download and cache Kepler and TESS light curves via lightkurve."""

from __future__ import annotations

from pathlib import Path

import lightkurve as lk
import numpy as np
from omegaconf import OmegaConf

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent
_DATA_CFG = OmegaConf.load(_PROJECT_ROOT / "configs/data.yaml")


def download_kepler_lc(
    kic_id: int,
    quarter: int | None = None,
    cache_dir: str | Path = _PROJECT_ROOT / _DATA_CFG.raw_dir / "kepler",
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
    cache_dir = Path(cache_dir)
    target_cache = cache_dir / str(kic_id)
    target_cache.mkdir(parents=True, exist_ok=True)

    search = lk.search_lightcurve(
        f"KIC {kic_id}",
        mission="Kepler",
        cadence="long",
        quarter=quarter,
    )
    if len(search) == 0:
        raise ValueError(f"No Kepler light curves found for KIC {kic_id}")

    collection = search.download_all(
        flux_column="pdcsap_flux",
        download_dir=str(target_cache),
    )
    return collection.stitch()


def download_tess_lc(
    tic_id: int,
    sector: int | None = None,
    cache_dir: str | Path = _PROJECT_ROOT / _DATA_CFG.raw_dir / "tess",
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
    mask = np.isfinite(lc.flux.value) & np.isfinite(lc.time.value)
    time = lc.time.value[mask]
    flux = lc.flux.value[mask]
    return time, flux / np.median(flux)
