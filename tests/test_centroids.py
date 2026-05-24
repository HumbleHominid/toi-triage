"""Tests for src/preprocess/centroids.py."""

from __future__ import annotations

import pytest

from toi_triage.preprocess import centroids


def test_compute_centroid_offsets_raises_not_implemented(
    synthetic_light_curve,
) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        centroids.compute_centroid_offsets(
            lc["time"], lc["centroid_row"], lc["centroid_col"]
        )


def test_centroid_view_raises_not_implemented(synthetic_light_curve) -> None:
    import numpy as np

    lc = synthetic_light_curve
    offsets = abs(lc["centroid_row"] - lc["centroid_row"].mean())
    with pytest.raises(NotImplementedError):
        centroids.centroid_view(
            lc["time"], offsets, lc["period"], lc["t0"], lc["duration"]
        )
