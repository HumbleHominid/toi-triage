"""Tests for src/preprocess/detrend.py."""

from __future__ import annotations

import numpy as np

from toi_triage.preprocess import detrend


def test_sigma_clip_removes_upward_spikes(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    time = lc["time"].copy()
    flux = lc["flux"].copy()
    spike_idx = [10, 50, 100, 200, 400]
    flux[spike_idx] += 1.0  # ~1000σ positive spikes
    t_out, f_out = detrend.sigma_clip(time, flux)
    assert len(t_out) == len(time) - len(spike_idx)


def test_sigma_clip_preserves_transit_dips(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    time = lc["time"].copy()
    flux = lc["flux"].copy()
    # Add 2 upward spikes; transit dips already present in fixture
    flux[[5, 50]] += 1.0
    t_out, _ = detrend.sigma_clip(time, flux)
    # Only the 2 spikes should be removed; downward transit dips must survive
    assert len(t_out) == len(time) - 2


def test_spline_detrend_flattens_sinusoidal_trend(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    time = lc["time"]
    trend = 0.05 * np.sin(2 * np.pi * time / 5.0)
    flux_with_trend = lc["flux"] + trend
    detrended = detrend.spline_detrend(time, flux_with_trend)
    assert np.std(detrended) < np.std(flux_with_trend)
