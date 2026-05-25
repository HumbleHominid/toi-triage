"""Star-disjoint and time-based dataset splits.

IMPORTANT: Never use random row splits on this data. Published accuracy
numbers near 99% on Kaggle versions of the Kepler dataset come from
random-split leakage (same star in train and test). All split functions
here enforce star disjointness and raise on violations.

Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Section 3.1.
"""

from __future__ import annotations

import numpy as np
import polars as pl


def star_disjoint_split(
    df: pl.DataFrame,
    star_id_col: str,
    val_frac: float = 0.1,
    test_frac: float = 0.1,
    seed: int = 42,
    label_col: str | None = None,
) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """Split a TCE/TOI DataFrame into train/val/test with no shared star IDs.

    Assigns each unique star to exactly one split. When label_col is provided,
    stratifies the split so each label class is proportionally represented across
    splits. Uses label_col="av_training_set" for Kepler DR25 TCE data (PC, AFP,
    NTP) and label_col="tfopwg_disposition" for TESS TOI data.

    Args:
        df: Input DataFrame with one row per TCE or TOI.
        star_id_col: Column name containing the star identifier (KIC or TIC ID).
        val_frac: Fraction of unique stars to assign to validation.
        test_frac: Fraction of unique stars to assign to test.
        seed: Random seed for reproducible star assignment.
        label_col: Optional column to stratify on. When provided, each label
            class is split proportionally so class balance is preserved.

    Returns:
        Tuple of (train_df, val_df, test_df).

    Raises:
        ValueError: If any star ID appears in more than one split.
    """
    rng = np.random.default_rng(seed)
    val_stars: list = []
    test_stars: list = []
    train_stars: list = []

    if label_col is not None:
        star_labels = (
            df.group_by(star_id_col)
            .agg(pl.col(label_col).mode().first().alias("_label"))
        )
        for label in star_labels["_label"].unique().to_list():
            group = (
                star_labels
                .filter(pl.col("_label") == label)[star_id_col]
                .to_list()
            )
            rng.shuffle(group)
            n_val_g = max(1, round(len(group) * val_frac))
            n_test_g = max(1, round(len(group) * test_frac))
            val_stars += group[:n_val_g]
            test_stars += group[n_val_g:n_val_g + n_test_g]
            train_stars += group[n_val_g + n_test_g:]
    else:
        unique_stars = df[star_id_col].unique().to_list()
        rng.shuffle(unique_stars)
        n = len(unique_stars)
        n_val = round(n * val_frac)
        n_test = round(n * test_frac)
        val_stars = unique_stars[:n_val]
        test_stars = unique_stars[n_val:n_val + n_test]
        train_stars = unique_stars[n_val + n_test:]

    train = df.filter(pl.col(star_id_col).is_in(train_stars))
    val = df.filter(pl.col(star_id_col).is_in(val_stars))
    test = df.filter(pl.col(star_id_col).is_in(test_stars))
    _assert_disjoint(train, val, test, star_id_col)
    return train, val, test


def time_based_split(
    df: pl.DataFrame,
    star_id_col: str,
    time_col: str,
    val_cutoff: float,
    test_cutoff: float,
) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """Split a DataFrame chronologically: train < val_cutoff <= val < test_cutoff <= test.

    Useful for simulating operational deployment: the model never sees future
    TESS sectors during training. Raises if the chosen cutoffs allow the same
    star to appear in more than one split — choose different cutoffs or accept
    that this time range is not star-safe.

    Args:
        df: Input DataFrame with a numeric time or sector column.
        star_id_col: Column name containing the star identifier. Use "kepid"
            for Kepler DR25 data or "tid" for TESS TOI data.
        time_col: Column name containing the time or sector number.
        val_cutoff: Rows with time_col >= val_cutoff go to val or test.
        test_cutoff: Rows with time_col >= test_cutoff go to test.

    Returns:
        Tuple of (train_df, val_df, test_df).

    Raises:
        ValueError: If any star ID appears in more than one split.
    """
    train = df.filter(pl.col(time_col) < val_cutoff)
    val = df.filter(
        (pl.col(time_col) >= val_cutoff) & (pl.col(time_col) < test_cutoff)
    )
    test = df.filter(pl.col(time_col) >= test_cutoff)
    _assert_disjoint(train, val, test, star_id_col)
    return train, val, test


def _assert_disjoint(
    train: pl.DataFrame,
    val: pl.DataFrame,
    test: pl.DataFrame,
    star_id_col: str,
) -> None:
    """Raise ValueError if any star ID appears in more than one split.

    Args:
        train: Training split.
        val: Validation split.
        test: Test split.
        star_id_col: Column name for the star identifier.

    Raises:
        ValueError: Lists the offending IDs and which splits they appear in.
    """
    train_ids = set(train[star_id_col].to_list())
    val_ids = set(val[star_id_col].to_list())
    test_ids = set(test[star_id_col].to_list())

    leaked: dict[str, list] = {}
    if tv := train_ids & val_ids:
        leaked["train∩val"] = sorted(tv)
    if tt := train_ids & test_ids:
        leaked["train∩test"] = sorted(tt)
    if vt := val_ids & test_ids:
        leaked["val∩test"] = sorted(vt)

    if leaked:
        raise ValueError(f"Star ID leakage detected: {leaked}")
