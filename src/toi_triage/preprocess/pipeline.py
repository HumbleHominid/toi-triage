"""Batch preprocessing pipeline: TCE table → phase-folded views Parquet.

Label scheme (triage mode, Yu et al. 2019):
  - TCEs that appear in the KOI table (any disposition) → label 1 (planet-like)
  - TCEs not in the KOI table → label 0 (not planet-like / obvious artifact)

Usage:
    python -m toi_triage.preprocess.pipeline
"""

from __future__ import annotations

import logging
import shutil
from pathlib import Path

import polars as pl
from omegaconf import OmegaConf
from tqdm import tqdm

from toi_triage.data.catalog import fetch_koi_table
from toi_triage.data.lightcurves import download_kepler_lc, lc_to_arrays
from toi_triage.preprocess.detrend import preprocess_lc
from toi_triage.preprocess.views import global_view, local_view

_BKJD_OFFSET = 2454833.0  # BKJD = BJD - 2454833.0

logger = logging.getLogger(__name__)

_PROJECT_ROOT = Path(__file__).parents[3]
_DATA_CFG = OmegaConf.load(_PROJECT_ROOT / "configs/data.yaml")
_DEFAULT_TCE_PARQUET = _PROJECT_ROOT / _DATA_CFG.tce_cache
_DEFAULT_OUTPUT = _PROJECT_ROOT / _DATA_CFG.processed_parquet

_ROLLOUT_SIZE = 10


def _label_tce_df(tce_df: pl.DataFrame, koi_df: pl.DataFrame) -> pl.DataFrame:
    """Join KOI dispositions onto TCE table and assign triage labels.

    Triage label: 1 if the TCE appears in the KOI table (regardless of
    disposition — EBs are planet-like for triage), 0 otherwise.

    Args:
        tce_df: DR25 TCE DataFrame with kepid and tce_plnt_num columns.
        koi_df: KOI table with kepid, koi_tce_plnt_num, koi_pdisposition.

    Returns:
        tce_df extended with label (Int8) and koi_pdisposition (Utf8) columns.
    """
    koi_slim = (
        koi_df.select(["kepid", "koi_tce_plnt_num", "koi_pdisposition"])
        .rename({"koi_tce_plnt_num": "tce_plnt_num"})
        .with_columns(pl.lit(1).cast(pl.Int8).alias("label"))
    )
    joined = tce_df.join(
        koi_slim,
        on=["kepid", "tce_plnt_num"],
        how="left",
    )
    joined = joined.with_columns(
        pl.col("label").fill_null(0).cast(pl.Int8),
        pl.col("koi_pdisposition").fill_null(""),
    )
    return joined


def _rollout(
    pending_rows: list[dict],
    pending_kepids: list[int],
    output_parquet: Path,
    raw_kepler_dir: Path,
) -> int:
    """Append pending rows to output Parquet and delete raw FITS cache.

    Parquet write completes before any raw files are removed — if the write
    fails the FITS files are preserved. Mutates pending_rows and
    pending_kepids in-place (clears both). Returns the number of rows written.
    """
    if not pending_rows:
        return 0
    batch = pl.DataFrame(pending_rows)
    if output_parquet.exists():
        batch = pl.concat([pl.read_parquet(output_parquet), batch])
    output_parquet.parent.mkdir(parents=True, exist_ok=True)
    batch.write_parquet(output_parquet)
    for kepid in pending_kepids:
        kepid_dir = raw_kepler_dir / str(kepid)
        if kepid_dir.exists():
            shutil.rmtree(kepid_dir)
    n = len(pending_rows)
    pending_rows.clear()
    pending_kepids.clear()
    return n


