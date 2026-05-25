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


def test_global_view_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        views.global_view(lc["time"], lc["flux"], lc["period"], lc["t0"])


def test_local_view_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        views.local_view(
            lc["time"], lc["flux"], lc["period"], lc["t0"], lc["duration"]
        )
