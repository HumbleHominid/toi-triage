"""Fetch and cache KOI and TOI catalog tables from NASA Exoplanet Archive."""

from __future__ import annotations

import polars as pl


def fetch_koi_table(
    cache_path: str = "data/external/koi_cumulative.csv",
) -> pl.DataFrame:
    """Return the Kepler DR25 cumulative KOI table with dispositions.

    Fetches from NASA Exoplanet Archive via astroquery and writes to
    cache_path so subsequent calls are local. Source: q1_q17_dr25_koi table.

    Args:
        cache_path: Local path to write/read the cached CSV.

    Returns:
        DataFrame with one row per KOI, including disposition and stellar params.
    """
    # TODO: use astroquery.ipac.nexsci.nasa_exoplanet_archive to fetch
    # table="q1_q17_dr25_koi", select="*", then write to cache_path.
    raise NotImplementedError


def fetch_toi_table(
    cache_path: str = "data/external/toi_catalog.csv",
) -> pl.DataFrame:
    """Return the current TESS Objects of Interest catalog.

    Fetches from NASA Exoplanet Archive. TFOPWG dispositions are included
    where available; unvetted candidates have disposition == 'PC'.

    Args:
        cache_path: Local path to write/read the cached CSV.

    Returns:
        DataFrame with one row per TOI, including TIC ID, period, epoch,
        duration, depth, TFOPWG disposition, and stellar parameters.
    """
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
