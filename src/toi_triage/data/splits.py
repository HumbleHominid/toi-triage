"""Star-disjoint and time-based dataset splits.

IMPORTANT: Never use random row splits on this data. Published accuracy
numbers near 99% on Kaggle versions of the Kepler dataset come from
random-split leakage (same star in train and test). All split functions
here enforce star disjointness and raise on violations.

Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Section 3.1.
"""

from __future__ import annotations

import polars as pl


def star_disjoint_split(
    df: pl.DataFrame,
    star_id_col: str,
    val_frac: float = 0.1,
    test_frac: float = 0.1,
    seed: int = 42,
) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """Split a TCE/TOI DataFrame into train/val/test with no shared star IDs.

    Assigns each unique star to exactly one split. Raises ValueError if any
    star ID would appear in more than one split after assignment (sanity check).

    Args:
        df: Input DataFrame with one row per TCE or TOI.
        star_id_col: Column name containing the star identifier (KIC or TIC ID).
        val_frac: Fraction of unique stars to assign to validation.
        test_frac: Fraction of unique stars to assign to test.
        seed: Random seed for reproducible star assignment.

    Returns:
        Tuple of (train_df, val_df, test_df).

    Raises:
        ValueError: If any star ID appears in more than one split.
    """
    # TODO: shuffle unique star IDs with seed, slice into val/test/train
    # fractions, then filter df rows. Call _assert_disjoint before returning.
    raise NotImplementedError


def time_based_split(
    df: pl.DataFrame,
    time_col: str,
    val_cutoff: float,
    test_cutoff: float,
) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """Split a DataFrame chronologically: train < val_cutoff <= val < test_cutoff <= test.

    Useful for simulating operational deployment: the model never sees future
    TESS sectors during training.

    Args:
        df: Input DataFrame with a numeric time or sector column.
        time_col: Column name containing the time or sector number.
        val_cutoff: Rows with time_col >= val_cutoff go to val or test.
        test_cutoff: Rows with time_col >= test_cutoff go to test.

    Returns:
        Tuple of (train_df, val_df, test_df).

    Raises:
        ValueError: If any star ID appears in more than one split.
    """
    # TODO: slice df by time thresholds, then call _assert_disjoint.
    raise NotImplementedError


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
    # TODO: compute pairwise set intersections; raise with a descriptive
    # message listing leaked IDs if any intersection is non-empty.
    raise NotImplementedError
