"""Tests for src/data/splits.py."""

from __future__ import annotations

import pytest
import polars as pl

from toi_triage.data import splits


def _make_df(n_stars: int = 20, tces_per_star: int = 3) -> pl.DataFrame:
    """Build a small synthetic TCE DataFrame with star_id and time columns."""
    rows = []
    for star in range(n_stars):
        for i in range(tces_per_star):
            rows.append({
                "star_id": star,
                "sector": float(star * tces_per_star + i),
                "label": "PC" if star % 3 != 0 else "AFP",
            })
    return pl.DataFrame(rows)


def test_star_disjoint_split_partitions() -> None:
    df = _make_df()
    train, val, test = splits.star_disjoint_split(df, "star_id")
    assert len(train) + len(val) + len(test) == len(df)


def test_star_disjoint_split_no_leakage() -> None:
    df = _make_df()
    train, val, test = splits.star_disjoint_split(df, "star_id")
    train_stars = set(train["star_id"].to_list())
    val_stars = set(val["star_id"].to_list())
    test_stars = set(test["star_id"].to_list())
    assert train_stars.isdisjoint(val_stars)
    assert train_stars.isdisjoint(test_stars)
    assert val_stars.isdisjoint(test_stars)


def test_star_disjoint_split_stratified_label_balance() -> None:
    df = _make_df(n_stars=30)
    train, val, test = splits.star_disjoint_split(
        df, "star_id", val_frac=0.1, test_frac=0.1, label_col="label"
    )
    # Both AFP and PC labels should appear in every split
    for split_df in (train, val, test):
        assert split_df["label"].n_unique() == 2


def test_assert_disjoint_raises_on_leakage() -> None:
    # Star 99 intentionally appears in both train and val
    train = pl.DataFrame({"star_id": [1, 2, 99]})
    val = pl.DataFrame({"star_id": [3, 99]})
    test = pl.DataFrame({"star_id": [4, 5]})
    with pytest.raises(ValueError, match="leakage"):
        splits._assert_disjoint(train, val, test, "star_id")


def test_time_based_split_slices() -> None:
    df = _make_df(n_stars=5, tces_per_star=6)
    # sector values run 0..29; val_cutoff=15, test_cutoff=25
    # Each star has sectors star*6 .. star*6+5 → stars 0-2 in train, rest mixed
    # We just verify the predicate, not the exact disjoint outcome here
    # Use a star-safe cutoff: each star has exactly 6 rows in a narrow band
    # Build a simpler df where each star appears in only one time window
    rows = [{"star_id": i, "sector": float(i * 10)} for i in range(15)]
    df2 = pl.DataFrame(rows)
    train, val, test = splits.time_based_split(df2, "star_id", "sector", 50.0, 100.0)
    assert all(df2.filter(pl.col("sector") < 50.0)["star_id"].is_in(train["star_id"].to_list()))
    assert all(df2.filter((pl.col("sector") >= 50.0) & (pl.col("sector") < 100.0))["star_id"]
               .is_in(val["star_id"].to_list()))
    assert all(df2.filter(pl.col("sector") >= 100.0)["star_id"].is_in(test["star_id"].to_list()))
