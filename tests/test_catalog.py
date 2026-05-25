"""Tests for src/data/catalog.py."""

from __future__ import annotations

import pytest

from toi_triage.data import catalog


def test_fetch_koi_table_returns_dataframe() -> None:
    import polars as pl
    # Uses the cached parquet written during prior fetch; no network call.
    df = catalog.fetch_koi_table(cache_path="data/external/koi_cumulative.parquet")
    assert isinstance(df, pl.DataFrame)
    assert "kepid" in df.columns
    assert "koi_pdisposition" in df.columns
    assert df.height > 0


def test_fetch_toi_table_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        catalog.fetch_toi_table()


def test_fetch_stellar_parameters_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        catalog.fetch_stellar_parameters([123456789])