def build_processed_dataset(
    tce_parquet: Path = _DEFAULT_TCE_PARQUET,
    output_parquet: Path = _DEFAULT_OUTPUT,
    overwrite: bool = False,
    max_stars: int | None = None,
) -> None:
    """Preprocess all Kepler DR25 TCEs into phase-folded view Parquet.

    For each unique star, downloads the Kepler PDCSAP light curve once, then
    detrends it and generates global + local views for every TCE on that star.
    Rows are flushed to Parquet and raw FITS files deleted every
    _ROLLOUT_SIZE successfully processed stars. Skips stars whose light
    curves fail to download. Resumable: already-processed kepids are skipped
    unless overwrite=True.

    Args:
        tce_parquet: Path to the raw DR25 TCE Parquet file.
        output_parquet: Destination Parquet path for processed views.
        overwrite: If True, delete existing output and reprocess everything.
        max_stars: If set, stop after processing this many unique stars (smoke test).
    """
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(message)s")

    tce_df = pl.read_parquet(tce_parquet).select(
        ["kepid", "tce_plnt_num", "tce_period", "tce_time0bk", "tce_duration"]
    )
    koi_df = fetch_koi_table()
    labeled_df = _label_tce_df(tce_df, koi_df)

    if overwrite and output_parquet.exists():
        output_parquet.unlink()

    # Resumability: skip kepids already in output file.
    already_done: set[int] = set()
    if output_parquet.exists():
        done_df = pl.read_parquet(output_parquet)
        already_done = set(done_df["kepid"].to_list())
        logger.info("Resuming: %d stars already processed.", len(already_done))

    pending_df = labeled_df.filter(~pl.col("kepid").is_in(list(already_done)))
    unique_kepids = pending_df["kepid"].unique().to_list()
    if max_stars is not None:
        unique_kepids = unique_kepids[:max_stars]

    logger.info(
        "Processing %d unique stars (%d TCEs total).",
        len(unique_kepids),
        pending_df.filter(pl.col("kepid").is_in(unique_kepids)).height,
    )

    raw_kepler_dir = _PROJECT_ROOT / _DATA_CFG.raw_dir / "kepler"
    pending_rows: list[dict] = []
    pending_kepids: list[int] = []
    total_written = 0
    errors = 0

    for kepid in tqdm(unique_kepids, desc="Stars", unit="star"):
        star_tces = pending_df.filter(pl.col("kepid") == kepid)
        try:
            lc = download_kepler_lc(int(kepid))
            time, flux = lc_to_arrays(lc)
            time_detrended, flux_detrended = preprocess_lc(time, flux)
        except Exception as exc:
            logger.warning("kepid=%d: download/detrend failed (%s)", kepid, exc)
            errors += 1
            continue

        star_rows: list[dict] = []
        for row in star_tces.iter_rows(named=True):
            period: float = float(row["tce_period"])
            t0: float = float(row["tce_time0bk"]) + _BKJD_OFFSET
            duration_days: float = float(row["tce_duration"]) / 24.0  # hours → days

            try:
                gv = global_view(time_detrended, flux_detrended, period, t0)
                lv = local_view(
                    time_detrended, flux_detrended, period, t0, duration_days
                )
            except Exception as exc:
                logger.warning(
                    "kepid=%d plnt=%d: view generation failed (%s)",
                    kepid,
                    row["tce_plnt_num"],
                    exc,
                )
                continue

            star_rows.append(
                {
                    "kepid": int(kepid),
                    "tce_plnt_num": int(row["tce_plnt_num"]),
                    "tce_period": period,
                    "label": int(row["label"]),
                    "koi_pdisposition": str(row["koi_pdisposition"]),
                    "global_view": gv.tolist(),
                    "local_view": lv.tolist(),
                }
            )

        if star_rows:
            pending_rows.extend(star_rows)
            pending_kepids.append(kepid)

            if len(pending_kepids) >= _ROLLOUT_SIZE:
                total_written += _rollout(
                    pending_rows, pending_kepids, output_parquet, raw_kepler_dir
                )

    total_written += _rollout(
        pending_rows, pending_kepids, output_parquet, raw_kepler_dir
    )

    if total_written == 0:
        logger.info("No new rows to write.")
        return

    logger.info(
        "Wrote %d rows to %s (%d stars failed).",
        total_written,
        output_parquet,
        errors,
    )


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Build processed Kepler TCE dataset.")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument(
        "--max-stars", type=int, default=None, help="Limit to N stars (smoke test)"
    )
    args = parser.parse_args()
    build_processed_dataset(overwrite=args.overwrite, max_stars=args.max_stars)
