"""Tests for src/preprocess/views.py."""

from __future__ import annotations

import numpy as np
import pytest

from toi_triage.preprocess import views


def test_phase_fold_output_range(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    phase, flux = views.phase_fold(lc["time"], lc["flux"], lc["period"], lc["t0"])
    assert phase.min() >= -0.5
    assert phase.max() <= 0.5


def test_phase_fold_sorted(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    phase, _ = views.phase_fold(lc["time"], lc["flux"], lc["period"], lc["t0"])
    assert np.all(np.diff(phase) >= 0)


def test_phase_fold_transit_at_zero(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    phase, flux = views.phase_fold(lc["time"], lc["flux"], lc["period"], lc["t0"])
    half_dur = lc["duration"] / lc["period"] / 2
    in_transit = np.abs(phase) < half_dur
    assert flux[in_transit].mean() < flux[~in_transit].mean()


def test_bin_phase_curve_length(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    phase, flux = views.phase_fold(lc["time"], lc["flux"], lc["period"], lc["t0"])
    for n in (17, 61, 201):
        result = views.bin_phase_curve(phase, flux, n)
        assert len(result) == n


def test_bin_phase_curve_empty_bins_zero() -> None:
    # Only 3 points clustered near phase 0 — the vast majority of bins are empty
    phase = np.array([-0.01, 0.0, 0.01])
    flux = np.ones(3)
    result = views.bin_phase_curve(phase, flux, n_bins=201)
    assert len(result) == 201
    # Bins far from center have no data → must be 0.0
    assert np.all(result[:90] == 0.0)
    assert np.all(result[111:] == 0.0)
    # At least one bin near center has data
    assert np.any(result[90:111] > 0.0)


def test_global_view_shape(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    gv = views.global_view(lc["time"], lc["flux"], lc["period"], lc["t0"])
    assert gv.shape == (201,)


def test_global_view_transit_dip(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    gv = views.global_view(lc["time"], lc["flux"], lc["period"], lc["t0"])
    # Transit is at phase 0 → center bin (index 100); out-of-transit mean near 1.0
    center_bin = gv[100]
    oot_mean = np.mean(np.concatenate([gv[:90], gv[111:]]))
    assert center_bin < oot_mean


def test_local_view_shape(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    lv = views.local_view(
        lc["time"], lc["flux"], lc["period"], lc["t0"], lc["duration"]
    )
    assert lv.shape == (61,)


def test_local_view_transit_depth(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    lv = views.local_view(
        lc["time"], lc["flux"], lc["period"], lc["t0"], lc["duration"]
    )
    # Fixture has 1% depth; binning dilutes slightly but center should dip below 0.995
    assert lv.min() <= 0.995
