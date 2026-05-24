"""Operational evaluation: top-N precision and retrospective tracking.

Measures how well predicted planet rankings match subsequent TFOPWG
dispositions — the primary operational metric of the project.

Reference: Yu et al. 2019, arXiv:1904.02726, Section 4.3.
"""

from __future__ import annotations

import polars as pl


CONFIRMED_DISPOSITIONS = {"CP", "KP"}
FP_DISPOSITIONS = {"FP", "FA"}


def top_n_precision(
    predictions: pl.DataFrame,
    dispositions: pl.DataFrame,
    n_values: list[int] | None = None,
) -> pl.DataFrame:
    """Compute precision@N for the ranked TOI predictions against TFOPWG dispositions.

    Joins predictions with known dispositions, ranks by predicted probability,
    and computes the fraction of the top-N that were subsequently confirmed.

    Reference: Yu et al. 2019, arXiv:1904.02726, Section 4.3.

    Args:
        predictions: DataFrame with columns ['toi_id', 'prob_planet'] covering
            all unvetted TOIs at prediction time.
        dispositions: DataFrame with columns ['toi_id', 'tfopwg_disposition']
            reflecting current (possibly later) TFOPWG dispositions.
        n_values: List of N thresholds to evaluate (default: [10, 25, 50, 100]).

    Returns:
        DataFrame with columns ['n', 'precision', 'n_confirmed', 'n_dispositioned']
        for each value of N.
    """
    # TODO: merge on toi_id, sort by prob_planet descending, iterate over
    # n_values, compute precision as confirmed / dispositioned in top-N.
    raise NotImplementedError


def retrospective_table(
    historical_predictions: pl.DataFrame,
    current_dispositions: pl.DataFrame,
) -> pl.DataFrame:
    """Build a retrospective table comparing past predictions to ground truth.

    Designed for the dashboard's retrospective panel. Each row is a TOI that
    was unvetted at prediction time and has since received a TFOPWG disposition.

    Args:
        historical_predictions: DataFrame with columns ['toi_id', 'prob_planet',
            'prediction_date', 'predicted_rank'].
        current_dispositions: DataFrame with columns ['toi_id',
            'tfopwg_disposition', 'disposition_date'].

    Returns:
        DataFrame with columns ['toi_id', 'prob_planet', 'prediction_date',
            'tfopwg_disposition', 'disposition_date', 'correct'] where correct
            is True if disposition is in CONFIRMED_DISPOSITIONS and
            prob_planet >= 0.5, or disposition is FP and prob_planet < 0.5.
    """
    # TODO: left-join on toi_id, filter to rows with a non-null disposition,
    # compute correct column.
    raise NotImplementedError


def rank_unvetted_tois(
    toi_table: pl.DataFrame,
    predictions: pl.DataFrame,
) -> pl.DataFrame:
    """Merge TOI metadata with predictions and return them sorted by planet probability.

    Args:
        toi_table: Full TOI catalog DataFrame (from catalog.fetch_toi_table).
        predictions: DataFrame with columns ['toi_id', 'prob_planet'].

    Returns:
        Merged DataFrame sorted by prob_planet descending, filtered to
        rows where tfopwg_disposition == 'PC' (unvetted).
    """
    # TODO: merge, filter to PC disposition, sort descending.
    raise NotImplementedError
