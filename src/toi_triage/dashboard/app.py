"""Streamlit dashboard: TIC ID lookup, ranked unvetted-TOI queue, retrospective.

Three panels:
  1. TIC ID lookup     — single-candidate view with light curves, predicted
                         probability + confidence interval, FP class.
  2. Ranked queue      — unvetted TOIs sorted by predicted planet probability,
                         filterable by sector, stellar magnitude, candidate radius.
  3. Retrospective     — past predictions vs. subsequent TFOPWG dispositions,
                         refreshed monthly by CI.

Reference: Yu et al. 2019, arXiv:1904.02726, Section 4 (operational framing).
"""

from __future__ import annotations

import streamlit as st
import polars as pl
import altair as alt


# ---------------------------------------------------------------------------
# Data loading (cached)
# ---------------------------------------------------------------------------

@st.cache_data
def load_predictions() -> pl.DataFrame:
    """Load the latest model predictions from data/processed/predictions.csv.

    Returns:
        DataFrame with columns ['toi_id', 'prob_planet', 'prob_lower',
            'prob_upper', 'predicted_fp_class', 'prediction_date'].
    """
    # TODO: read data/processed/predictions.csv
    raise NotImplementedError


@st.cache_data
def load_toi_catalog() -> pl.DataFrame:
    """Load the cached TOI catalog (path from configs/data.yaml toi_cache).

    Returns:
        Full TOI table as returned by catalog.fetch_toi_table.
    """
    # TODO: call catalog.fetch_toi_table()
    raise NotImplementedError


@st.cache_data
def load_retrospective() -> pl.DataFrame:
    """Load retrospective comparison table from data/processed/retrospective.csv.

    Returns:
        DataFrame as returned by eval.operational.retrospective_table.
    """
    # TODO: read data/processed/retrospective.csv
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Panel renderers
# ---------------------------------------------------------------------------

def panel_tic_lookup(predictions: pl.DataFrame, toi_catalog: pl.DataFrame) -> None:
    """Render the TIC ID lookup panel.

    Shows phase-folded global and local views, predicted planet probability
    with confidence interval, and predicted false-positive class for a
    user-specified TIC ID.

    Args:
        predictions: Predictions DataFrame from load_predictions.
        toi_catalog: TOI catalog DataFrame from load_toi_catalog.
    """
    # TODO: st.text_input for TIC ID, filter predictions + catalog, plot
    # views with altair, display probability gauge and FP class.
    raise NotImplementedError


def panel_ranked_queue(predictions: pl.DataFrame, toi_catalog: pl.DataFrame) -> None:
    """Render the ranked unvetted-TOI queue panel.

    Displays unvetted TOIs sorted by predicted planet probability with
    filters for sector, stellar magnitude (TESS mag), and candidate radius.

    Args:
        predictions: Predictions DataFrame.
        toi_catalog: TOI catalog DataFrame.
    """
    # TODO: merge and filter to PC disposition, add st.sidebar filters,
    # display interactive st.dataframe sorted by prob_planet descending.
    raise NotImplementedError


def panel_retrospective(retro: pl.DataFrame) -> None:
    """Render the retrospective panel comparing past predictions to ground truth.

    Args:
        retro: Retrospective DataFrame from load_retrospective.
    """
    # TODO: display summary metrics (overall accuracy, precision@N),
    # render a calibration reliability diagram, show full table.
    raise NotImplementedError


# ---------------------------------------------------------------------------
# App entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """Run the Streamlit dashboard."""
    st.set_page_config(page_title="TOI Triage", layout="wide")
    st.title("TOI Triage — TESS Candidate Ranking")

    predictions = load_predictions()
    toi_catalog = load_toi_catalog()
    retro = load_retrospective()

    tab1, tab2, tab3 = st.tabs(["TIC Lookup", "Ranked Queue", "Retrospective"])

    with tab1:
        panel_tic_lookup(predictions, toi_catalog)
    with tab2:
        panel_ranked_queue(predictions, toi_catalog)
    with tab3:
        panel_retrospective(retro)


if __name__ == "__main__":
    main()
