"""Fetch and cache KOI and TOI catalog tables from NASA Exoplanet Archive."""

from __future__ import annotations

from pathlib import Path

import polars as pl
from astroquery.ipac.nexsci.nasa_exoplanet_archive import NasaExoplanetArchive
from omegaconf import OmegaConf

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent
_DATA_CFG = OmegaConf.load(_PROJECT_ROOT / "configs/data.yaml")


def fetch_koi_table(
    cache_path: str | None = None,
) -> pl.DataFrame:
    """Return the Kepler DR25 cumulative KOI table with dispositions.

    Fetches from NASA Exoplanet Archive and caches locally. Table name is
    derived from configs/data.yaml koi_catalog_version. Returns cached file
    on subsequent calls.

    Columns of interest:
      - kepid: Kepler Input Catalog star ID
      - koi_tce_plnt_num: TCE planet number (matches tce_plnt_num in TCE table)
      - koi_pdisposition: CANDIDATE or FALSE POSITIVE (pipeline disposition)
      - koi_disposition: CONFIRMED, CANDIDATE, or FALSE POSITIVE

    Args:
        cache_path: Path to write/read the cached Parquet file. Defaults to
            koi_cache from configs/data.yaml.

    Returns:
        DataFrame with one row per KOI.
    """
    if cache_path is None:
        cache_path = _DATA_CFG.koi_cache
    path = Path(cache_path)
    if path.exists():
        return pl.read_parquet(path)

    table = f"{_DATA_CFG.koi_catalog_version}_koi"
    result = NasaExoplanetArchive.query_criteria(
        table=table,
        select="kepid,koi_tce_plnt_num,koi_pdisposition,koi_disposition,"
               "koi_period,koi_time0bk,koi_duration,koi_depth",
        where="koi_pdisposition is not null",
    )
    df = pl.from_pandas(result.to_pandas())
    path.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    return df


def fetch_toi_table(
    cache_path: str | None = None,
) -> pl.DataFrame:
    """Return the current TESS Objects of Interest catalog.

    Fetches from NASA Exoplanet Archive. TFOPWG dispositions are included
    where available; unvetted candidates have disposition == 'PC'.

    Args:
        cache_path: Path to write/read the cached Parquet file. Defaults to
            toi_cache from configs/data.yaml.

    Returns:
        DataFrame with one row per TOI, including TIC ID, period, epoch,
        duration, depth, TFOPWG disposition, and stellar parameters.
    """
    if cache_path is None:
        cache_path = _DATA_CFG.toi_cache
    # TODO: use astroquery to fetch the toi table, write to cache_path.
    raise NotImplementedError


def fetch_stellar_parameters(
    tic_ids: list[int],
) -> pl.DataFrame:
    """Return stellar parameters for the given TIC IDs from the TIC catalog.

    Args:
        tic_ids: List of TESS Input Catalog identifiers.

    Returns:
        DataFrame indexed by TIC ID with columns: Teff, R_star, log_g, Fe_H,
        and associated uncertainties.
    """
    # TODO: query TIC via astroquery.mast.Catalogs.query_criteria.
    raise NotImplementedError
